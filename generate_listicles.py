#!/usr/bin/env python3
"""
Write the podcast listicles into articles/.

Content lives in listicles/*.py; rendering in listicle_render.py. Each
listicle links to the other listicles and to the hand-written guides, so
they reinforce each other in search.

It also rewrites the two blocks that link the lists from the rest of the
site, so a new list is linked everywhere the moment it is generated:
  articles.html  between LISTS:START and LISTS:END (one card per list)
  index.html     between HOME_LISTS:START and HOME_LISTS:END (a link grid)

Run after editing any listicle, then run generate_sitemap.py and
validate_seo.py (the sitemap picks the pages up from articles/ by itself).
Output is deterministic, so re-running without changes leaves git clean.
"""

from __future__ import annotations

import sys

from html import escape

from listicle_render import article_path, render
from listicles import ALL
from seo_urls import ARTICLES_DIR, ROOT, guide_pages

ARTICLES_HTML = ROOT / "articles.html"
INDEX_HTML = ROOT / "index.html"
HUB_MARKERS = ("<!-- LISTS:START (generate_listicles.py; do not hand-edit) -->", "<!-- LISTS:END -->")
HOME_MARKERS = ("<!-- HOME_LISTS:START (generate_listicles.py; do not hand-edit) -->", "<!-- HOME_LISTS:END -->")


def related_for(slug: str) -> list[tuple[str, str]]:
    """Every other list, then every hand-written guide, then the archive."""
    others = [(article_path(d["slug"]), d["headline"]) for d in ALL if d["slug"] != slug]
    return [*others, *guide_pages(), ("/articles", "All articles")]


def hub_cards() -> str:
    cards = []
    for d in ALL:
        cards.append(
            f'    <a class="card" href="{article_path(d["slug"])}">\n'
            f'      <div class="kicker">{escape(d["kicker"])}</div>\n'
            f'      <h2>{escape(d["headline"])}</h2>\n'
            f'      <p>{escape(d["og_description"])}</p>\n'
            f'      <span class="read">See the list <span aria-hidden="true">&rarr;</span></span>\n'
            f'    </a>'
        )
    return "\n".join(cards)


def home_links() -> str:
    return "\n".join(
        f'      <a href="{article_path(d["slug"])}">{escape(d["headline"])} <span aria-hidden="true">&rarr;</span></a>'
        for d in ALL
    )


def replace_block(path, markers: tuple[str, str], body: str) -> None:
    """Swap the text between two markers. Fails loudly if either is missing."""
    html = path.read_text(encoding="utf-8")
    start, end = markers
    i, j = html.find(start), html.find(end)
    if i < 0 or j < i:
        raise SystemExit(f"{path.name}: missing {start!r} / {end!r} markers")
    updated = html[: i + len(start)] + "\n" + body + "\n" + html[j:]
    if updated != html:
        path.write_text(updated, encoding="utf-8")


def main() -> int:
    slugs = [d["slug"] for d in ALL]
    if len(set(slugs)) != len(slugs):
        print(f"duplicate listicle slugs: {slugs}", file=sys.stderr)
        return 1
    for data in ALL:
        out = ARTICLES_DIR / f"{data['slug']}.html"
        out.write_text(render(data, related_for(data["slug"])), encoding="utf-8")
        print(f"wrote {out.relative_to(ARTICLES_DIR.parent)}")
    replace_block(ARTICLES_HTML, HUB_MARKERS, hub_cards())
    replace_block(INDEX_HTML, HOME_MARKERS, home_links())
    print("updated the list links on articles.html and index.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
