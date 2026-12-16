#!/usr/bin/env python3
"""
Write the episode sections of the homepage (index.html) from episodes.js.

The homepage is plain HTML: what a visitor, a search engine and an AI crawler
see is the same markup, and the page never loads episodes.js. (It used to be
drawn twice, once here and once by a script in the page, and the two had to be
kept in step by hand.)

It updates these zones in index.html:
  - Masthead: issue number, month, and the episode count.
  - COVER: the newest episode.
  - RECENT: the four episodes before it.
  - CATALOG: "Where to start", the hand-picked episodes in START_HERE.
  - SCHEMA: the ItemList of recent episodes as JSON-LD.

Run after generate_portraits.py, so a new guest's portrait is found.
Safe to run repeatedly; output is deterministic for a given episodes.js.
"""

from __future__ import annotations

import re
import sys
from datetime import datetime
from html import escape

from generate_episode_pages import json_ld_script, load_episodes, split_title, written_guest_line
from portraits import guest_name, portrait_html
from seo_urls import ROOT, episode_path, episode_slug, to_url
from sync_latest_episode import truncate_at_word

INDEX_HTML = ROOT / "index.html"

RECENT_COUNT = 4  # fills one row on a wide screen, two on a tablet
SCHEMA_COUNT = 12
SCHEMA_DESCRIPTION_LIMIT = 300

COVER_SIZES = "(max-width: 860px) calc(100vw - 32px), 430px"
RECENT_SIZES = "(max-width: 600px) 112px, (max-width: 1100px) 44vw, 260px"
START_SIZES = "(max-width: 600px) 112px, 220px"

# Editors' picks for someone new to the show: (episode slug, why, the story).
# The stories are written by hand from each episode.
START_HERE: tuple[tuple[str, str, str], ...] = (
    (
        "gary-dennis",
        "The first episode",
        "A side-hustle idea became Mammoth Holdings' first self-serve car wash. "
        "More than thirty acquisitions followed.",
    ),
    (
        "alex-dixon",
        "Running something huge",
        "Grew up in Las Vegas as a third-generation casino employee, worked on "
        "Disney's Pixar deal at Goldman Sachs, and later ran Resorts World Las Vegas.",
    ),
    (
        "dave-menz",
        "Buying a business",
        "Grew up poor in Flint. Spent seventeen years in a corporate job, then "
        "bought a laundromat that was losing money and worked ninety-hour weeks to fix it.",
    ),
    (
        "doug-taylor",
        "As covered in the Riverside-Brookfield Landmark",
        "Known as the Candyman. Built Taylor's Candy from a small family-run "
        "operation into a candy distribution and manufacturing business.",
    ),
)


def pad(n: int) -> str:
    return f"{n:02d}"


def story_headline(ep: dict) -> str:
    """The episode's own title without the guest's name, which is set beside it.

    "From Law to Disney | Lou M" and "The Making Of Lou M: From Law to Disney"
    both give "From Law to Disney", and so does "From Law to Disney: Lou M on
    Pixie Dust". A title that is nothing but the name gives
    the hand-written guest line.
    """
    title = (ep.get("title") or "").strip()
    guest = guest_name(ep)
    if " | " in title:
        return title.rsplit(" | ", 1)[0].strip()
    head, colon, rest = title.partition(":")
    if colon and guest and guest in head:
        return rest.strip()
    if guest and rest.strip().startswith(f"{guest} on "):
        return head.strip()
    if guest and split_title(title)[0] == f"The Making Of {guest}":
        return written_guest_line(ep)
    return title


def issue_line(ep: dict, issue: int) -> str:
    bits = [f"Issue No. {pad(issue)}", ep.get("dateLabel", ""), ep.get("duration", "")]
    return "".join(f"<span>{escape(bit)}</span>" for bit in bits if bit)


def name_and_story(ep: dict) -> str:
    """The linked name and headline shared by every card."""
    name = guest_name(ep)
    story = story_headline(ep)
    parts = [f'<span class="story-name">{escape(name)}</span>'] if name else []
    if story:
        parts.append(f'<span class="story-title">{escape(story)}</span>')
    return " ".join(parts)


def build_cover(ep: dict, issue: int) -> str:
    """The buttons, then the newest guest: the reading order phones show."""
    return f"""      <div class="cta-row">
        <a class="btn btn-primary" href="{episode_path(ep)}">Play the latest</a>
        <a class="btn btn-secondary" href="/episodes"><span>All {issue} episodes</span></a>
      </div>
      <a class="cover-story" href="{episode_path(ep)}">
        {portrait_html(ep, issue, COVER_SIZES, decorative=True, priority=True, transition=True)}
        <div class="cover-caption">
          <p class="story-meta"><strong>The latest</strong>{issue_line(ep, issue)}</p>
          <h2>{name_and_story(ep)}</h2>
        </div>
      </a>"""


def build_recent(all_eps: list[dict], total: int) -> str:
    cards = []
    for i, ep in enumerate(all_eps[1 : 1 + RECENT_COUNT], start=1):
        issue = total - i
        cards.append(
            f"""      <li><a class="story" href="{episode_path(ep)}">
        {portrait_html(ep, issue, RECENT_SIZES, decorative=True, transition=True)}
        <div>
          <p class="story-meta">{issue_line(ep, issue)}</p>
          <h3>{name_and_story(ep)}</h3>
        </div>
      </a></li>"""
        )
    return "\n".join(cards)


def build_start_here(all_eps: list[dict], total: int) -> str:
    """The hand-picked episodes. A pick whose slug has gone is skipped, loudly."""
    index = {episode_slug(ep): i for i, ep in enumerate(all_eps)}
    cards = []
    for slug, why, story in START_HERE:
        if slug not in index:
            print(f"WARNING: START_HERE names {slug!r}, which is not in episodes.js", file=sys.stderr)
            continue
        i = index[slug]
        ep = all_eps[i]
        # A portrait may glide between pages only once per page (portraits.py).
        shown_above = i <= RECENT_COUNT
        cards.append(
            f"""      <li><a class="pick" href="{episode_path(ep)}">
        {portrait_html(ep, total - i, START_SIZES, decorative=True, transition=not shown_above)}
        <div>
          <p class="pick-why">{escape(why)}</p>
          <h3>{escape(guest_name(ep))}</h3>
          <p class="pick-story">{escape(story)}</p>
          <p class="story-meta">{issue_line(ep, total - i)}</p>
        </div>
      </a></li>"""
        )
    return "\n".join(cards)


def build_schema(all_eps: list[dict]) -> str:
    items = [
        {
            "@type": "ListItem",
            "position": position,
            "item": {
                "@type": "PodcastEpisode",
                "name": ep.get("title", ""),
                "datePublished": ep.get("date", ""),
                "description": truncate_at_word(ep.get("description") or "", SCHEMA_DESCRIPTION_LIMIT),
                "url": to_url(episode_path(ep)),
                "partOfSeries": {"@id": to_url("/") + "#podcast"},
            },
        }
        for position, ep in enumerate(all_eps[:SCHEMA_COUNT], start=1)
    ]
    payload = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": items}
    return f'<script type="application/ld+json">{json_ld_script(payload)}</script>'


def replace_between(html: str, name: str, inner: str) -> str:
    pattern = re.compile(
        r"(<!-- FALLBACK:" + name + r":START[^>]*-->)(.*?)([ \t]*<!-- FALLBACK:" + name + r":END -->)",
        re.S,
    )
    if not pattern.search(html):
        raise RuntimeError(f"Missing FALLBACK:{name} markers in index.html")
    return pattern.sub(lambda m: m.group(1) + "\n" + inner + "\n" + m.group(3), html)


def set_text(html: str, open_tag: str, close_tag: str, value: str) -> str:
    """Replace the text between two literal tags, everywhere the pair appears.

    Raises when the pattern is absent: a silent no-op here would leave a stale
    value on the homepage while still reporting success.

    The replacement goes through a lambda because re.sub treats a string
    replacement as a template, so a backslash in a title would break it.
    """
    pat = re.compile(re.escape(open_tag) + r".*?" + re.escape(close_tag))
    if not pat.search(html):
        raise RuntimeError(f"index.html: no match for {open_tag!r}...{close_tag!r}")
    return pat.sub(lambda _: open_tag + value + close_tag, html)


def update_masthead(html: str, newest: dict, total: int) -> str:
    html = set_text(html, "<strong data-mast-issue>", "</strong>", f"ISSUE NO. {pad(total)}")
    try:
        month = datetime.strptime(newest.get("date", ""), "%Y-%m-%d").strftime("%B %Y").upper()
    except ValueError:
        print(f"WARNING: could not parse date {newest.get('date')!r}; masthead month left as-is", file=sys.stderr)
        return html
    return set_text(html, "<span data-mast-date>", "</span>", month)


def main() -> int:
    episodes = load_episodes()
    if not episodes:
        raise RuntimeError("episodes.js has no episodes")
    total = len(episodes)

    html = update_masthead(INDEX_HTML.read_text(encoding="utf-8"), episodes[0], total)
    html = replace_between(html, "SCHEMA", build_schema(episodes))
    html = replace_between(html, "COVER", build_cover(episodes[0], total))
    html = replace_between(html, "RECENT", build_recent(episodes, total))
    html = replace_between(html, "CATALOG", build_start_here(episodes, total))

    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"Updated index.html. Cover: {episodes[0].get('title')} (issue {pad(total)})")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
