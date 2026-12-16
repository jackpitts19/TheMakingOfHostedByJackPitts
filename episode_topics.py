"""
Topics for the filter on /episodes.

Each tag comes from that episode's own description, never from a guess about
the guest. A new episode needs no entry: it still appears under "All episodes"
and simply has no topic until a line is added here.
"""

from __future__ import annotations

TOPICS: tuple[tuple[str, str], ...] = (
    ("starting", "Starting out"),
    ("deals", "Buying and selling"),
    ("family", "Family business"),
    ("leading", "Leadership"),
    ("main-street", "Main Street"),
    ("technology", "AI and software"),
    ("second-act", "Career changes"),
)

EPISODE_TOPICS: dict[str, tuple[str, ...]] = {
    "jessica-freiburg": ("leading",),
    "58-acquisitions-2-5-billion-in-exits": ("deals", "leading"),
    "melissa-banko": ("starting", "deals", "leading"),
    "from-selling-ice-to-building-a-140-person-pet-care-business-scott-burnley": ("leading", "main-street", "second-act"),
    "how-four-veterans-built-four-branches-bourbon-rick-franco-mike-trott": ("starting",),
    "dave-moorman": ("deals", "leading", "technology"),
    "davies-hood-of-induron-protective-coatings": ("deals", "family", "leading"),
    "concentrate-ai": ("starting", "technology"),
    "nishank-gite": ("starting", "technology"),
    "alex-dixon": ("leading",),
    "david-sauers": ("starting", "leading", "main-street"),
    "jesse-choe": ("starting", "technology"),
    "shane-crocker": ("family", "leading"),
    "dave-menz": ("deals", "main-street", "second-act"),
    "lou-mongello": ("second-act",),
    "niilo-pirttij-rvi": ("starting", "technology", "second-act"),
    "kris-carlson": ("leading", "second-act"),
    "robbie-ferman": ("starting", "second-act"),
    "doug-taylor": ("deals", "family", "main-street"),
    "adam-stevenson": ("starting",),
    "gary-dennis": ("starting", "deals", "main-street", "second-act"),
}


def topics_for(slug: str) -> tuple[str, ...]:
    return EPISODE_TOPICS.get(slug, ())
