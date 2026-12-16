"""
The guest portrait as HTML. Used by every page generator.

Kept apart from generate_portraits.py so building pages never needs Pillow.
"""

from __future__ import annotations

from html import escape

from seo_titles import GUEST_ORGS
from seo_urls import ROOT, episode_slug

PORTRAIT_DIR = ROOT / "portraits"
FULL_SIZE = (720, 900)
SMALL_SIZE = (360, 450)  # three pixels per point at the 112px card size


# Used by the generated pages; site.css carries the same block (checked by the
# tests). Where the browser supports it, a picture settles very slightly as it
# scrolls into view. Nothing moves for visitors who ask for reduced motion.
PORTRAIT_CSS = r"""
/* Guest portraits (portraits.py) */
.portrait { display: block; position: relative; overflow: hidden; aspect-ratio: 4 / 5; background: var(--cream-deep); }
.portrait img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 20%; transition: scale .9s cubic-bezier(.2, .7, .2, 1); }
.portrait-blank { display: grid; place-items: center; }
.portrait-blank span { font: italic 700 clamp(34px, 5vw, 84px)/1 "Newsreader", "Newsreader Fallback", Georgia, serif; color: var(--orange-dark); }
@media (hover: hover) {
  a:hover > .portrait img, a:hover .portrait img { scale: 1.035; }
}
@media (prefers-reduced-motion: no-preference) {
  @view-transition { navigation: auto; }
  @supports (animation-timeline: view()) {
    .portrait img[loading="lazy"] { animation: portrait-settle linear both; animation-timeline: view(); animation-range: entry 0% cover 45%; }
  }
}
@keyframes portrait-settle { from { transform: scale(1.09); } to { transform: scale(1); } }
@media (prefers-reduced-motion: reduce) {
  .portrait img { transition: none; }
  a:hover .portrait img { scale: 1; }
}
"""


def portrait_file(slug: str, small: bool = False):
    return PORTRAIT_DIR / f"{slug}{'-sm' if small else ''}.webp"


def guest_name(ep: dict) -> str:
    return (ep.get("guest") or "").strip()


def portrait_alt(ep: dict) -> str:
    """Who is in the picture, plus the company when one is on file."""
    name = guest_name(ep) or ep.get("title", "")
    org = GUEST_ORGS.get(episode_slug(ep), "")
    return f"{name}, {org}" if org and org != name else name


def portrait_html(
    ep: dict,
    issue: int,
    sizes: str,
    *,
    decorative: bool = False,
    priority: bool = False,
    transition: bool = False,
) -> str:
    """One portrait, or the issue number in its place when there is no photo.

    decorative: the guest is already named in the same link, so alt stays empty.
    priority:   the first image on the page; loads at once instead of lazily.
    transition: names the image so it can glide between pages. At most one per
                guest per page, or the browser drops the whole transition.
    """
    slug = episode_slug(ep)
    if not portrait_file(slug).exists():
        return f'<span class="portrait portrait-blank" aria-hidden="true"><span>{issue:02d}</span></span>'
    full = f"/portraits/{slug}.webp"
    srcset = f"{full} {FULL_SIZE[0]}w"
    if portrait_file(slug, small=True).exists():
        srcset = f"/portraits/{slug}-sm.webp {SMALL_SIZE[0]}w, {srcset}"
    load = 'fetchpriority="high"' if priority else 'loading="lazy"'
    style = f' style="view-transition-name: guest-{slug}"' if transition else ""
    alt = "" if decorative else escape(portrait_alt(ep))
    return (
        f'<span class="portrait"><img src="{full}" srcset="{srcset}" sizes="{sizes}" '
        f'width="{FULL_SIZE[0]}" height="{FULL_SIZE[1]}" alt="{alt}" {load} decoding="async"{style} /></span>'
    )
