"""Tests for check_freshness.py. Run: python3 -m unittest discover tests"""

import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from check_freshness import missing_episodes

SITE = [{"title": "Old Episode | Jane Doe", "guest": "Jane Doe", "date": "2026-11-19", "guid": "g-old"}]


def item(title, day, guid):
    return {"title": title, "guest": title.split("|")[-1].strip(), "date": day, "guid": guid}


class MissingEpisodesTests(unittest.TestCase):
    def test_site_with_every_episode_is_current(self):
        feed = [item("Old Episode | Jane Doe", "2026-11-19", "g-old")]
        self.assertEqual(missing_episodes(feed, SITE, date(2026, 12, 11)), [])

    def test_episode_missing_past_the_grace_period_is_reported(self):
        feed = [item("New Episode | Sam Roe", "2026-12-08", "g-new")] + [item("Old Episode | Jane Doe", "2026-11-19", "g-old")]
        self.assertEqual(missing_episodes(feed, SITE, date(2026, 12, 11)), ["New Episode | Sam Roe"])

    def test_episode_released_yesterday_is_still_within_grace(self):
        feed = [item("New Episode | Sam Roe", "2026-12-10", "g-new")]
        self.assertEqual(missing_episodes(feed, SITE, date(2026, 12, 11)), [])

    def test_retitled_episode_matches_by_guid(self):
        feed = [item("Old Episode, Retitled | Jane Doe", "2026-11-19", "g-old")]
        self.assertEqual(missing_episodes(feed, SITE, date(2026, 12, 11)), [])
