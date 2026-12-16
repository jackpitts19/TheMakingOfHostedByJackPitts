"""
Where the guest stands in each episode's cover art.

One entry per slug: (left, top, width) in the units of a 1400px square cover.
Portraits are 4:5, so the height is width * 1.25. The box keeps the guest and
leaves out the logo and lettering on the right of the cover.

A new episode needs no entry: generate_portraits.py then sets the whole cover
on the page colour, uncropped, so nothing is ever cut badly. Add a line here
to give that guest a proper portrait.
"""

PORTRAIT_CROPS: dict[str, tuple[int, int, int]] = {
    "jessica-freiburg": (20, 20, 715),
    "58-acquisitions-2-5-billion-in-exits": (40, 60, 740),
    "melissa-banko": (668, 690, 440),
    "from-selling-ice-to-building-a-140-person-pet-care-business-scott-burnley": (60, 60, 720),
    "how-four-veterans-built-four-branches-bourbon-rick-franco-mike-trott": (0, 170, 850),
    "dave-moorman": (0, 80, 710),
    "davies-hood-of-induron-protective-coatings": (0, 40, 750),
    "concentrate-ai": (490, 30, 900),
    "nishank-gite": (0, 20, 780),
    "alex-dixon": (0, 60, 770),
    "david-sauers": (40, 20, 735),
    "jesse-choe": (0, 20, 770),
    "shane-crocker": (0, 30, 740),
    "dave-menz": (0, 70, 685),
    "lou-mongello": (105, 50, 595),
    "niilo-pirttij-rvi": (80, 80, 610),
    "kris-carlson": (70, 130, 640),
    "ian-hicks": (90, 150, 605),
    "robbie-ferman": (30, 380, 670),
    "doug-taylor": (90, 140, 615),
    "adam-stevenson": (60, 60, 635),
    "gary-dennis": (30, 60, 660),
}
