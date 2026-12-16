#!/usr/bin/env python3
"""
Make the guest portraits used across the site.

Each episode's cover art (the feed's <itunes:image>) already carries a photo of
the guest. This cuts that photo out, tones it to the site's ink and cream so 22
differently lit photos read as one series, and writes two WebP sizes:

  portraits/<slug>.webp      720 x 900   cover and episode pages
  portraits/<slug>-sm.webp   360 x 450   cards and lists

Only missing portraits are made, so a normal sync downloads nothing. Use
--all, or name slugs, to rebuild after editing portrait_crops.py.

A cover with no crop on file is used whole, and its slug is noted in
portraits/uncropped.txt. Add the crop later and the next run replaces it.

A failure here must never hold up a new episode: problems are warnings, the
exit code stays 0, and pages fall back to a printed issue number when a
portrait is missing (see portraits.py).
"""

from __future__ import annotations

import io
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageOps

import portraits
from portrait_crops import PORTRAIT_CROPS
from portraits import FULL_SIZE, SMALL_SIZE, portrait_file
from seo_urls import episode_slug
from sync_latest_episode import (
    ITUNES_NS,
    discover_feed_url,
    fetch_text,
    load_episodes,
    norm_title,
    warn,
)

COVER_UNITS = 1400  # portrait_crops.py measures covers in this size
INK = (20, 19, 15)
PAPER = (243, 232, 207)
MID = (142, 125, 102)  # a touch warmer than halfway, or skin reads olive on cream
WEBP_QUALITY = 72
MAX_IMAGE_BYTES = 25 * 1024 * 1024
IMAGE_TIMEOUT_SECONDS = 60


def uncropped_file() -> Path:
    return portraits.PORTRAIT_DIR / "uncropped.txt"


def read_uncropped() -> set[str]:
    path = uncropped_file()
    return set(path.read_text(encoding="utf-8").split()) if path.exists() else set()


def art_urls(feed_xml: str) -> dict[str, str]:
    """Cover art URL by feed guid, and by normalised title as a backup key."""
    urls: dict[str, str] = {}
    for item in ET.fromstring(feed_xml).iter("item"):
        image = item.find(f"{ITUNES_NS}image")
        href = (image.get("href") or "").strip() if image is not None else ""
        if not href:
            continue
        for key in ((item.findtext("guid") or "").strip(), norm_title(item.findtext("title") or "")):
            if key:
                urls[key] = href
    return urls


def fetch_image(url: str) -> Image.Image:
    """Download one cover. Only https, and never more than MAX_IMAGE_BYTES."""
    if urllib.parse.urlparse(url).scheme != "https":
        raise ValueError(f"refusing a non-https image URL: {url}")
    request = urllib.request.Request(url, headers={"User-Agent": "podcast-site-sync"})
    with urllib.request.urlopen(request, timeout=IMAGE_TIMEOUT_SECONDS) as response:
        data = response.read(MAX_IMAGE_BYTES + 1)
    if len(data) > MAX_IMAGE_BYTES:
        raise ValueError(f"image is larger than {MAX_IMAGE_BYTES} bytes: {url}")
    return Image.open(io.BytesIO(data)).convert("RGB")


def crop_portrait(cover: Image.Image, crop: tuple[int, int, int] | None) -> Image.Image:
    """The guest, cut 4:5. With no crop on file, the whole cover on paper."""
    if crop is None:
        side = FULL_SIZE[0]
        canvas = Image.new("RGB", FULL_SIZE, cover.resize((1, 1)).getpixel((0, 0)))
        canvas.paste(cover.resize((side, side), Image.LANCZOS), (0, (FULL_SIZE[1] - side) // 2))
        return canvas
    scale = cover.width / COVER_UNITS
    left, top, width = (value * scale for value in crop)
    box = tuple(round(v) for v in (left, top, left + width, top + width * FULL_SIZE[1] / FULL_SIZE[0]))
    return cover.crop(box)


def tone(image: Image.Image) -> Image.Image:
    """Ink-and-cream, like one print run: shadows in --ink, highlights in --cream."""
    grey = ImageOps.autocontrast(ImageOps.grayscale(image), cutoff=(0.5, 1))
    return ImageOps.colorize(grey, black=INK, mid=MID, white=PAPER)


def write_portrait(slug: str, cover: Image.Image) -> None:
    """Both sizes, each moved into place whole so a killed run leaves no half file."""
    toned = tone(crop_portrait(cover, PORTRAIT_CROPS.get(slug)))
    for size, small in ((FULL_SIZE, False), (SMALL_SIZE, True)):
        path = portrait_file(slug, small=small)
        partial = path.with_suffix(".webp.tmp")
        toned.resize(size, Image.LANCZOS).save(partial, "WEBP", quality=WEBP_QUALITY, method=6)
        partial.replace(path)


def wanted_slugs(slugs: list[str], args: list[str]) -> list[str]:
    if "--all" in args:
        return slugs
    if args:
        return [s for s in slugs if s in args]
    now_cropped = {slug for slug in read_uncropped() if slug in PORTRAIT_CROPS}
    return [
        s for s in slugs
        if s in now_cropped or not (portrait_file(s).exists() and portrait_file(s, small=True).exists())
    ]


def make_portraits(todo: list[str], by_slug: dict[str, dict], urls: dict[str, str]) -> set[str]:
    """Write each portrait it can, warn about the rest, return the slugs made."""
    made: set[str] = set()
    for slug in todo:
        ep = by_slug[slug]
        url = urls.get(str(ep.get("guid") or "")) or urls.get(norm_title(ep.get("title", "")))
        if not url:
            warn(f"No cover art in the feed for {slug}")
            continue
        try:
            write_portrait(slug, fetch_image(url))
        except Exception as exc:  # one bad image must not stop the others
            warn(f"Could not make a portrait for {slug}: {exc}")
            continue
        made = made | {slug}
        print(f"  wrote portraits/{slug}.webp")
        if slug not in PORTRAIT_CROPS:
            warn(f"{slug} uses its whole cover; add a crop to portrait_crops.py for a proper portrait")
    return made


def record_uncropped(made: set[str]) -> None:
    before = read_uncropped()
    after = (before - made) | {slug for slug in made if slug not in PORTRAIT_CROPS}
    if after:
        uncropped_file().write_text("\n".join(sorted(after)) + "\n", encoding="utf-8")
    elif before:
        uncropped_file().unlink()


def main(args: list[str]) -> int:
    _, episodes = load_episodes()
    by_slug = {episode_slug(ep): ep for ep in episodes}
    todo = wanted_slugs(list(by_slug), args)
    if not todo:
        print("Every episode has a portrait.")
        return 0
    portraits.PORTRAIT_DIR.mkdir(exist_ok=True)
    try:
        urls = art_urls(fetch_text(discover_feed_url()))
    except Exception as exc:  # never block the sync on a picture
        warn(f"Could not read cover art from the feed ({exc}); portraits unchanged")
        return 0
    record_uncropped(make_portraits(todo, by_slug, urls))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
