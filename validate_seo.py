#!/usr/bin/env python3
"""
Validate the site's indexable surface. Read-only; exits non-zero on failure.

This is the guard rail for the whole SEO setup. It fails the build when any of
the following is true, because each one costs real Search Console coverage:

  * a sitemap URL has no file behind it (would 404 for Googlebot)
  * a sitemap URL keeps a `.html` suffix (Cloudflare Pages 307-redirects those,
    and Search Console reports "Page with redirect -- not indexed")
  * a public page is missing from the sitemap
  * a page is missing a title, meta description, or canonical tag
  * a canonical does not point at the page's own canonical URL
  * two pages share a title or a description (duplicate-content signal)
  * a page carries noindex or nofollow
  * an internal link points at a missing file or at a redirecting `.html` URL
  * robots.txt does not allow crawling or does not advertise the sitemap
  * any site page links the retired public calendar or the private booking
    host, has a form posting to /api/, contains an em dash, has other than exactly one <h1>, or carries
    JSON-LD that does not parse
  * any site page lacks a large link-preview image: og:image (with width,
    height and alt) must be a file in this repo whose real pixel size matches
    the declared one, twitter:card must be summary_large_image, and
    twitter:image must match og:image
  * an episodes.js guest is the whole episode title or contains "|"

Run: python3 validate_seo.py
"""

from __future__ import annotations

import json
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from generate_sitemap import load_episodes
from seo_urls import (
    BASE_URL,
    ROOT,
    episode_slug,
    public_paths,
    source_file_for,
    to_url,
)

SITEMAP_XML = ROOT / "sitemap.xml"
# Every hand-written or generated top-level page (articles/ and episodes/ are
# globbed separately).
SITE_PAGES = (
    "index.html", "episodes.html", "articles.html", "about.html", "press.html",
    "be-a-guest.html", "listen.html", "privacy.html", "terms.html", "404.html",
)
ROBOTS_TXT = ROOT / "robots.txt"
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}

# Non-HTML files that internal links may legitimately point at.
ASSET_SUFFIXES = {".png", ".jpg", ".jpeg", ".svg", ".webp", ".ico", ".xml", ".txt", ".pdf", ".css", ".js"}

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S | re.I)
DESC_RE = re.compile(r'<meta\s+name="description"\s+content="(.*?)"', re.S | re.I)
ROBOTS_META_RE = re.compile(r'<meta\s+name="robots"\s+content="(.*?)"', re.I)
CANONICAL_RE = re.compile(r'<link\s+rel="canonical"\s+href="(.*?)"', re.I)
HREF_RE = re.compile(r'href="([^"]+)"')
H1_RE = re.compile(r"<h1\b", re.I)
EM_DASH = "\u2014"
# The guest-request Worker is retired: nothing may post to /api/ any more.
FORM_TO_API_RE = re.compile(r"<form\b[^>]*action=\"/api/", re.I)

# Hosts that must never appear on the site: the retired public Google
# appointment calendar, and the private booking host (guests now reach Jack by
# email from /be-a-guest). Split so a repo-wide grep for either host only
# finds real occurrences, never this rule.
FORBIDDEN_HOSTS = ("calendar.app" + ".google", "helmiq" + ".net")

# The homepage's client-side renderer builds hrefs by string concatenation
# (`'<a href="' + pageHref + '">'`). Those are code, not markup, so they are
# stripped before link checking -- otherwise every JS template reads as a
# broken link. The no-JS fallback markup they mirror is still checked.
SCRIPT_STYLE_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1>", re.S | re.I)
META_RE = re.compile(r'<meta\s+(?:property|name)="([^"]+)"\s+content="([^"]*)"', re.I)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

JSON_LD_RE = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', re.S | re.I
)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def sitemap_locs() -> list[str]:
    root = ET.parse(SITEMAP_XML).getroot()
    return [el.text.strip() for el in root.findall("sm:url/sm:loc", SITEMAP_NS) if el.text]


def check_sitemap(errors: list[str], expected_paths: list[str]) -> None:
    if not SITEMAP_XML.is_file():
        errors.append("sitemap.xml is missing")
        return

    try:
        locs = sitemap_locs()
    except ET.ParseError as exc:
        errors.append(f"sitemap.xml is not valid XML: {exc}")
        return

    if not locs:
        errors.append("sitemap.xml contains no <loc> entries")
        return

    seen: set[str] = set()
    for loc in locs:
        if loc in seen:
            errors.append(f"sitemap: duplicate URL {loc}")
        seen.add(loc)

        if not loc.startswith(BASE_URL + "/"):
            errors.append(f"sitemap: URL is not on the canonical domain: {loc}")
            continue
        if loc.endswith(".html"):
            errors.append(f"sitemap: `.html` URL 307-redirects, use extensionless: {loc}")
        if "#" in loc:
            errors.append(f"sitemap: fragment URLs are not distinct pages: {loc}")

        path = loc[len(BASE_URL):]
        if not source_file_for(path).is_file():
            errors.append(f"sitemap: no file on disk for {loc} (would 404)")

    expected_urls = {to_url(p) for p in expected_paths}
    for missing in sorted(expected_urls - seen):
        errors.append(f"sitemap: public page missing from sitemap: {missing}")


def check_robots(errors: list[str]) -> None:
    if not ROBOTS_TXT.is_file():
        errors.append("robots.txt is missing")
        return
    check_robots_text(errors, read(ROBOTS_TXT))


def check_robots_text(errors: list[str], text: str) -> None:
    """Pure: the robots.txt rules, so a fixture can prove each one fires."""
    if not re.search(r"^User-agent:\s*\*", text, re.M | re.I):
        errors.append("robots.txt: no `User-agent: *` group")
    if not re.search(r"^Allow:\s*/\s*$", text, re.M | re.I):
        errors.append("robots.txt: no `Allow: /`")
    if re.search(r"^Disallow:\s*/\s*$", text, re.M | re.I):
        errors.append("robots.txt: `Disallow: /` blocks the whole site")
    if f"Sitemap: {BASE_URL}/sitemap.xml" not in text:
        errors.append(f"robots.txt: missing `Sitemap: {BASE_URL}/sitemap.xml`")


def check_episode_slugs(errors: list[str], episodes: list[dict]) -> None:
    """Every episode must own a distinct URL.

    slugify() strips everything outside [a-z0-9], so two guests with the same
    name, or names in a non-Latin script, collapse to the same slug (or to the
    bare "episode" fallback). public_paths() then de-duplicates, one page
    overwrites the other, and the newest episode silently vanishes from both
    the site and the sitemap on an otherwise green build. Fail loudly instead.
    """
    seen: dict[str, str] = {}
    for ep in episodes:
        slug = episode_slug(ep)
        title = ep.get("title", "<untitled>")
        if slug in seen:
            errors.append(
                f"episodes.js: '{title}' and '{seen[slug]}' both slugify to "
                f"'{slug}', so one would overwrite the other"
            )
        else:
            seen[slug] = title
        if slug == "episode":
            errors.append(
                f"episodes.js: '{title}' produced the fallback slug 'episode' "
                f"(no usable ASCII in the guest name); set a `guest` value"
            )


def check_episode_guests(errors: list[str], episodes: list[dict]) -> None:
    """The guest field must be a name, not the episode title.

    The sync used to copy a whole "Topic | Guest" title into `guest`, which
    then showed as the guest name on the marquee, guest card and share card.
    """
    for ep in episodes:
        guest = (ep.get("guest") or "").strip()
        title = (ep.get("title") or "").strip()
        if not guest:
            continue
        if guest == title:
            errors.append(f"episodes.js: guest is the whole title for '{title}'; set the guest's name")
        elif "|" in guest:
            errors.append(f"episodes.js: guest '{guest}' contains '|'; set the guest's name")


def site_html_files() -> list[Path]:
    """Every HTML page the site serves, including the non-indexed 404."""
    files = [ROOT / n for n in SITE_PAGES]
    files += sorted((ROOT / "articles").glob("*.html"))
    files += sorted((ROOT / "episodes").glob("*.html"))
    return [f for f in files if f.is_file()]


def check_site_html(errors: list[str], rel: str, html: str) -> None:
    """Pure: house rules that apply to every served page, indexed or not."""
    lowered = html.lower()
    for host in FORBIDDEN_HOSTS:
        if host in lowered:
            errors.append(f"{rel}: contains '{host}' (guest CTAs must point to /be-a-guest)")
    if EM_DASH in html:
        errors.append(f"{rel}: contains an em dash (banned by house style)")
    if FORM_TO_API_RE.search(html):
        errors.append(f"{rel}: has a form posting to /api/ (the site is static; guest requests go by email)")
    h1_count = len(H1_RE.findall(SCRIPT_STYLE_RE.sub("", html)))
    if h1_count != 1:
        errors.append(f"{rel}: has {h1_count} <h1> elements, expected exactly 1")


def png_size(path: Path) -> tuple[int, int] | None:
    """(width, height) from a PNG's IHDR chunk, or None if not a PNG."""
    with path.open("rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or not head.startswith(PNG_SIGNATURE):
        return None
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def _repo_image_size(url: str) -> tuple[int, int] | None | bool:
    """False if the URL has no file in the repo, else its PNG size (or None)."""
    file = ROOT / url[len(BASE_URL):].lstrip("/")
    if not file.is_file():
        return False
    return png_size(file)


def check_social_image(errors: list[str], rel: str, html: str, image_size=_repo_image_size) -> None:
    """Pure: every page needs a real, correctly sized link-preview image.

    A missing or mis-sized og:image is invisible on the site itself and only
    shows up as a blank or cropped preview once someone shares the link.
    """
    meta = {}
    for key, value in META_RE.findall(html):
        meta.setdefault(key.lower(), value.strip())
    image = meta.get("og:image", "")
    if not image:
        errors.append(f"{rel}: missing og:image")
        return
    for key in ("og:image:width", "og:image:height", "og:image:alt"):
        if not meta.get(key):
            errors.append(f"{rel}: missing {key}")
    if meta.get("twitter:card") != "summary_large_image":
        errors.append(f"{rel}: twitter:card should be summary_large_image")
    if meta.get("twitter:image") != image:
        errors.append(f"{rel}: twitter:image does not match og:image")
    if not image.startswith(BASE_URL + "/"):
        errors.append(f"{rel}: og:image is not hosted on this site: {image}")
        return
    size = image_size(image)
    if size is False:
        errors.append(f"{rel}: og:image file does not exist in the repo: {image}")
    elif size and (str(size[0]), str(size[1])) != (meta.get("og:image:width"), meta.get("og:image:height")):
        errors.append(
            f"{rel}: og:image is {size[0]}x{size[1]} but the page declares "
            f"{meta.get('og:image:width')}x{meta.get('og:image:height')}"
        )


def check_error_page(errors: list[str]) -> None:
    """The 404 must exist, be noindex, and stay out of the sitemap.

    Cloudflare Pages serves /404.html for unmatched routes. If it were
    indexable it would land in Search Console as a soft 404; if it were listed
    in the sitemap it would be a URL that never returns 200.
    """
    file = ROOT / "404.html"
    if not file.is_file():
        errors.append("404.html is missing (Cloudflare Pages serves it for unmatched routes)")
        return

    html = read(file)
    robots = ROBOTS_META_RE.search(html)
    if not robots or "noindex" not in robots.group(1).lower():
        errors.append("404.html: must be noindex, or it becomes a soft 404 in Search Console")
    if SITEMAP_XML.is_file() and "/404" in read(SITEMAP_XML):
        errors.append("404.html must not be listed in sitemap.xml")


def resolve_link(href: str, from_path: str) -> str | None:
    """Site-root-relative target of an internal link, or None if external."""
    href = href.split("#", 1)[0].strip()
    if not href:
        return None
    if href.startswith(("mailto:", "tel:", "data:", "javascript:")):
        return None
    if href.startswith("//"):
        return None
    if href.startswith("http"):
        if not href.startswith(BASE_URL):
            return None
        href = href[len(BASE_URL):] or "/"
    if href.startswith("/"):
        return posixpath.normpath(href)
    # Relative: resolve against the linking page's directory.
    return posixpath.normpath(posixpath.join(posixpath.dirname(from_path) or "/", href))


def check_page(errors: list[str], path: str, titles: dict, descs: dict) -> None:
    file = source_file_for(path)
    check_page_html(
        errors,
        path,
        read(file),
        titles,
        descs,
        label=str(file.relative_to(ROOT)),
        exists=_repo_target_exists,
    )


def _repo_target_exists(target: str) -> bool:
    """Does a site-root-relative link target resolve to a real file?"""
    if posixpath.splitext(target)[1].lower() in ASSET_SUFFIXES:
        return (ROOT / target.lstrip("/")).is_file()
    return source_file_for(target).is_file()


def check_page_html(
    errors: list[str],
    path: str,
    html: str,
    titles: dict,
    descs: dict,
    label: str | None = None,
    exists=_repo_target_exists,
) -> None:
    """Pure: every per-page rule, driven by supplied HTML.

    Taking the HTML and an `exists` callable as arguments is what makes these
    rules testable against deliberately broken fixtures. Without that, a test
    can only assert "no errors on the real site", which passes just as happily
    when the checks do nothing at all.
    """
    rel = label if label is not None else path

    title_m = TITLE_RE.search(html)
    title = title_m.group(1).strip() if title_m else ""
    if not title:
        errors.append(f"{rel}: missing <title>")
    else:
        titles.setdefault(title, []).append(path)

    desc_m = DESC_RE.search(html)
    desc = desc_m.group(1).strip() if desc_m else ""
    if not desc:
        errors.append(f"{rel}: missing meta description")
    else:
        descs.setdefault(desc, []).append(path)

    robots_m = ROBOTS_META_RE.search(html)
    if robots_m:
        directives = robots_m.group(1).lower()
        if "noindex" in directives:
            errors.append(f"{rel}: page is noindex")
        if "nofollow" in directives:
            errors.append(f"{rel}: page is nofollow")

    canon_m = CANONICAL_RE.search(html)
    if not canon_m:
        errors.append(f"{rel}: missing canonical tag")
    elif canon_m.group(1).strip() != to_url(path):
        errors.append(
            f"{rel}: canonical is {canon_m.group(1).strip()}, expected {to_url(path)}"
        )

    for href in HREF_RE.findall(SCRIPT_STYLE_RE.sub("", html)):
        target = resolve_link(href, path)
        if target is None:
            continue
        if target.endswith(".html"):
            errors.append(f"{rel}: internal link 307-redirects (drop `.html`): {href}")
            continue
        if not exists(target):
            errors.append(f"{rel}: broken internal link {href} -> {target}")

    check_structured_data(errors, rel, html)


def check_structured_data(errors: list[str], rel: str, html: str) -> None:
    """JSON-LD must parse, and its URLs obey the same rules as markup links.

    The extensionless migration missed articles.html's JSON-LD precisely
    because the link checker only ever looked at href attributes. Structured
    data that points at redirecting URLs contradicts the page's own canonical.
    """
    for block in JSON_LD_RE.findall(html):
        try:
            data = json.loads(block)
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: JSON-LD does not parse: {exc}")
            continue

        for url in _walk_urls(data):
            if not url.startswith(BASE_URL):
                continue  # external entity reference, not ours to police
            if url.endswith(".html"):
                errors.append(f"{rel}: JSON-LD URL 307-redirects (drop `.html`): {url}")


def _walk_urls(node) -> list[str]:
    """Every URL-bearing value in a JSON-LD tree."""
    keys = {"url", "item", "contentUrl", "@id", "image", "sameAs"}
    found: list[str] = []
    if isinstance(node, dict):
        for key, value in node.items():
            if key in keys and isinstance(value, str):
                found.append(value)
            else:
                found.extend(_walk_urls(value))
    elif isinstance(node, list):
        for item in node:
            found.extend(_walk_urls(item))
    return found


def check_duplicates(errors: list[str], titles: dict, descs: dict) -> None:
    for title, paths in titles.items():
        if len(paths) > 1:
            errors.append(f"duplicate <title> on {', '.join(paths)}: {title[:60]!r}")
    for desc, paths in descs.items():
        if len(paths) > 1:
            errors.append(f"duplicate description on {', '.join(paths)}: {desc[:60]!r}")


def run_checks() -> list[str]:
    """Every problem found, as human-readable strings. Empty means healthy."""
    errors: list[str] = []
    episodes = load_episodes()
    paths = public_paths(episodes)

    check_robots(errors)
    check_sitemap(errors, paths)
    check_episode_slugs(errors, episodes)
    check_episode_guests(errors, episodes)
    check_error_page(errors)

    # Public pages get their JSON-LD parsed in check_page; parse the rest here.
    public_files = {source_file_for(p).resolve() for p in paths}
    for file in site_html_files():
        rel = str(file.relative_to(ROOT))
        html = read(file)
        check_site_html(errors, rel, html)
        check_social_image(errors, rel, html)
        if file.resolve() not in public_files:
            check_structured_data(errors, rel, html)

    titles: dict[str, list[str]] = {}
    descs: dict[str, list[str]] = {}
    for path in paths:
        if not source_file_for(path).is_file():
            errors.append(f"{path}: no source file at {source_file_for(path).name}")
            continue
        check_page(errors, path, titles, descs)
    check_duplicates(errors, titles, descs)

    return errors


def main() -> int:
    errors = run_checks()
    if errors:
        print(f"SEO validation FAILED with {len(errors)} problem(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"SEO validation passed: {len(public_paths(load_episodes()))} public URLs, all checks green.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
