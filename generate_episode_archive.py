#!/usr/bin/env python3
"""
Generate episodes.html: the crawlable episode archive served at /episodes.

Before this page existed, /episodes and /episodes/ both returned 404 -- the
episode directory had no parent, so every episode page was an orphan reachable
only from the homepage. This page gives the catalog a real, indexable home,
links to every episode without JavaScript, and gives episode breadcrumbs a
genuine second level to point at.

It is named episodes.html rather than episodes/index.html on purpose: Cloudflare
Pages serves a root-level `foo.html` at `/foo` with HTTP 200, which is the
pattern articles.html already uses successfully. A directory index would depend
on trailing-slash normalisation we have not verified in production.

Reads episodes.js (source of truth). Run after generate_episode_pages.py and
before generate_sitemap.py. Safe to run repeatedly; deterministic output.
"""

from __future__ import annotations

import json
import sys
from html import escape

from generate_episode_pages import (
    CSS,
    GUEST_REQUEST,
    card_title_html,
    json_ld_script,
    load_episodes,
)
from episode_topics import TOPICS, topics_for
from portraits import portrait_html
from seo_urls import ROOT, SHOW_CARD_ALT, SHOW_CARD_URL, episode_path, episode_slug, to_url
from site_nav import footer_html, topnav_html
from sync_latest_episode import card_blurb

OUT_FILE = ROOT / "episodes.html"

SITE = "The Making Of Hosted By Jack Pitts"

PAGE_TITLE = "All Episodes | The Making Of Hosted By Jack Pitts"
PAGE_DESC = (
    "Every episode of The Making Of Hosted By Jack Pitts, the entrepreneurship "
    "podcast where founders and family-business owners share how they got "
    "started and grew."
)

ARCHIVE_CSS = r"""
.archive-intro a { color: var(--orange-dark); font-weight: 600; }
.archive-intro {
  font-family: "Newsreader", "Newsreader Fallback", Georgia, "Times New Roman", serif; font-weight: 400;
  font-size: 20px; line-height: 1.6; color: var(--ink-soft);
  max-width: 640px; margin: 0 0 44px;
  text-wrap: pretty;
}
main.wrap { max-width: 960px; }

/* Topics (shown only when JavaScript can use them) */
.topics { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 14px; padding: 0; border: 0; }
.topics[hidden] { display: none; }
.topics button {
  min-height: 44px; padding: 8px 16px; border-radius: 999px; cursor: pointer;
  border: 1.5px solid rgba(20,19,15,0.5); background: transparent; color: var(--ink);
  font: 600 14px/1.2 "Libre Franklin", "Libre Franklin Fallback", "Helvetica Neue", Arial, sans-serif;
  transition: background .15s, color .15s, border-color .15s;
}
.topics button:hover { border-color: var(--orange-dark); color: var(--orange-dark); }
.topics button[aria-pressed="true"] { background: var(--ink); border-color: var(--ink); color: var(--cream); }
.topic-count { margin: 0 0 22px; font-size: 14px; color: var(--ink-soft); }
.topic-count:empty { margin: 0; }
@media (forced-colors: active) {
  .topics button[aria-pressed="true"] { forced-color-adjust: none; background: Highlight; border-color: Highlight; color: HighlightText; }
}

.ep-list { list-style: none; margin: 0; padding: 0; }
.ep-list li { border-top: 1px solid var(--line); }
.ep-list li[hidden] { display: none; }
.ep-list li:last-child { border-bottom: 1px solid var(--line); }
.ep-row {
  display: grid; grid-template-columns: 148px minmax(0, 1fr); gap: 28px; align-items: center;
  text-decoration: none; color: var(--ink); padding: 24px 0;
}
.ep-row .row-meta {
  display: flex; flex-wrap: wrap; gap: 2px 18px; margin-bottom: 8px;
  font-size: 13px; font-weight: 600; color: var(--ink-soft);
}
.ep-row .row-issue { color: var(--orange-dark); }
.ep-row .row-title {
  font-family: "Newsreader", "Newsreader Fallback", Georgia, "Times New Roman", serif; font-weight: 700;
  font-size: clamp(21px, 2.6vw, 28px); line-height: 1.18;
  letter-spacing: -0.012em; margin: 0 0 8px; text-wrap: balance;
  text-decoration: underline transparent; text-decoration-thickness: 1.5px; text-underline-offset: 4px;
  transition: text-decoration-color .25s;
}
.ep-row:hover .row-title { text-decoration-color: var(--orange); }
.ep-row .row-desc {
  font-family: "Newsreader", "Newsreader Fallback", Georgia, "Times New Roman", serif; font-size: 17px; line-height: 1.5;
  color: var(--ink-soft); margin: 0; text-wrap: pretty;
}
/* The newest episode opens the list at a larger size. */
@media (min-width: 721px) {
  .ep-list li:first-child .ep-row { grid-template-columns: 260px minmax(0, 1fr); gap: 36px; padding: 32px 0; }
  .ep-list li:first-child .row-title { font-size: clamp(28px, 3.6vw, 38px); line-height: 1.1; }
  .ep-list li:first-child .row-desc { font-size: 19px; }
}
@media (max-width: 720px) {
  .masthead { padding-top: 22px; }
  .archive-intro { font-size: 18px; margin-bottom: 26px; }
  .ep-row { grid-template-columns: 104px minmax(0, 1fr); gap: 16px; align-items: start; padding: 18px 0; }
  .ep-row .row-meta { font-size: 12px; margin-bottom: 5px; }
  .ep-row .row-title { margin-bottom: 0; }
  /* On a phone the list is for finding an episode; its page has the story. */
  .ep-row .row-desc { display: none; }
  /* One line of topics that scrolls sideways, so the list starts sooner. */
  .topics { flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none; margin: 0 -16px 7px; padding: 7px 16px; }
  .topics::-webkit-scrollbar { display: none; }
  .topics button { flex: none; }
}
"""

PAGE_TMPL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="theme-color" content="#f3e8cf" />
<title>{page_title}</title>
<meta name="description" content="{page_desc}" />
<link rel="canonical" href="{canonical}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="{site}" />
<meta property="og:title" content="{page_title}" />
<meta property="og:description" content="{page_desc}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{og_image}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="{og_image_alt}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{page_title}" />
<meta name="twitter:description" content="{page_desc}" />
<meta name="twitter:image" content="{og_image}" />
<meta name="twitter:image:alt" content="{og_image_alt}" />
<link rel="icon" type="image/svg+xml" href='data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="%23f3e8cf"/><text x="32" y="46" text-anchor="middle" font-family="Georgia,serif" font-weight="900" font-size="42" fill="%23d87a2c">M</text></svg>' />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400..700&family=Newsreader:ital,wght@0,400..700;1,400..700&display=swap" rel="stylesheet" />
<script type="application/ld+json">{json_ld}</script>
<style>{css}</style>
</head>
<body>

<a class="skip-link" href="#main">Skip to content</a>

{topnav}

<main id="main" class="wrap">
  <div class="masthead">
    <span class="issue">THE ARCHIVE</span>
    <span>{count} EPISODES</span>
    <span>HOSTED BY JACK PITTS</span>
  </div>

  <h1 class="hero-title">Every <em>episode</em>.</h1>
  <p class="archive-intro">{count} interviews with founders, owners, and operators, newest first. Written guides for founders are in <a href="/articles">Articles</a>.</p>

  <div class="topics" role="group" aria-label="Show episodes about" hidden>
{topic_buttons}
  </div>
  <p class="topic-count" role="status"></p>

  <ul class="ep-list">
{rows}
  </ul>

  <aside class="book-strip" aria-label="Be a guest">
    <div>
      <h3>Be a guest on <em>the show</em>.</h3>
      <p>About an hour, recorded remotely on Riverside. No prep needed. Email me if you're interested.</p>
    </div>
    <a href="{guest_request}">Be a Guest</a>
  </aside>
</main>

<!--SITE_FOOTER-->

{topic_script}
</body>
</html>
"""
PAGE_TMPL = PAGE_TMPL.replace("<!--SITE_FOOTER-->", footer_html())


# Hides the rows outside one topic. The whole list is in the page, so without
# JavaScript the buttons stay hidden and every episode is there. The topic goes
# in the address after "#", so a filtered view can be shared and Back works,
# and search engines still see a single /episodes page.
TOPIC_SCRIPT = """<script>
(function () {
  var bar = document.querySelector(".topics");
  var count = document.querySelector(".topic-count");
  var rows = Array.prototype.slice.call(document.querySelectorAll(".ep-list > li"));
  var buttons = Array.prototype.slice.call(bar.querySelectorAll("button"));

  function show(topic) {
    var active = buttons.filter(function (b) { return b.value === topic; })[0] || buttons[0];
    var shown = 0;
    rows.forEach(function (row) {
      var match = !active.value || row.dataset.topics.split(" ").indexOf(active.value) > -1;
      row.hidden = !match;
      if (match) shown += 1;
    });
    buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b === active)); });
    // Phones: the row scrolls sideways, so bring the chosen topic into it.
    bar.scrollLeft = active.offsetLeft - bar.offsetLeft - 16;
    return active.textContent + ": " + shown + (shown === 1 ? " episode" : " episodes");
  }
  function choose(topic) { count.textContent = show(topic); }
  function fromAddress() {
    var topic = location.hash.slice(1);
    // "#main" is the skip link, not a topic: leave the list as it is.
    if (topic && !buttons.some(function (b) { return b.value === topic; })) return;
    choose(topic);
  }

  bar.hidden = false;
  bar.addEventListener("click", function (event) {
    var button = event.target.closest("button");
    if (!button) return;
    history.pushState(null, "", button.value ? "#" + button.value : location.pathname);
    choose(button.value);
  });
  window.addEventListener("popstate", fromAddress);
  window.addEventListener("hashchange", fromAddress);
  if (location.hash) fromAddress();
})();
</script>"""

ROW_SIZES = "(max-width: 720px) 104px, 260px"


def pad(n: int) -> str:
    return f"{n:02d}"


def build_row(ep: dict, issue_no: int, is_newest: bool = False) -> str:
    path = episode_path(ep)
    meta_bits = [f'<span class="row-issue">Issue No. {pad(issue_no)}</span>']
    if ep.get("dateLabel"):
        meta_bits.append(f'<span>{escape(ep["dateLabel"])}</span>')
    if ep.get("duration"):
        meta_bits.append(f'<span>{escape(ep["duration"])}</span>')
    desc = escape(card_blurb(ep.get("description", "")))
    portrait = portrait_html(
        ep, issue_no, ROW_SIZES, decorative=True, priority=is_newest, transition=True
    )
    return (
        f'    <li data-topics="{" ".join(topics_for(episode_slug(ep)))}"><a class="ep-row" href="{path}">\n'
        f"      {portrait}\n"
        f"      <div>\n"
        f'      <div class="row-meta">{"".join(meta_bits)}</div>\n'
        f'      <h2 class="row-title">{card_title_html(ep.get("title"))}</h2>\n'
        f'      <p class="row-desc">{desc}</p>\n'
        f"      </div>\n"
        f"    </a></li>"
    )


def build_topic_buttons(episodes: list[dict]) -> str:
    """One button per topic that has episodes, after "All episodes"."""
    used = {topic for ep in episodes for topic in topics_for(episode_slug(ep))}
    choices = [("", "All episodes"), *((key, label) for key, label in TOPICS if key in used)]
    return "\n".join(
        f'    <button type="button" value="{key}" aria-pressed="{"false" if key else "true"}">{escape(label)}</button>'
        for key, label in choices
    )


def build_json_ld(episodes: list[dict]) -> str:
    canonical = to_url("/episodes")
    collection = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "All Episodes",
        "description": PAGE_DESC,
        "url": canonical,
        "isPartOf": {"@type": "PodcastSeries", "@id": to_url("/") + "#podcast", "name": SITE, "url": to_url("/")},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(episodes),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "url": to_url(episode_path(ep)),
                    "name": ep.get("title", ""),
                }
                for i, ep in enumerate(episodes)
            ],
        },
    }
    breadcrumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": SITE, "item": to_url("/")},
            {"@type": "ListItem", "position": 2, "name": "Episodes", "item": canonical},
        ],
    }
    # Same escaping as the episode pages: an unescaped "<" in a title would
    # close the <script> early and take the whole entity with it.
    return json_ld_script([collection, breadcrumbs])


def build_page(episodes: list[dict]) -> str:
    total = len(episodes)
    rows = "\n".join(build_row(ep, total - i, is_newest=i == 0) for i, ep in enumerate(episodes))
    return PAGE_TMPL.format(
        page_title=escape(PAGE_TITLE),
        page_desc=escape(PAGE_DESC),
        canonical=to_url("/episodes"),
        site=escape(SITE),
        og_image=SHOW_CARD_URL,
        og_image_alt=escape(SHOW_CARD_ALT),
        json_ld=build_json_ld(episodes),
        css=CSS + ARCHIVE_CSS,
        count=total,
        rows=rows,
        topic_buttons=build_topic_buttons(episodes),
        topic_script=TOPIC_SCRIPT,
        guest_request=GUEST_REQUEST,
        topnav=topnav_html("/episodes"),
    )


def main() -> int:
    episodes = load_episodes()
    if not episodes:
        raise RuntimeError("episodes.js has no episodes")
    OUT_FILE.write_text(build_page(episodes), encoding="utf-8")
    print(f"Wrote episodes.html with {len(episodes)} episodes -> {to_url('/episodes')}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
