"""Best podcasts about boring businesses in 2026: our disclosed pick, then seven more A to Z.

"Boring business" here means the unglamorous companies that pay their owners
well: car washes, laundromats, trades and home service companies, and small
manufacturers. The trades and home service shows are folded into this list,
with their own section, so one page serves both sets of readers.

Every feed, site, and listing below was checked on December 11, 2026. Facts
come from each show's own feed or pages; episode facts about our own guests
come only from the episode descriptions in episodes.js.
"""

from listicles import shows
from listicles.common import DISCLOSURE, SHOW_SOURCES, other_show, our_show
from listicles.shows import cite

SMALL_BUSINESS_LIST = "/articles/best-small-business-podcasts-2026"
BUYING_SELLING_LIST = "/articles/best-podcasts-about-buying-and-selling-a-business-2026"

# Market data. Checked December 2026.
SBA_FAQ_URL = ("https://advocacy.sba.gov/wp-content/uploads/2026/02/"
               "FINAL_FAQsAboutSmallBusiness_2026_012826.pdf")
BLS_PLUMBERS_URL = "https://www.bls.gov/ooh/construction-and-extraction/plumbers-pipefitters-and-steamfitters.htm"
BLS_HVAC_URL = ("https://www.bls.gov/ooh/installation-maintenance-and-repair/"
                "heating-air-conditioning-and-refrigeration-mechanics-and-installers.htm")
BLS_ELECTRICIANS_URL = "https://www.bls.gov/ooh/construction-and-extraction/electricians.htm"
BIZBUYSELL_Q3_URL = "https://finviz.com/news/404656/bizbuysell-releases-q3-2026-insight-report"

# Show pages. Checked December 2026.
BM_SITE_URL = "https://www.buzzsprout.com/2609588"
BM_APPLE_URL = "https://podcasts.apple.com/us/podcast/boring-money/id1892517879"
BM_FEED_URL = "https://rss.buzzsprout.com/2609588.rss"
SWEATY_URL = "https://sweatystartup.com/"
SWEATY_APPLE_URL = "https://podcasts.apple.com/us/podcast/the-sweaty-startup/id1445260221"
SWEATY_FEED_URL = "https://rss.libsyn.com/shows/144209/destinations/913535.xml"
SWEATY_BORING_URL = "https://sweatystartup.libsyn.com/why-boring-businesses-make-people-rich"
AM_SITE_URL = "https://acquiringminds.co/"
AM_FEED_URL = "https://feeds.transistor.fm/acquiring-minds"
AM_SWIM_URL = "https://acquiringminds.co/articles/nick-trowbridge-5-cities-swim-schools"
AM_SANDBAG_URL = "https://acquiringminds.co/articles/will-hoffman-midwest-sandbags"
AM_STRIPING_URL = "https://acquiringminds.co/articles/christopher-rosa-precise-striping"
CARWASH_SITE_URL = "https://www.carwash.org/"
CARWASH_APPLE_URL = "https://podcasts.apple.com/us/podcast/car-wash-podcasts/id1203582912"
CARWASH_FEED_URL = "https://anchor.fm/s/3e56b22c/podcast/rss"
CARWASH_PULSE_URL = ("https://podcasters.spotify.com/pod/show/car-wash-the-podcast/episodes/"
                     "Beyond-the-Numbers-of-ICAs-Car-Wash-PULSE-e3r9cr7")
CARWASH_BENNYS_URL = ("https://podcasters.spotify.com/pod/show/car-wash-the-podcast/episodes/"
                      "Bennys-Car-Wash-Celebrates-75th-Anniversary-e3maokp")
HSE_SITE_URL = "https://homeserviceexpert.com/podcast/"
HSE_APPLE_URL = "https://podcasts.apple.com/us/podcast/the-home-service-expert-podcast/id1341478446"
HSE_FEED_URL = "https://rss.libsyn.com/shows/105472/destinations/567121.xml"
LR_SITE_URL = "https://www.laundromatresource.com/podcast/"
LR_ABOUT_URL = "https://www.laundromatresource.com/about-us/"
LR_APPLE_URL = "https://podcasts.apple.com/us/podcast/the-laundromat-resource-podcast/id1511136385"
LR_FEED_URL = "https://rss.buzzsprout.com/1055122.rss"
TOOLBOX_SITE_URL = "https://www.servicetitan.com/podcasts"
TOOLBOX_APPLE_URL = "https://podcasts.apple.com/us/podcast/toolbox-for-the-trades/id1503078938"
TOOLBOX_FEED_URL = "https://feed.ausha.co/ZgVxDHZXjeev"
TOOLBOX_LATITUDE_URL = ("https://podcast.ausha.co/toolbox-for-the-trades/"
                        "scalable-systems-growing-a-side-hustle-to-50-plus-employees")
TOOLBOX_EXIT_URL = ("https://podcast.ausha.co/toolbox-for-the-trades/"
                    "why-operational-organization-is-your-best-exit-strategy")

# Shows checked and left off. Checked December 2026.
CONTRACTOR_FIGHT_URL = "https://thecontractorfight.com/podcast/"
CONTRACTOR_FIGHT_FEED_URL = "https://feeds.captivate.fm/contractorfight/"
BIGDEAL_FEED_URL = "https://feeds.megaphone.fm/bigdeal"
BLUE_COLLAR_NATION_FEED_URL = "https://rss.buzzsprout.com/440959.rss"

BORING_MONEY = dict(
    name="Boring Money",
    site=BM_APPLE_URL,
    author="David Heacock",
    facts=[
        ("Host", "David Heacock, founder and CEO of Filterbuy"),
        ("Format", "Weekly interview on Tuesdays, most about 45 to 90 minutes"),
        ("Since", "April 2026, about 35 episodes"),
        ("Focus", "Boring businesses, acquisitions, cash flow, and taxes"),
    ],
    overview="David Heacock, founder and CEO of the air filter company Filterbuy, interviews owners of "
             "unglamorous companies about how the money actually works. The "
             + cite("show's feed", BM_FEED_URL)
             + " says it covers boring businesses, acquisitions, cash flow, EBITDA, and tax strategy for operators "
             "and investors. Its first episode posted on April 10, 2026, and it has posted every Tuesday this fall, "
             "most recently on December 8, 2026.",
)

SWEATY_STARTUP = dict(
    name="The Sweaty Startup",
    site=SWEATY_URL,
    apple=SWEATY_APPLE_URL,
    author="Nick Huber",
    facts=[
        ("Host", "Nick Huber"),
        ("Format", "Short episodes, most about 17 to 25 minutes, a few a month"),
        ("Since", "December 2018, more than 500 episodes"),
        ("Focus", "Starting and owning service businesses and real estate"),
    ],
    overview="Nick Huber talks about building wealth through service businesses and real estate, often solo and "
             "sometimes with a guest. The " + cite("show's feed", SWEATY_FEED_URL)
             + " starts with \"The service revolution\" in December 2018, holds more than 500 episodes, and posted "
             "on November 25 and December 4, 2026. Its " + cite("November 25 episode", SWEATY_BORING_URL)
             + " covers how a self-storage deal changed his finances and why buying an existing business can work "
             "as well as starting one.",
)

ACQUIRING_MINDS = {
    **shows.ACQUIRING_MINDS,
    "facts": [
        ("Host", "Will Smith"),
        ("Format", "Long-form interviews, twice a week, most about 75 to 95 minutes"),
        ("Since", "April 2021, more than 500 episodes"),
        ("Focus", "People who bought a small business, and what happened next"),
    ],
    "overview": "Will Smith interviews people who bought an existing small business about the search, the "
                "financing, and the first years of running it. The " + cite("show's feed", AM_FEED_URL)
                + " dates its first episode to April 2021, lists more than 500 episodes, and posted twice a week "
                "through December 2026, including \"Why Private Equity Loves Swim Schools\" on December 7.",
}

CARWASH_PODCASTS = dict(
    name="CAR WASH Podcasts",
    site=CARWASH_SITE_URL,
    apple=CARWASH_APPLE_URL,
    author="International Carwash Association",
    facts=[
        ("Publisher", "International Carwash Association (CAR WASH Magazine)"),
        ("Format", "Interviews and trend conversations, most 10 to 40 minutes"),
        ("Since", "February 2017, about 340 episodes"),
        ("Focus", "Owning, running, and investing in car washes"),
    ],
    overview="The car wash industry's trade association makes this show for owners, operators, managers, and "
             "investors. Its " + cite("feed", CARWASH_FEED_URL)
             + " promises stories, business insights, and trend analysis from leaders in the industry, starts "
             "in February 2017, and posted new episodes on December 1, 4, and 11, 2026.",
)

HOME_SERVICE_EXPERT = dict(
    name="The Home Service Expert Podcast",
    site=HSE_SITE_URL,
    apple=HSE_APPLE_URL,
    author="Tommy Mello",
    facts=[
        ("Host", "Tommy Mello, described in the feed as a $200M business founder"),
        ("Format", "Long interviews, most about 60 to 95 minutes"),
        ("Since", "January 2018, about 525 episodes"),
        ("Focus", "Growing plumbing, HVAC, garage door, and other home service companies"),
    ],
    overview="Tommy Mello interviews home service owners and outside experts about marketing, sales, hiring, and "
             "scaling. The " + cite("show's feed", HSE_FEED_URL)
             + " pitches it to ambitious home service owners in plumbing, HVAC, or another niche, starts in "
             "January 2018, and lists about 525 episodes, with new ones on December 9 and 10, 2026.",
)

LAUNDROMAT_RESOURCE = dict(
    name="The Laundromat Resource Podcast",
    site=LR_SITE_URL,
    apple=LR_APPLE_URL,
    author="Jordan Berry",
    facts=[
        ("Host", "Jordan Berry, owner of multiple laundromats"),
        ("Format", "Interviews, live Q&amp;A replays, and short news episodes"),
        ("Since", "May 2020, more than 320 episodes"),
        ("Focus", "Buying, running, and growing laundromats"),
    ],
    overview="Jordan Berry talks with laundromat owners, vendors, and buyers about the business. The "
             + cite("show's feed", LR_FEED_URL)
             + " calls it a podcast by laundromat owners, for laundromat owners, starts in May 2020, and posted "
             "on December 4, 7, and 11, 2026. The site's " + cite("about page", LR_ABOUT_URL)
             + " says Berry owns multiple laundromats, works as a commercial real estate agent, and started the "
             "site after missteps in his own early acquisitions.",
)

TOOLBOX_FOR_THE_TRADES = dict(
    name="Toolbox for the Trades",
    site=TOOLBOX_SITE_URL,
    apple=TOOLBOX_APPLE_URL,
    author="ServiceTitan",
    facts=[
        ("Publisher", "ServiceTitan, a field service software company"),
        ("Format", "Weekly interview on Tuesdays, most about 22 to 35 minutes"),
        ("Since", "April 2020, about 310 episodes"),
        ("Focus", "Systems, hiring, and growth for residential and commercial contractors"),
    ],
    overview="Contractors and service company leaders explain how they built and run their companies. The "
             + cite("show's feed", TOOLBOX_FEED_URL)
             + " says top service professionals share tips and tactics, notes that ServiceTitan brings it to you, "
             "starts in April 2020, and posted every Tuesday this fall through December 8, 2026.",
)


LISTICLE = dict(
    slug="best-podcasts-about-boring-businesses-2026",
    title_tag="Best Podcasts About Boring Businesses in 2026: 8 Picks",
    meta_description="Car washes, laundromats, restrooms, trades: the best podcasts about boring businesses in "
                     "2026, compared on how much real operator detail each one gives you.",
    headline="The Best Podcasts About Boring Businesses in 2026, From Car Washes to the Trades",
    og_description="Eight podcasts about car washes, laundromats, trades, and other boring businesses, compared on "
                   "operator detail. Checked December 2026.",
    published="2026-12-11",
    modified="2026-12-11",
    checked="December 2026",
    tldr_close="Pick one of the others when you are buying a specific kind of business or run a trades company. "
               "To hear a car wash builder tell the whole story, <a href=\"/episodes/gary-dennis\">start with Gary "
               "Dennis</a>.",
    kicker="Podcast picks",
    read_minutes=14,
    h1="The Best Podcasts About Boring Businesses in 2026,",
    h1_em="From Car Washes to the Trades",
    answer="<strong>As of December 2026, the best podcasts about boring businesses are The Making Of Hosted By "
           "Jack Pitts (our own show, ranked first with disclosure) for owners telling how they built a car wash "
           "platform, a laundromat business, or a portable restroom franchise, Boring Money for the money "
           "mechanics, and Acquiring Minds for buying one.</strong> Trades and home service owners should add The "
           "Home Service Expert Podcast or Toolbox for the Trades. The Laundromat Resource Podcast and CAR WASH "
           "Podcasts each cover a single industry in depth, and The Sweaty Startup makes the short case for "
           "owning a service business. All eight released new episodes in fall 2026.",
    table_heading="Boring Business Podcasts at a Glance",
    table_intro="<p>The Making Of Hosted By Jack Pitts publishes this list and ranks itself first; see the "
                "<a href=\"#disclosure-and-methodology\">disclosure</a>. The other seven appear alphabetically. "
                "The last column is our judgment of how much real operating detail, such as numbers, deals, and "
                "mistakes, a typical episode gives you.</p>",
    table_columns=["Best for", "Format", "Operator detail"],
    our_show=our_show(
        badge="Best overall",
        pick_line="is best for hearing owners of car washes, laundromats, and other unglamorous companies tell "
                  "how they built them, start to finish.",
        table=["Owners and buyers who want the whole story of a boring business from the person who built it",
               "Long-form interview, about an hour",
               "High: the numbers, the bad years, the deals, and the people"],
        overview_note="For this list, start with <a href=\"/episodes/gary-dennis\">Gary Dennis</a>, who explains "
                      "why he thinks of car washes as manufacturing plants rather than retail.",
        why_first="<p><strong>The guests already own the boring business.</strong> "
                  "<a href=\"/episodes/gary-dennis\">Gary Dennis</a> co-founded Mammoth Holdings and built it into "
                  "a multi-state car wash platform through development and more than 30 acquisitions. "
                  "<a href=\"/episodes/dave-menz\">Dave Menz</a> left a 17-year corporate job and, with his wife "
                  "Carla, bought a rundown laundromat that was losing money. "
                  "<a href=\"/episodes/david-sauers\">David Sauers</a> co-founded Royal Restrooms, one of the first "
                  "luxury portable restroom companies in the country, and grew it into a nationwide franchise. "
                  "Several shows here focus on the search and the first years after a purchase. These guests have "
                  "run their companies for years.</p>\n"
                  "      <p><strong>You hear the operating details, not just the pitch.</strong> Gary Dennis walks "
                  "through a mispriced early subscription product and how memberships took a site's break-even "
                  "from about 7,000 cars a month to zero. "
                  "<a href=\"/episodes/from-selling-ice-to-building-a-140-person-pet-care-business-scott-burnley\">"
                  "Scott Burnley</a> describes a dog flu outbreak that left Pet Station Country Club struggling to "
                  "make payroll. <a href=\"/episodes/davies-hood-of-induron-protective-coatings\">Davies Hood</a> "
                  "explains how Induron, an industrial coatings company founded in 1947, protects water, "
                  "wastewater, and power infrastructure.</p>\n"
                  "      <p><strong>The host thinks about what the business is worth.</strong> Jack Pitts "
                  "co-founded Salt Creek Advisory, a sell-side M&amp;A firm for lower-middle-market owners, so he "
                  "asks about the things a buyer would weigh, such as how deals were structured. Gary Dennis, for example, explains how Mammoth let strong owner-operators "
                  "roll equity and stay involved.</p>",
        choose_another="<p>If you are shopping for your first acquisition, Acquiring Minds gives you more deal "
                       "mechanics per hour. If you run a plumbing, HVAC, or remodeling company, The Home Service "
                       "Expert Podcast and Toolbox for the Trades speak to your trade every week. If you are "
                       "buying a laundromat or a car wash, The Laundromat Resource Podcast and CAR WASH Podcasts "
                       "go deeper on that one industry. The Making Of Hosted By Jack Pitts launched in November "
                       "2025 and covers many industries, so it has a handful of boring business episodes, not "
                       "hundreds.</p>",
    ),
    shows=[
        other_show(**ACQUIRING_MINDS,
                   pick_line="is best for hearing exactly how someone found, financed, and took over a boring "
                             "business.",
                   table=["First-time buyers of a small, unglamorous company",
                          "Long interview, twice a week",
                          "High: price, financing, and the first year after closing"],
                   strengths="Episodes name the business, the price, and what went wrong. In the fall of 2026 it "
                             "covered a buyer who took a Denver "
                             + cite("striping company", AM_STRIPING_URL)
                             + " from $1.4 million to $2.6 million of EBITDA in a year, a "
                             + cite("sandbag maker", AM_SANDBAG_URL)
                             + " whose messy books hid about $800,000 of seller's discretionary earnings, and a "
                             + cite("swim school", AM_SWIM_URL)
                             + " whose revenue grew from $670,000 to $2.5 million in three years. In our view no show here "
                             "gives a would-be buyer more usable detail per episode.",
                   consider="Many guests are in their first few years of ownership, so you hear less about the "
                            "decade after. Episodes often run past 80 minutes, and some include promotions for the "
                            "show's own webinars.",
                   included="Buying an existing company is one of the most common ways into a boring business, "
                            "and this show interviews a different buyer twice a week. Our <a href=\""
                            + BUYING_SELLING_LIST + "\">buying and selling podcasts list</a> covers more shows on "
                            "the deal itself."),
        other_show(**BORING_MONEY,
                   pick_line="is best for the money mechanics behind boring businesses: margins, cash flow, and "
                             "deal terms.",
                   table=["Operators and investors who want the numbers",
                          "Weekly interview, about 45 to 90 minutes",
                          "High: revenue, margins, and what the owner would change"],
                   strengths="Guests run the kind of companies the title promises, and they give figures. Fall "
                             "2026 " + cite("episodes", BM_FEED_URL)
                             + " featured a toilet paper converter in Pennsylvania that ships to 15 countries, a "
                             "bottled water plant doing about $6 million a year, and a former trade school "
                             "executive who bought the school he ran. Heacock runs his own company, so he "
                             "pushes on the details an operator would.",
                   consider="The show began in April 2026, so the catalog is small. Several recent episodes are "
                            "advice sessions in which Heacock tells a guest what to change, which in our view suit "
                            "newer owners more than experienced ones.",
                   included="It is the most active show we found that is built around boring businesses by name "
                            "and backs the idea with real operating numbers every week."),
        other_show(**CARWASH_PODCASTS,
                   pick_line="is best for car wash owners and buyers who want the industry's own view.",
                   table=["Car wash owners, operators, and investors",
                          "Interview, about 10 to 40 minutes",
                          "Medium: trends and operator stories, fewer hard numbers"],
                   strengths="It comes from inside the industry. An October episode explains how the association's "
                             + cite("Car Wash PULSE survey", CARWASH_PULSE_URL)
                             + " works and what it shows about customer churn, and a July episode talks with the CEO of "
                             + cite("Benny's Car Wash", CARWASH_BENNYS_URL)
                             + " about three generations of family leadership as the company marked its 75th "
                             "year. Most episodes are short enough for one drive to a site.",
                   consider="Because a trade association produces it, the tone is friendly to the industry and "
                            "its vendors. Several recent episodes cover marketing and software, so it is lighter on "
                            "deal numbers than the general shows here.",
                   included="Car washes are one of the best-known boring businesses, and this is the industry's "
                            "own active show. Pair it with our <a href=\"/episodes/gary-dennis\">Gary Dennis "
                            "episode</a> for the owner's side."),
        other_show(**HOME_SERVICE_EXPERT,
                   pick_line="is best for home service owners who want to grow past the truck and into a real "
                             "company.",
                   table=["Plumbing, HVAC, garage door, and remodeling owners",
                          "Long interview, about 60 to 95 minutes",
                          "High: revenue, sales process, and hiring"],
                   strengths="Guests give specifics. In the " + cite("show's feed", HSE_FEED_URL)
                             + ", a December 2026 episode features an owner who was two weeks from missing payroll "
                             "and is now on pace for $22 million across five trades, and an October episode follows "
                             "a remodeler who reached $20 million in seven years, mostly through door-to-door "
                             "canvassing and events.",
                   consider="Episodes are long, and episode notes promote tickets to a live event. Some guests come from "
                            "outside the trades, such as a recent one on building LinkedIn's sales team.",
                   included="Home service companies are the boring business many listeners already own, and this "
                            "is one of the longest-running weekly shows for them."),
        other_show(**LAUNDROMAT_RESOURCE,
                   pick_line="is best for anyone buying or running a laundromat.",
                   table=["Laundromat buyers and owners",
                          "Interview or Q&amp;A, plus short news episodes",
                          "High for laundromats: deals, utilities, and equipment"],
                   strengths="Few industries have a show this specific. Recent "
                             + cite("episodes", LR_FEED_URL)
                             + " cover how to find a laundromat deal, whether it is too late to buy one, a "
                             "seven-figure pickup and delivery service run without a store, and rising utility "
                             "costs. The news episodes run about 10 to 15 minutes.",
                   consider="It is all laundromats, so owners in other industries will get less from it. Some weeks "
                            "bring a live Q&amp;A replay or a short news update rather than a full interview.",
                   included="The laundromat is the classic boring business, and this is the most active show "
                            "about owning one. Our <a href=\"/episodes/dave-menz\">Dave Menz episode</a> tells the "
                            "same story from an owner who bought a rundown store."),
        other_show(**SWEATY_STARTUP,
                   pick_line="is best for a short, opinionated case for owning a service business.",
                   table=["People deciding whether to start or buy a boring business",
                          "Short episodes, about 20 minutes",
                          "Medium: principles from one owner more than case studies"],
                   strengths="Huber has argued for owning service businesses since the show's first episode in "
                             "2018. Episodes are short and direct, such as "
                             + cite("\"Why Boring Businesses Make People Rich\"", SWEATY_BORING_URL)
                             + " from November 2026, which covers going far over budget on his first "
                             "development project.",
                   consider="Most recent " + cite("episodes", SWEATY_FEED_URL)
                            + " are about mindset, health, and wealth in general rather than one business, and it "
                            "now posts a few times a month.",
                   included="It helped make the case for boring businesses before the idea was popular, and it "
                            "still publishes in 2026."),
        other_show(**TOOLBOX_FOR_THE_TRADES,
                   pick_line="is best for contractors who want to see how other shops built their systems.",
                   table=["Residential and commercial contractors",
                          "Weekly interview, about 30 minutes",
                          "Medium: case studies, often tied to software"],
                   strengths="Each episode follows one company's fix. A "
                             + cite("December 2026 episode", TOOLBOX_LATITUDE_URL)
                             + " traces a mowing side business that grew to 53 employees, and an "
                             + cite("October episode", TOOLBOX_EXIT_URL)
                             + " explains how one contractor organized his company before a sale in 2021. At about "
                             "half an hour, it fits a lunch break.",
                   consider="ServiceTitan makes the show, and several recent episodes walk through rolling out "
                            "software, so some conversations lean toward the tools.",
                   included="It is a steady weekly show built for the owners of trades companies, one of the "
                            "biggest groups of boring businesses in the country."),
    ],
    sections_before=[
        ("Disclosure and Methodology", DISCLOSURE),
        ("What Counts as a Boring Business?",
         "<p>A boring business sells something people need again and again, in a way that does not make "
         "headlines. Think car washes, laundromats, portable restrooms, pest control, plumbing, industrial "
         "coatings, and candy distribution. The appeal is repeat demand and local competition, not a new "
         "idea.</p>\n"
         "    <p>There are a lot of them. The SBA Office of Advocacy's "
         + cite("February 2026 small business FAQ", SBA_FAQ_URL)
         + " counts more than 36 million small businesses in the U.S., and about 6.4 million of them have a "
         "payroll. Many of those employers are the kind of companies on this page.</p>\n"
         "    <p>They also change hands often. BizBuySell's "
         + cite("third-quarter 2026 report", BIZBUYSELL_Q3_URL)
         + " counted 2,132 businesses that changed hands in the quarter, at a median sale price of $350,000, up 17% from a "
         "year earlier.</p>\n"
         "    <p>The trades behind many of these companies keep growing. The Bureau of Labor Statistics projects "
         "jobs for " + cite("HVAC mechanics and installers", BLS_HVAC_URL)
         + " to grow 11% from 2025 to 2035, " + cite("electricians", BLS_ELECTRICIANS_URL)
         + " 9%, and " + cite("plumbers, pipefitters, and steamfitters", BLS_PLUMBERS_URL)
         + " 7%, with median pay of about $61,000 to $64,000 a year in May 2025. For an owner, that means steady "
         "demand and a hard fight for good technicians.</p>\n"
         "    <p>That is why we judged these shows on operator detail. The useful episode is the one where an "
         "owner says what the site earns, what broke, and what they would do differently.</p>"),
    ],
    sections_after=[
        ("Podcasts for Trades and Home Service Owners",
         "<p>If you own a plumbing, HVAC, electrical, roofing, or remodeling company, three shows on this list "
         "were made for you.</p>\n"
         "    <ul>\n"
         "      <li><strong>The Home Service Expert Podcast</strong> is the best fit for growing revenue, with long "
         "interviews about sales, marketing, and hiring.</li>\n"
         "      <li><strong>Toolbox for the Trades</strong> suits owners who want short case studies on systems "
         "and training technicians.</li>\n"
         "      <li><strong>The Making Of Hosted By Jack Pitts</strong> fits owners who want to hear how a service "
         "company grew to scale, such as <a href=\"/episodes/from-selling-ice-to-building-a-140-person-pet-care-"
         "business-scott-burnley\">Scott Burnley</a> on reaching about 140 employees across three pet care "
         "locations.</li>\n"
         "    </ul>\n"
         "    <p>Trades owners who want a weekly show about running HVAC, plumbing, and electrical companies "
         "should also see Service Business Mastery on our <a href=\"" + SMALL_BUSINESS_LIST + "\">small business "
         "podcasts list</a>.</p>"),
        ("How to Choose a Boring Business Podcast",
         "<ul>\n"
         "      <li><strong>Thinking about buying one:</strong> start with Acquiring Minds, then add the show for "
         "your target industry.</li>\n"
         "      <li><strong>Buying a car wash or laundromat:</strong> CAR WASH Podcasts or The Laundromat Resource "
         "Podcast will teach you that industry's terms.</li>\n"
         "      <li><strong>Want the numbers behind the business:</strong> Boring Money asks about revenue, "
         "margins, and cash flow every week.</li>\n"
         "      <li><strong>Already own a trades company:</strong> The Home Service Expert Podcast or Toolbox for the "
         "Trades will match your problems this week.</li>\n"
         "      <li><strong>Want the long view from an owner who built it:</strong> The Making Of Hosted By Jack "
         "Pitts follows the business from the first site to the present.</li>\n"
         "    </ul>\n"
         "    <p>Most listeners do best with two shows: one about the industry they care about, and one long-form "
         "show about an owner who is years further along.</p>"),
        ("Shows We Checked and Left Off",
         "<p>We checked Boring Businesses with Sieva Kozinsky. We could not confirm that it released an "
         "episode in 2026, so it is not on the list.</p>\n"
         "    <p>The Contractor Fight with Tom Reber is active, and its "
         + cite("podcast page", CONTRACTOR_FIGHT_URL)
         + " lists more than 1,100 free episodes for residential contractors. Its "
         + cite("feed", CONTRACTOR_FIGHT_FEED_URL)
         + " shows short, near-daily episodes, mostly coaching from the host, so in our view it gives less owner "
         "detail per episode than the trades shows above.</p>\n"
         "    <p>BigDeal with Codie Sanchez comes up in many boring business conversations, but its recent "
         + cite("episodes", BIGDEAL_FEED_URL)
         + " feature guests such as Robert Greene and Vanessa Van Edwards on power, communication, and mindset "
         "rather than running a business. Blue Collar Nation fits the topic, but its " + cite("feed", BLUE_COLLAR_NATION_FEED_URL)
         + " shows no new episode since May 21, 2026.</p>"),
    ],
    faqs=[
        ("What is a \"boring business\" and why are they so profitable?",
         "A boring business is a company that sells an ordinary, repeat service or product, such as car washes, "
         "laundromats, plumbing, or portable restrooms. They can be profitable because customers come back on a "
         "regular schedule and competition is usually local. Profit still depends on the owner: the same industry holds "
         "both great and failing businesses."),
        ("What are the best podcasts about boring businesses?",
         "As of December 2026, our picks are The Making Of Hosted By Jack Pitts (our own show, ranked first with "
         "disclosure) for owners telling how they built their companies, Boring Money for the numbers, and "
         "Acquiring Minds for buying one. The Home Service Expert Podcast, Toolbox for the Trades, The Laundromat "
         "Resource Podcast, CAR WASH Podcasts, and The Sweaty Startup round out the list."),
        ("Which podcasts are best for home service and trades owners?",
         "The Home Service Expert Podcast is best for growing a plumbing, HVAC, or remodeling company, with long "
         "interviews about sales and hiring. Toolbox for the Trades offers weekly case studies of about half an "
         "hour on systems and training technicians. Service Business Mastery, on our small business list, is "
         "another weekly option for trades owners."),
        ("What boring businesses make the most money?",
         "There is no single answer, because results depend on the site, the price paid, and the operator. The "
         "guests on these shows include a car wash platform built through more than 30 acquisitions, a toilet "
         "paper converter that ships to 15 countries, and a bottled water plant doing about $6 million a year. "
         "Listen for how each owner explains margins and repeat customers rather than for one best industry."),
        ("Is a car wash or laundromat a good business to buy?",
         "It can be, but only with the right site, price, and plan. Gary Dennis, on The Making Of Hosted By Jack "
         "Pitts, explains how memberships changed the economics of his car washes. The Laundromat Resource "
         "Podcast has whole episodes on finding a laundromat deal and whether it is too late to buy one."),
        ("Are there podcasts where boring business owners tell their own story?",
         "Yes. The Making Of Hosted By Jack Pitts interviews owners such as Gary Dennis of Mammoth Holdings, Dave "
         "Menz, who bought a rundown laundromat, and David Sauers of Royal Restrooms about how they built their "
         "companies. Boring Money and The Home Service Expert Podcast also interview owners about their own "
         "businesses."),
        ("Which boring business podcast is best for beginners?",
         "The Sweaty Startup is the easiest start, with short episodes on why service businesses can build "
         "wealth. Once you are serious about a purchase, Acquiring Minds shows how real buyers found and financed "
         "their first company."),
    ],
    sources=[
        *SHOW_SOURCES,
        ("U.S. Small Business Administration, Office of Advocacy: Frequently Asked Questions About Small "
         "Business (2026)", SBA_FAQ_URL),
        ("Finviz: BizBuySell Releases Q3 2026 Insight Report (press release, October 2026)", BIZBUYSELL_Q3_URL),
        ("U.S. Bureau of Labor Statistics: Plumbers, Pipefitters, and Steamfitters", BLS_PLUMBERS_URL),
        ("U.S. Bureau of Labor Statistics: Heating, Air Conditioning, and Refrigeration Mechanics and Installers",
         BLS_HVAC_URL),
        ("U.S. Bureau of Labor Statistics: Electricians", BLS_ELECTRICIANS_URL),
        *shows.sources_for(shows.ACQ_MINDS_URL),
        ("Transistor: Acquiring Minds (podcast feed)", AM_FEED_URL),
        ("Acquiring Minds: Official Site", AM_SITE_URL),
        ("Acquiring Minds: Precise Striping with Christopher Rosa", AM_STRIPING_URL),
        ("Acquiring Minds: Midwest Sandbags with Will Hoffman", AM_SANDBAG_URL),
        ("Acquiring Minds: 5 Cities Swim Schools with Nick Trowbridge", AM_SWIM_URL),
        ("Apple Podcasts: Boring Money", BM_APPLE_URL),
        ("Buzzsprout: Boring Money", BM_SITE_URL),
        ("Buzzsprout: Boring Money (podcast feed)", BM_FEED_URL),
        ("International Carwash Association: Official Site", CARWASH_SITE_URL),
        ("Apple Podcasts: CAR WASH Podcasts", CARWASH_APPLE_URL),
        ("Spotify for Creators: CAR WASH Podcasts (podcast feed)", CARWASH_FEED_URL),
        ("CAR WASH Podcasts: Beyond the Numbers of ICA's Car Wash PULSE", CARWASH_PULSE_URL),
        ("CAR WASH Podcasts: Benny's Car Wash Celebrates 75th Anniversary", CARWASH_BENNYS_URL),
        ("Home Service Expert: The Home Service Expert Podcast", HSE_SITE_URL),
        ("Apple Podcasts: The Home Service Expert Podcast", HSE_APPLE_URL),
        ("Libsyn: The Home Service Expert Podcast (podcast feed)", HSE_FEED_URL),
        ("Laundromat Resource: The Laundromat Resource Podcast", LR_SITE_URL),
        ("Laundromat Resource: About Us", LR_ABOUT_URL),
        ("Apple Podcasts: The Laundromat Resource Podcast", LR_APPLE_URL),
        ("Buzzsprout: The Laundromat Resource Podcast (podcast feed)", LR_FEED_URL),
        ("The Sweaty Startup: Official Site", SWEATY_URL),
        ("Apple Podcasts: The Sweaty Startup", SWEATY_APPLE_URL),
        ("Libsyn: The Sweaty Startup (podcast feed)", SWEATY_FEED_URL),
        ("The Sweaty Startup: Why Boring Businesses Make People Rich (November 2026)", SWEATY_BORING_URL),
        ("ServiceTitan: Podcasts", TOOLBOX_SITE_URL),
        ("Apple Podcasts: Toolbox for the Trades", TOOLBOX_APPLE_URL),
        ("Ausha: Toolbox for the Trades (podcast feed)", TOOLBOX_FEED_URL),
        ("Toolbox for the Trades: Growing a Side Hustle to 50-Plus Employees", TOOLBOX_LATITUDE_URL),
        ("Toolbox for the Trades: Why Operational Organization Is Your Best Exit Strategy", TOOLBOX_EXIT_URL),
        ("The Contractor Fight: Podcast", CONTRACTOR_FIGHT_URL),
        ("Captivate: The Contractor Fight (podcast feed)", CONTRACTOR_FIGHT_FEED_URL),
        ("Megaphone: BigDeal with Codie Sanchez (podcast feed)", BIGDEAL_FEED_URL),
        ("Buzzsprout: Blue Collar Nation (podcast feed)", BLUE_COLLAR_NATION_FEED_URL),
    ],
    episodes_intro="Owners of car washes, laundromats, and other boring businesses on how they built them.",
    episodes=[
        ("gary-dennis", "Gary Dennis explains how Mammoth Holdings became one of the leading car wash platforms "
                        "in the country."),
        ("dave-menz", "Dave Menz tells how he and his wife bought a rundown laundromat that was losing money."),
        ("david-sauers", "David Sauers on building Royal Restrooms into a nationwide portable restroom "
                         "franchise."),
        ("from-selling-ice-to-building-a-140-person-pet-care-business-scott-burnley",
         "Scott Burnley on growing a pet care business to three locations and about 140 employees."),
        ("davies-hood-of-induron-protective-coatings",
         "Davies Hood on leading Induron, a third-generation industrial coatings company founded in 1947."),
        ("doug-taylor", "Doug Taylor on growing Taylor's Candy into a candy distribution and manufacturing "
                        "business."),
        ("shane-crocker", "Shane Crocker on operating across healthcare, oilfield services, and franchising."),
    ],
)
