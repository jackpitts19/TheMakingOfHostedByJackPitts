#!/usr/bin/env python3
"""
Fail loudly if the site is behind the show's feed.

Runs at the end of the episode sync, whatever happened in the steps before
it. It asks the feed for every episode and checks each one against
episodes.js with the sync's own matcher. If an episode has been in the feed
for longer than GRACE_DAYS and the site still lacks it, the check exits 1:
the run turns red and the workflow opens the "Episode sync is failing" issue.
A feed outage is only a warning, because then nothing can be compared.
"""

from __future__ import annotations

import sys
from datetime import date, datetime, timedelta, timezone

import sync_latest_episode as sync

# Feed dates are whole days (UTC) and the sync runs twice a day, so an
# episode gets the rest of its release day plus one more day to arrive.
GRACE_DAYS = 1


def missing_episodes(feed_items: list[dict], episodes: list[dict], today: date) -> list[str]:
    """Titles of feed episodes past the grace period that the site lacks."""
    cutoff = today - timedelta(days=GRACE_DAYS)
    missing = []
    for item in feed_items:
        try:
            released = date.fromisoformat(item.get("date", ""))
        except ValueError:
            continue
        if released >= cutoff:
            continue
        if sync._find_match(item, episodes) is None:
            missing.append(item.get("title", "(untitled)"))
    return missing


def main() -> int:
    try:
        feed_items = sync.fetch_feed_items()
    except RuntimeError as exc:
        sync.warn(f"freshness check skipped, feed unavailable: {exc}")
        return 0
    _, episodes = sync.load_episodes()
    missing = missing_episodes(feed_items, episodes, datetime.now(timezone.utc).date())
    if missing:
        print("::error::The site is missing episodes that are in the show's feed:")
        for title in missing:
            print(f"  - {title}")
        return 1
    print(f"Site is current: {len(episodes)} episodes, nothing in the feed is missing.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
