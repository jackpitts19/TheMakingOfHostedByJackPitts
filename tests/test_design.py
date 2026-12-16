"""Portraits, the homepage sections, the topic filter, and the on-demand players."""

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

import portraits  # noqa: E402
import update_home_fallback as home  # noqa: E402
from episode_topics import EPISODE_TOPICS, TOPICS  # noqa: E402
from generate_episode_archive import build_page  # noqa: E402
from generate_episode_pages import (  # noqa: E402
    build_app_links,
    build_description,
    build_play_buttons,
    card_title_html,
    description_paragraphs,
    load_episodes,
)
from portrait_crops import PORTRAIT_CROPS  # noqa: E402
from seo_urls import episode_slug  # noqa: E402
from site_nav import FONT_FALLBACK_CSS  # noqa: E402

try:
    from PIL import Image
    import generate_portraits
except ImportError:  # the page generators must work without Pillow
    Image = generate_portraits = None

VIDEO = "https://www.youtube.com/watch?v=abcdefghijk"
EPISODE = {"title": "The Making Of Jane Doe: From A to B", "guest": "Jane Doe", "slug": "jane-doe", "date": "2026-01-02",
           "dateLabel": "January 2, 2026", "duration": "40 min", "description": "Jane went from A to B.", "links": {}}


class PortraitMarkupTests(unittest.TestCase):
    def test_missing_portrait_falls_back_to_the_issue_number(self):
        html = portraits.portrait_html(EPISODE, 7, "100px")
        self.assertNotIn("<img", html)
        self.assertIn("07", html)

    def test_lead_image_is_not_lazy_and_others_are(self):
        ep = next(e for e in load_episodes() if e["slug"] == "alex-dixon")  # the newest may have no portrait yet
        self.assertNotIn('loading="lazy"', portraits.portrait_html(ep, 1, "1px", priority=True))
        self.assertIn('loading="lazy"', portraits.portrait_html(ep, 1, "1px"))

    def test_alt_names_the_guest_unless_decorative(self):
        ep = next(e for e in load_episodes() if e["slug"] == "alex-dixon")
        self.assertIn('alt="Alex Dixon, Resorts World Las Vegas"', portraits.portrait_html(ep, 1, "1px"))
        self.assertIn('alt=""', portraits.portrait_html(ep, 1, "1px", decorative=True))

    def test_every_portrait_on_every_page_exists(self):
        pages = [*ROOT.glob("*.html"), *(ROOT / "episodes").glob("*.html")]
        for page in pages:
            for src in re.findall(r"/portraits/([\w-]+\.webp)", page.read_text(encoding="utf-8")):
                self.assertTrue((portraits.PORTRAIT_DIR / src).exists(), f"{page.name}: {src}")

    def test_transition_names_are_unique_on_each_page(self):
        # One duplicate makes the browser drop the whole page transition.
        for page in [*ROOT.glob("*.html"), *(ROOT / "episodes").glob("*.html")]:
            names = re.findall(r"view-transition-name: ([\w-]+)", page.read_text(encoding="utf-8"))
            self.assertEqual(len(names), len(set(names)), page.name)

    def test_site_css_carries_the_same_shared_rules(self):
        css = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn(portraits.PORTRAIT_CSS.strip(), css)
        self.assertIn(FONT_FALLBACK_CSS.strip(), css)


@unittest.skipIf(Image is None, "Pillow is not installed")
class PortraitGeneratorTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.patch(portraits, "PORTRAIT_DIR", self.dir)
        self.patch(generate_portraits, "load_episodes", lambda: ("", [dict(EPISODE, guid="g1")]))
        self.patch(generate_portraits, "discover_feed_url", lambda: "https://example.com/feed")
        self.patch(generate_portraits, "warn", lambda message: None)

    def patch(self, target, name, value):
        patcher = mock.patch.object(target, name, value)
        patcher.start()
        self.addCleanup(patcher.stop)

    def feed(self, text):
        self.patch(generate_portraits, "fetch_text", lambda url: text)

    FEED = (
        '<rss xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"><channel><item><title>x</title><guid>g1</guid>'
        '<itunes:image href="https://example.com/a.jpg"/></item></channel></rss>'
    )

    def test_makes_both_sizes_and_leaves_no_partial_files(self):
        self.feed(self.FEED)
        self.patch(generate_portraits, "fetch_image", lambda url: Image.new("RGB", (1400, 1400), "grey"))
        self.assertEqual(generate_portraits.main([]), 0)
        self.assertEqual(Image.open(self.dir / "jane-doe.webp").size, portraits.FULL_SIZE)
        self.assertEqual(Image.open(self.dir / "jane-doe-sm.webp").size, portraits.SMALL_SIZE)
        self.assertEqual(list(self.dir.glob("*.tmp")), [])

    def test_adding_a_crop_later_remakes_the_portrait(self):
        self.feed(self.FEED)
        self.patch(generate_portraits, "fetch_image", lambda url: Image.new("RGB", (1400, 1400), "grey"))
        generate_portraits.main([])
        self.assertEqual(generate_portraits.wanted_slugs(["jane-doe"], []), [])
        self.patch(generate_portraits, "PORTRAIT_CROPS", {"jane-doe": (0, 0, 700)})
        self.assertEqual(generate_portraits.wanted_slugs(["jane-doe"], []), ["jane-doe"])
        generate_portraits.main([])
        self.assertFalse((self.dir / "uncropped.txt").exists())

    def test_a_broken_feed_or_image_never_fails_the_sync(self):
        self.feed("not xml")
        self.assertEqual(generate_portraits.main([]), 0)
        self.feed(self.FEED)
        self.patch(generate_portraits, "fetch_image", mock.Mock(side_effect=OSError("down")))
        self.assertEqual(generate_portraits.main([]), 0)
        self.assertEqual(list(self.dir.iterdir()), [])

    def test_refuses_an_image_that_is_not_https(self):
        with self.assertRaises(ValueError):
            generate_portraits.fetch_image("file:///etc/passwd")

    def test_crops_stay_inside_the_cover(self):
        for slug, (left, top, width) in PORTRAIT_CROPS.items():
            self.assertLessEqual(left + width, generate_portraits.COVER_UNITS, slug)
            self.assertLessEqual(top + width * 1.25, generate_portraits.COVER_UNITS, slug)


class HomepageTests(unittest.TestCase):
    def test_headline_drops_the_name_set_beside_it(self):
        cases = {
            "From Law to Disney | Jane Doe": "From Law to Disney",
            "The Making Of Jane Doe: From Law to Disney": "From Law to Disney",
            "Jane Doe: From Law to Disney": "From Law to Disney",
            "58 Deals: Jane Doe on Buying": "58 Deals",
            "Buying a Business": "Buying a Business",
        }
        for title, want in cases.items():
            self.assertEqual(home.story_headline(dict(EPISODE, title=title)), want)

    def test_name_only_title_uses_the_written_guest_line(self):
        ep = dict(EPISODE, title="In The Making Of: Jane Doe", guestLine="Founder of Doe Widgets.")
        self.assertEqual(home.story_headline(ep), "Founder of Doe Widgets.")

    def test_titles_are_escaped(self):
        cover = home.build_cover(dict(EPISODE, title="<b>x</b>"), 1)
        self.assertNotIn("<b>", cover)

    def test_start_here_picks_are_live_episodes(self):
        slugs = {episode_slug(ep) for ep in load_episodes()}
        self.assertEqual([slug for slug, _, _ in home.START_HERE if slug not in slugs], [])

    def test_homepage_shows_the_newest_episode_and_loads_no_episode_script(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        cover = html.split("FALLBACK:COVER:START")[1].split("FALLBACK:COVER:END")[0]
        self.assertIn(f'/episodes/{episode_slug(load_episodes()[0])}"', cover)
        self.assertNotIn("episodes.js\"", html)
        self.assertNotIn("<iframe", html)

    def test_schema_lists_recent_episodes(self):
        block = re.search(r">(\{.*\})<", home.build_schema(load_episodes()), re.S).group(1)
        items = json.loads(block)["itemListElement"]
        self.assertEqual(len(items), home.SCHEMA_COUNT)
        self.assertEqual(items[0]["item"]["@type"], "PodcastEpisode")


class ArchiveTopicTests(unittest.TestCase):
    def test_tags_are_known_topics_on_live_episodes(self):
        slugs = {episode_slug(ep) for ep in load_episodes()}
        known = {key for key, _ in TOPICS}
        for slug, topics in EPISODE_TOPICS.items():
            self.assertIn(slug, slugs)
            self.assertLessEqual(set(topics), known, slug)

    def test_no_topic_leads_to_a_single_episode(self):
        for key, label in TOPICS:
            self.assertGreater(sum(key in topics for topics in EPISODE_TOPICS.values()), 1, label)

    def test_untagged_episode_is_listed_and_filter_is_hidden_without_js(self):
        html = build_page([EPISODE])
        self.assertIn('href="/episodes/jane-doe"', html)
        self.assertRegex(html, r'<div class="topics"[^>]* hidden>')
        self.assertIn(".topics[hidden] { display: none; }", html)


class CardTitleTests(unittest.TestCase):
    def test_guest_after_a_pipe_goes_below_the_headline(self):
        self.assertEqual(card_title_html("A & B | Jane Doe"), 'A &amp; B <span class="title-guest">Jane Doe</span>')
        self.assertEqual(card_title_html("The Making Of Jane Doe"), "The Making Of Jane Doe")


class PlayerTests(unittest.TestCase):
    def test_no_page_loads_a_player_before_it_is_asked_for(self):
        for page in [*ROOT.glob("*.html"), *(ROOT / "episodes").glob("*.html")]:
            self.assertNotIn("<iframe", page.read_text(encoding="utf-8"), page.name)

    def test_watch_and_listen_are_real_links(self):
        ep = dict(EPISODE, appleEpisodeId="9", links={"youtube": VIDEO, "apple": "https://podcasts.apple.com/x?i=9"})
        _, html = build_play_buttons(ep, "Jane Doe")
        self.assertIn(f'href="{VIDEO}"', html)
        self.assertIn("youtube-nocookie.com/embed/abcdefghijk", html)
        self.assertIn('href="https://podcasts.apple.com/x?i=9"', html)

    def test_no_watch_button_when_the_video_link_is_only_the_channel(self):
        ep = dict(EPISODE, links={"youtube": "https://www.youtube.com/channel/UC0"})
        self.assertNotIn("Watch", build_play_buttons(ep, "Jane Doe")[1])

    def test_video_that_cannot_be_embedded_opens_on_youtube(self):
        ep = next(e for e in load_episodes() if e["slug"] == "doug-taylor")
        _, html = build_play_buttons(ep, "Doug Taylor")
        self.assertIn("Watch on YouTube", html)
        self.assertNotIn("youtube-nocookie", html)

    def test_platform_urls_are_escaped(self):
        html = build_app_links(dict(EPISODE, links={"apple": 'https://x.com/?i=1"onclick="x'}), "Jane")
        self.assertNotIn('"onclick="', html)


class DescriptionTests(unittest.TestCase):
    def test_paragraphs_keep_every_word_in_order(self):
        for ep in load_episodes():
            text = ep["description"]
            self.assertEqual(" ".join(description_paragraphs(text)).split(), text.split(), ep["slug"])

    def test_addresses_become_links_and_markup_is_escaped(self):
        html = build_description(dict(EPISODE, description="See <b>this</b>. Learn more: https://example.com/a. Bye."))
        self.assertIn('href="https://example.com/a"', html)
        self.assertIn("&lt;b&gt;", html)


if __name__ == "__main__":
    unittest.main()
