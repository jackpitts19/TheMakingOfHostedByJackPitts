"""Best Private Equity Podcasts in 2026: our disclosed pick, then eight more A to Z.

Sorted by who is listening: deal professionals, aspiring investors and
searchers, operators of PE-backed companies, and owners whose companies are
being courted by private equity. Show facts were checked against each feed in
December 2026.
"""

from listicles.common import DISCLOSURE, SHOW_SOURCES, other_show, our_show
from listicles.shows import cite

BUYING_SELLING_PAGE = "/articles/best-podcasts-about-buying-and-selling-a-business-2026"

# Feeds and listings for the shows on this list.
DRY_POWDER_SITE_URL = "https://dry-powder-72f03771.simplecast.com"
DRY_POWDER_FEED_URL = "https://feeds.simplecast.com/rh_8uLBO"
DRY_POWDER_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1478471035"
FUNCAST_SITE_URL = "https://www.parkergale.com"
FUNCAST_FEED_URL = "https://rss.libsyn.com/shows/69808/destinations/291498.xml"
FUNCAST_APPLE_URL = "https://podcasts.apple.com/us/podcast/id712327513"
RAW_SITE_URL = "https://theprivateequitypodcast.buzzsprout.com"
RAW_FEED_URL = "https://rss.buzzsprout.com/1368691.rss"
RAW_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1541134935"
KARMA_SITE_URL = "https://www.bluwave.net/podcast"
KARMA_FEED_URL = "https://feeds.libsyn.com/422576/rss"
KARMA_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1641165327"
FAST_PITCH_SITE_URL = "https://www.enorthstar.com/podcast"
FAST_PITCH_FEED_URL = "https://rss.libsyn.com/shows/112005/destinations/624275.xml"
FAST_PITCH_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1359329939"
DEAL_BY_DEAL_SITE_URL = "https://deal-by-deal.captivate.fm"
DEAL_BY_DEAL_FEED_URL = "https://feeds.captivate.fm/deal-by-deal/"
DEAL_BY_DEAL_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1534884674"
BUYERS_BUILDERS_FEED_URL = "https://rss.buzzsprout.com/2489308.rss"
BUYERS_BUILDERS_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1695713724"
PEI_SITE_URL = "https://pei.podbean.com"
PEI_FEED_URL = "https://feed.podbean.com/pei/feed.xml"
PEI_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1450286145"

# Market data and owner guidance.
PITCHBOOK_Q2_URL = ("https://pitchbook.brightspotcdn.com/40/42/bbeb88094080abaea3d7c87530b8/"
                    "q2-2026-us-pe-breakdown.pdf")
FOLEY_Q3_URL = "https://www.foley.com/insights/publications/2026/10/an-early-look-at-q3-2026-pe-activity/"
MERCER_ROLLOVER_URL = "https://mercercapital.com/insights/posts/2025/rollover-equity-in-private-equity-transactions/"
THOMPSON_COBURN_URL = "https://www.thompsoncoburn.com/insights/selling-to-private-equity-after-the-rollover/"

DRY_POWDER = dict(
    name="Dry Powder",
    series_name="Dry Powder: The Private Equity Podcast",
    site=DRY_POWDER_SITE_URL,
    apple=DRY_POWDER_APPLE_URL,
    author="Hugh MacArthur",
    facts=[
        ("Host", "Hugh MacArthur, chairman of Bain &amp; Company's Global Private Equity practice"),
        ("Format", "Interview, recent episodes mostly about 20 minutes"),
        ("Publisher", "Bain &amp; Company"),
        ("Focus", "Where large buyout firms and their investors think the industry is heading"),
    ],
    overview="Hugh MacArthur, who chairs Bain &amp; Company's Global Private Equity practice, interviews the "
             "people running large PE firms and the investors behind them. The " + cite("show's feed", DRY_POWDER_FEED_URL)
             + " lists 174 episodes. November 2026 brought a two-part conversation with HarbourVest CEO John "
             "Toomey and an episode with Inflexion's head of buyout, Flor Kassai. In October, Brookfield's Anuj "
             "Ranjan explained why some of the most exciting AI opportunities may be hiding in industrial "
             "businesses that still barely use Excel.",
    strengths="It is the most efficient way on this list to hear what the heads of large firms are worried "
              "about. Most recent episodes run about 20 minutes, so a deal professional can keep up with one "
              "a week without falling behind.",
    consider="The guests run billion-dollar platforms and limited partner programs. An owner of a $10 million "
             "company will hear how the big money thinks, but very little about how a small sale actually works.",
    included="It puts the chairman of a major consulting firm's PE practice across from the industry's senior "
             "leaders on a regular schedule, which no other show here does.",
)

FUNCAST = dict(
    name="Private Equity FunCast",
    site=FUNCAST_SITE_URL,
    apple=FUNCAST_APPLE_URL,
    author="ParkerGale Capital",
    facts=[
        ("Hosts", "The ParkerGale Capital team"),
        ("Format", "Conversations, guest interviews, and hands-on PE Toolkit episodes, about 50 minutes"),
        ("Publisher", "ParkerGale Capital"),
        ("Focus", "What happens inside a PE-backed company after the deal closes"),
    ],
    overview="The team at ParkerGale Capital, a private equity firm, records this show. Its "
             + cite("feed", FUNCAST_FEED_URL) + " promises deep dives into how private equity works, what "
             "happens after the deal closes, how money gets raised, and how companies get bought and sold. The "
             "feed lists 360 episodes. On December 9, 2026, a PE Toolkit episode had ParkerGale's Paul Stansik "
             "and Niko Ivanisevic build a customer cube in Excel live, the analysis PE investors trust when they "
             "look at buying a software company. A December 2 episode covered how CFOs of PE-backed companies "
             "can use AI to spend less time closing the books.",
    strengths="It is the show here most interested in the years after closing. If you are about to run, or "
              "already run, a company owned by a PE firm, the toolkit episodes show you the analysis your new "
              "board will ask for.",
    consider="The humor and pop culture asides are part of the format, which some listeners love and others "
             "skip through. Several recent episodes center on software companies, so service and industrial "
             "operators will need to translate some lessons.",
    included="It comes from a working PE firm and spends its time on portfolio companies, not on fund "
             "marketing, which makes it useful to the managers who will report to that firm.",
)

RAW_SELECTION = dict(
    name="The Private Equity Podcast, by Raw Selection",
    site=RAW_SITE_URL,
    apple=RAW_APPLE_URL,
    author="Alex Rawlings",
    facts=[
        ("Host", "Alex Rawlings, managing partner of the executive search firm Raw Selection"),
        ("Format", "Weekly interview, usually 15 to 50 minutes"),
        ("Publisher", "Raw Selection"),
        ("Focus", "How PE firms and operating partners create value in portfolio companies"),
    ],
    overview="Alex Rawlings runs Raw Selection, an executive search firm that the "
             + cite("show's feed", RAW_FEED_URL) + " says works with PE firms and their portfolio companies "
             "across Europe and North America. The feed lists 241 episodes. Recent guests include Joe Zuk, an "
             "operating partner at Altamont Capital Partners, on how operating partners drive value, and Zach "
             "Schneider of Twin Bridge on what separates the best-performing firms from the rest.",
    strengths="Because the host recruits executives for PE-backed companies, the questions keep landing on "
              "people: who gets hired after a deal, what an operating partner actually does, and what the "
              "firm expects from management.",
    consider="Most guests sit at the PE firm rather than in the portfolio company, so you hear the owner's "
             "view of management more often than management's view of the owner.",
    included="It is a weekly show built around value creation and the operating partner role, the two topics "
             "a newly PE-backed management team runs into first.",
)

KARMA_SCHOOL = dict(
    name="Karma School of Business",
    series_name="Private Equity Podcast: Karma School of Business",
    site=KARMA_SITE_URL,
    apple=KARMA_APPLE_URL,
    author="Sean Mooney",
    facts=[
        ("Host", "Sean Mooney, founder and CEO of BluWave"),
        ("Format", "Interview, about 35 to 55 minutes, every two weeks"),
        ("Publisher", "BluWave"),
        ("Focus", "Behind the scenes of PE with investors, operators, and executives"),
    ],
    overview="Sean Mooney is the founder and CEO of BluWave, which the " + cite("show's feed", KARMA_FEED_URL)
             + " describes as a network for PE-grade due diligence and value creation needs. The feed lists 159 "
             "episodes and says the show is for people at a PE firm, a portfolio company, or a private or public "
             "company. Recent guests include MiddleGround Capital's John Stewart on private equity's industrial "
             "rebound and Grant Avenue Capital on building healthcare services companies. An October 2026 "
             "episode walked through BluWave's own third-quarter report on a market where hold periods "
             "stretched.",
    strengths="It is one of the friendlier entry points for someone new to the industry. Guests explain their "
              "path into PE and their firm's playbook in plain terms, and the quarterly market episodes give "
              "context for free.",
    consider="The host's company sells services to PE firms, which is worth keeping in mind as you "
             "listen. Episodes are celebratory more often than critical.",
    included="It speaks to investors and portfolio company executives in the same feed, which suits listeners "
             "who are still deciding which side of a deal they want to work on.",
)

FAST_PITCH = dict(
    name="Private Equity Fast Pitch",
    site=FAST_PITCH_SITE_URL,
    apple=FAST_PITCH_APPLE_URL,
    author="Jeff Henningsen",
    facts=[
        ("Host", "Jeff Henningsen of Lockton"),
        ("Format", "Short interview built like an introductory meeting, about 30 to 45 minutes"),
        ("Publisher", "Northstar"),
        ("Focus", "What specific PE firms and bankers want to buy and sell"),
    ],
    overview="Each episode works like an introductory meeting. According to the "
             + cite("show's feed", FAST_PITCH_FEED_URL) + ", PE and investment banking guests describe their "
             "firm, recent activity, target industries, the acquisition profile they want or the companies they "
             "are preparing to sell, and then give a closing pitch. The feed holds about 200 episodes. Recent "
             "guests include Scott Wolff of American Securities, Alan Goldfarb of Orangewood Partners, and "
             "Jonathan Lewis of Sheridan Capital Partners.",
    strengths="For an owner, it is the closest thing to sitting in on a buyer's first call. You hear how named "
              "firms describe the companies they want, in their own words, before any of them call you.",
    consider="The format is a pitch, so guests present their firm at its best. Treat it as a buyer's own "
             "description, and check references before you trust it.",
    included="No other show on this list lets owners hear, firm by firm, what private equity buyers say "
             "they are looking for.",
)

DEAL_BY_DEAL = dict(
    name="Deal by Deal",
    series_name="Deal by Deal: A Private Equity Podcast",
    site=DEAL_BY_DEAL_SITE_URL,
    apple=DEAL_BY_DEAL_APPLE_URL,
    author="Greg Hawver and Jeff Brooker",
    facts=[
        ("Hosts", "Greg Hawver and Jeff Brooker, partners at McGuireWoods"),
        ("Format", "Interview, usually 10 to 35 minutes, six episodes so far in 2026"),
        ("Publisher", "McGuireWoods"),
        ("Focus", "Middle market PE deals, independent sponsors, and deal structure"),
    ],
    overview="McGuireWoods partners Greg Hawver and Jeff Brooker talk with independent sponsors and other "
             "private equity professionals about middle market deals. The " + cite("show's feed", DEAL_BY_DEAL_FEED_URL)
             + " lists 44 episodes. A November 2026 episode explained qualified small business stock (QSBS), "
             "which can exempt qualifying gains from federal tax at exit. Another weighed whether deals in the "
             "$10 to $20 million enterprise value range really need rep and warranty insurance.",
    strengths="The lawyers explain the terms that decide how much a seller keeps: tax structure, insurance, "
              "and how independent sponsors put deals together. Episodes are short and specific.",
    consider="The feed has six episodes from 2026 and 44 in all, so the catalog is small. A few episodes assume you "
             "already know the basic vocabulary of a purchase agreement.",
    included="It covers the deal mechanics that land on a seller's desk once a PE buyer sends a letter of intent "
             "(the nonbinding offer that sets price and key terms).",
)

BUYERS_AND_BUILDERS = dict(
    name="Buyers and Builders",
    site=BUYERS_BUILDERS_APPLE_URL,
    author="Mikk Markus",
    facts=[
        ("Host", "Mikk Markus, who posts as PrivatEquityGuy"),
        ("Format", "Interview, often about an hour, plus solo recaps"),
        ("Publisher", "The host, as PrivateEquityGuy"),
        ("Focus", "Holding companies, independent sponsors, and roll-ups"),
    ],
    overview="The " + cite("show's feed", BUYERS_BUILDERS_FEED_URL) + " describes conversations about holding "
             "companies, buying and building businesses, entrepreneurship, and investing, hosted by Mikk Markus, "
             "who posts as PrivatEquityGuy. In December 2026, Tim Ringel explained how he built Meet The People, "
             "an advertising and marketing group, through ten acquisitions. Other November episodes covered red "
             "flags when backing independent sponsors, with Justin Kaplan of White Wolf Hybrid Capital, and "
             "lessons from the Independent Sponsors Summit.",
    strengths="It is the best fit here for someone who wants to do deals without joining a big fund. Guests "
              "explain how they raised money one deal at a time and how they kept founders motivated after "
              "buying them.",
    consider="It is a one-host show, so the guest list follows the host's network. Episode quality "
             "and length vary more than on the firm-produced shows.",
    included="Independent sponsors and holding companies often bid for owner-founded companies, and this is the "
             "one show on the list built around how they work.",
)

PEI_SPOTLIGHT = dict(
    name="PEI Private Equity Spotlight",
    site=PEI_SITE_URL,
    apple=PEI_APPLE_URL,
    author="PEI Group",
    facts=[
        ("Hosts", "Journalists from PEI Group publications"),
        ("Format", "Journalist-led interviews and analysis, about 25 minutes"),
        ("Publisher", "PEI Group"),
        ("Focus", "Fundraising, portfolio management, deals, and regulation"),
    ],
    overview="Journalists from Private Equity International, Private Funds CFO, Buyouts, and PE Hub host this "
             "show, according to its " + cite("feed", PEI_FEED_URL) + ", which lists 284 episodes. On October "
             "22, 2026, Hamilton Lane's Erik Hirsch argued that the private markets industry has too many "
             "managers. A fall 2026 sponsored miniseries, The Exit Playbook, asked experts how firms can sell "
             "companies when exits stall.",
    strengths="It plays like the trade press read aloud. Fund professionals get fundraising, secondaries, and "
              "regulation stories reported by people who cover them full time.",
    consider="Several episodes are sponsored by service providers, which the feed discloses. Little of it "
             "concerns the companies being bought, so owners will find few direct lessons.",
    included="For deal professionals who need to track fundraising and exit conditions, it adds a reporter's "
             "view to the interview shows on this list.",
)

LISTICLE = dict(
    slug="best-private-equity-podcasts-2026",
    title_tag="Best Private Equity Podcasts in 2026 for Owners and Pros",
    meta_description="The best private equity podcasts of 2026, sorted by who you are: deal pro, searcher, or "
                     "owner whose company is being courted by PE. What each show does best.",
    headline="The Best Private Equity Podcasts in 2026: Picks for Owners, Operators, and Deal Pros",
    og_description="Nine private equity podcasts compared for deal professionals, searchers, PE-backed "
                   "operators, and owners weighing an offer.",
    published="2026-12-11",
    modified="2026-12-11",
    checked="December 2026",
    tldr_close="Deal professionals who want fund-level detail should start with Dry Powder or PEI Private Equity "
               "Spotlight. Owners who want to hear from a CEO who led private equity-backed companies can "
               "<a href=\"/episodes/58-acquisitions-2-5-billion-in-exits\">start with Adam Coffey's episode</a>.",
    kicker="Podcast picks",
    read_minutes=17,
    h1="The Best Private Equity Podcasts in 2026:",
    h1_em="Picks for Owners, Operators, and Deal Pros",
    answer="<strong>The best private equity podcasts in 2026 depend on which side of the table you sit. The "
           "Making Of Hosted By Jack Pitts (our own show, ranked first with disclosure) is best for owners and "
           "PE-backed operators, Dry Powder and PEI Private Equity Spotlight are best for deal professionals, "
           "Karma School of Business and Buyers and Builders suit aspiring investors and searchers, and Private "
           "Equity Fast Pitch lets owners hear what named firms want to buy.</strong> Most lists of PE podcasts "
           "are written for investors. This one also covers the owner being courted.",
    table_heading="Private Equity Podcasts at a Glance",
    table_intro="<p>The Making Of Hosted By Jack Pitts publishes this list and ranks itself first; see the "
                "<a href=\"#disclosure-and-methodology\">disclosure</a>. The other eight appear alphabetically.</p>",
    table_columns=["Best for", "Listener", "Format"],
    our_show=our_show(
        badge="Best for owners",
        pick_line="is best for hearing owners and PE-backed CEOs describe a private equity deal from the inside.",
        table=["Owners weighing private equity and operators running PE-backed companies",
               "Owner courted by PE, PE-backed operator",
               "Long-form interview, about an hour"],
        overview_note="Owners weighing an offer might start with <a href=\"/episodes/dave-moorman\">Dave "
                      "Moorman</a>, who sold DynaSis to Novatech, became President and CISO, and helped complete "
                      "more than 10 acquisitions before a second exit.",
        why_first="<p><strong>People who have run PE-backed companies, in their own words.</strong> <a "
                  "href=\"/episodes/58-acquisitions-2-5-billion-in-exits\">Adam Coffey</a> spent more than 25 "
                  "years as a CEO, led some of the country's largest private equity-backed businesses, and "
                  "completed 58 acquisitions. <a href=\"/episodes/gary-dennis\">Gary Dennis</a> built Mammoth "
                  "Holdings into a multi-state car wash platform through more than 30 acquisitions and partnered "
                  "with institutional capital, including the Pritzker Organization.</p>\n"
                  "      <p><strong>The seller's side, not just the buyer's.</strong> <a "
                  "href=\"/episodes/dave-moorman\">Dave Moorman</a> sold the company he built over 26 years and "
                  "then helped buy more than 10 others. <a href=\"/episodes/gary-dennis\">Gary Dennis</a> "
                  "explains how Mammoth structured deals so owner-operators could roll equity and stay involved. "
                  "<a href=\"/episodes/shane-crocker\">Shane Crocker</a> talks about private equity involvement "
                  "from an operator's perspective.</p>\n"
                  "      <p><strong>A host who sits across from buyers for a living.</strong> Jack Pitts "
                  "co-founded Salt Creek Advisory, a sell-side M&amp;A firm for lower middle market owners, so "
                  "the conversations keep coming back to buying, building, and selling companies.</p>",
        choose_another="<p>It is not a show about running a fund. It is young, launched in November 2025, and "
                       "only some episodes focus on private equity. Deal professionals who want fund-level detail "
                       "on fundraising, limited partners, and large buyouts should pick Dry Powder or PEI Private "
                       "Equity Spotlight. Anyone learning to work inside a portfolio company should add Private "
                       "Equity FunCast or The Private Equity Podcast, by Raw Selection. Owners who want to hear "
                       "what specific firms want to buy should add Private Equity Fast Pitch.</p>",
    ),
    shows=[
        other_show(**BUYERS_AND_BUILDERS,
                   pick_line="is best for searchers and independent sponsors who want to buy without a big fund.",
                   table=["Searchers, independent sponsors, and holding company builders",
                          "Aspiring PE or searcher", "Interview, often about an hour"]),
        other_show(**DEAL_BY_DEAL,
                   pick_line="is best for short, lawyer-led episodes on middle market deal terms.",
                   table=["Anyone who wants to understand PE deal terms and tax structure",
                          "Deal professional, owner courted by PE", "Interview, usually under 35 minutes"]),
        other_show(**DRY_POWDER,
                   pick_line="is best for hearing how the leaders of large PE firms read the market.",
                   table=["Deal professionals tracking where large firms are heading",
                          "Deal professional", "Interview, about 20 minutes"]),
        other_show(**KARMA_SCHOOL,
                   pick_line="is best for newcomers who want a plain-spoken tour of how PE firms work.",
                   table=["People new to private equity and portfolio company executives",
                          "Aspiring PE, PE-backed operator", "Interview, about 45 minutes"]),
        other_show(**PEI_SPOTLIGHT,
                   pick_line="is best for trade-press coverage of fundraising, exits, and regulation.",
                   table=["Fund professionals who follow fundraising and regulation",
                          "Deal professional", "Journalist-led interview, about 25 minutes"]),
        other_show(**FAST_PITCH,
                   pick_line="is best for owners who want to hear named firms describe what they buy.",
                   table=["Owners and bankers who want to know what specific firms buy",
                          "Owner courted by PE, deal professional", "Introductory pitch, about 35 minutes"]),
        other_show(**FUNCAST,
                   pick_line="is best for what happens inside a PE-backed company after closing.",
                   table=["Operators and CFOs inside PE-backed companies",
                          "PE-backed operator", "Conversation and toolkit, about 50 minutes"]),
        other_show(**RAW_SELECTION,
                   pick_line="is best for the people side of value creation and the operating partner role.",
                   table=["Executives hired into PE-backed companies",
                          "PE-backed operator", "Weekly interview, about 25 minutes"]),
    ],
    sections_before=[
        ("Disclosure and Methodology", DISCLOSURE),
        ("Private Equity in 2026, by the Numbers",
         "<p>Private equity is buying smaller companies and bolting them together. PitchBook's "
         + cite("Q2 2026 US PE Breakdown", PITCHBOOK_Q2_URL)
         + " estimates that 885 add-ons (companies bought to bolt onto a business a PE firm already owns) made "
         "up roughly three-quarters of all US buyouts in the second quarter, while new platform buyouts fell "
         "34% to 289.</p>\n"
         "    <p>Activity picked up after that. Foley &amp; Lardner's "
         + cite("early look at third-quarter PitchBook data", FOLEY_Q3_URL)
         + " reported 2,466 US PE deals worth $230.4 billion in Q3 2026, with deal value up 20% from the prior "
         "quarter, and 405 US exits worth $165.1 billion.</p>\n"
         "    <p>Prices are high and financed with more equity. The same "
         + cite("PitchBook report", PITCHBOOK_Q2_URL)
         + " puts the median US buyout entry multiple at 12.5 times EBITDA in 2025, with deals under $1 billion "
         "at a median 10.8 times, and says debt has fallen from roughly half of the purchase price to about "
         "one-third over the past decade. It also cites KKR's roughly $3 billion buyout of Crowe, a top-10 US "
         "accounting and consulting firm, as part of the push into professional services.</p>\n"
         "    <p>For listeners, that means much of the PE story of 2026 happens below the headline deals. The "
         "shows below differ in how close they get to it.</p>"),
    ],
    sections_after=[
        ("How to Choose a Private Equity Podcast by Who You Are",
         "<ul>\n"
         "      <li><strong>You work at a PE firm or a bank:</strong> Dry Powder for senior leaders' views, PEI "
         "Private Equity Spotlight for fundraising and regulation news, and Deal by Deal for deal terms.</li>\n"
         "      <li><strong>You want to break into PE or buy a company yourself:</strong> Karma School of Business "
         "for how firms work, then Buyers and Builders for independent sponsors and holding companies.</li>\n"
         "      <li><strong>You run, or are about to run, a PE-backed company:</strong> Private Equity FunCast for "
         "life after closing, The Private Equity Podcast, by Raw Selection for the operating partner's view, and "
         "The Making Of Hosted By Jack Pitts for CEOs who have done it.</li>\n"
         "      <li><strong>You own a company and a PE firm has called:</strong> The Making Of Hosted By Jack Pitts "
         "for owners who sold or partnered, Private Equity Fast Pitch to hear what buyers say they want, and Deal "
         "by Deal for the terms that follow.</li>\n"
         "    </ul>\n"
         "    <p>Most listeners need two: one show from their own side of the table, and one from the other "
         "side.</p>"),
        ("What Owners Should Know Before Selling to Private Equity",
         "<p>This section is general information, not advice on any one sale. For shows about selling to any "
         "kind of buyer, see our <a href=\"" + BUYING_SELLING_PAGE + "\">podcasts about buying and selling a "
         "business</a>.</p>\n"
         "    <ul>\n"
         "      <li><strong>You may be the add-on, not the platform.</strong> With add-ons making up roughly "
         "three-quarters of US buyouts in "
         + cite("PitchBook's second-quarter data", PITCHBOOK_Q2_URL)
         + ", many owners will sell into a company a PE firm already owns. Ask who the platform is and who will "
         "run your business after closing.</li>\n"
         "      <li><strong>Expect to be asked to roll equity.</strong> Mercer Capital, citing Goodwin's deal "
         "database, "
         + cite("reports", MERCER_ROLLOVER_URL)
         + " that the share of PE deals between $25 million and $500 million with rollover equity (part of the "
         "price reinvested in the buyer's company) rose from 46% in 2020 to 57% in 2023.</li>\n"
         "      <li><strong>Read the terms on the rolled stake.</strong> Thompson Coburn "
         + cite("notes", THOMPSON_COBURN_URL)
         + " that some buyers, though not most, tie repurchase rights on rollover equity to your continued "
         "employment, and that "
         "acquisition debt puts pressure on the company to hit cash flow targets.</li>\n"
         "      <li><strong>Tax structure can matter as much as price.</strong> A November 2026 Deal by Deal "
         + cite("episode", DEAL_BY_DEAL_FEED_URL)
         + " explained how qualified small business stock can exempt qualifying gains from federal tax at exit, "
         "while most so-called tax-free structures only defer the bill.</li>\n"
         "      <li><strong>Hear from someone who has been on the other side.</strong> <a "
         "href=\"/episodes/gary-dennis\">Gary Dennis</a> describes letting owner-operators roll equity into "
         "Mammoth, and <a href=\"/episodes/david-sauers\">David Sauers</a> talks about private equity interest "
         "in Royal Restrooms.</li>\n"
         "    </ul>\n"
         "    <p>Before you take a first call, have your own advisor, lawyer, and accountant ready, and listen to "
         "a few Private Equity Fast Pitch episodes to hear how buyers present themselves.</p>"),
    ],
    faqs=[
        ("What is the best private equity podcast?",
         "It depends on your seat. The Making Of Hosted By Jack Pitts, which publishes this list, is our pick for "
         "owners and PE-backed operators. For deal professionals, Dry Powder from Bain & Company and PEI Private "
         "Equity Spotlight cover the large firms and fundraising in the most depth."),
        ("What PE podcast is best for beginners?",
         "Karma School of Business is a good first show, because guests explain how their firms work in plain "
         "terms and the feed says it is meant for people at PE firms, portfolio companies, and private companies "
         "alike. Private Equity FunCast is a good second, since it explains what happens after a deal closes."),
        ("Is there a private equity podcast for business owners, not investors?",
         "Yes. The Making Of Hosted By Jack Pitts interviews owners and CEOs who have sold to, partnered with, or "
         "run companies for private equity, including Adam Coffey and Gary Dennis. Private Equity Fast Pitch is "
         "also useful for owners, because PE guests describe the exact companies they want to buy."),
        ("What should an owner know before selling to private equity?",
         "Know whether you are selling into a platform as an add-on, how much equity you will be asked to roll, "
         "and what rights come with that rolled stake. PitchBook data shows add-ons made up roughly three-quarters "
         "of US buyouts in Q2 2026, and Mercer Capital, citing Goodwin, reports that 57% of PE deals between "
         "$25 million and $500 million included rollover equity in 2023. Bring your own advisor, lawyer, and accountant before the first meeting."),
        ("What is it like to run a PE-backed company?",
         "Expect pressure to hit cash flow targets, growth through acquisitions, and a planned exit. On The "
         "Making Of Hosted By Jack Pitts, Adam Coffey, who led some of the country's largest private "
         "equity-backed businesses and completed 58 acquisitions, talks about buying and building companies. "
         "Private Equity FunCast covers the analysis PE owners expect from management."),
        ("Are there short private equity podcasts?",
         "Yes. Recent Dry Powder episodes mostly run about 20 minutes, PEI Private Equity Spotlight episodes "
         "about 25, and Deal by Deal episodes often run under half an hour. The Making Of Hosted By Jack Pitts "
         "and Buyers and Builders are longer, usually about an hour."),
        ("Which private equity podcasts are still publishing in 2026?",
         "All nine shows on this list are. Each released new episodes in November or December 2026 when we "
         "checked their feeds. We left off PE shows whose most recent episode came out before 2026."),
    ],
    sources=[*SHOW_SOURCES,
             ("Bain & Company: Dry Powder Podcast Feed", DRY_POWDER_FEED_URL),
             ("Apple Podcasts: Dry Powder", DRY_POWDER_APPLE_URL),
             ("ParkerGale Capital: Private Equity FunCast Feed", FUNCAST_FEED_URL),
             ("Raw Selection: The Private Equity Podcast Feed", RAW_FEED_URL),
             ("BluWave: Karma School of Business Podcast Feed", KARMA_FEED_URL),
             ("BluWave: Podcast Page", KARMA_SITE_URL),
             ("Northstar: Private Equity Fast Pitch Feed", FAST_PITCH_FEED_URL),
             ("Northstar: Podcast Page", FAST_PITCH_SITE_URL),
             ("McGuireWoods: Deal by Deal Podcast Feed", DEAL_BY_DEAL_FEED_URL),
             ("Buyers and Builders: Podcast Feed", BUYERS_BUILDERS_FEED_URL),
             ("Apple Podcasts: Buyers and Builders", BUYERS_BUILDERS_APPLE_URL),
             ("PEI Group: PEI Private Equity Spotlight Feed", PEI_FEED_URL),
             ("PitchBook: Q2 2026 US PE Breakdown", PITCHBOOK_Q2_URL),
             ("Foley & Lardner: An Early Look at Q3 2026 PE Activity", FOLEY_Q3_URL),
             ("Mercer Capital: Rollover Equity in Private Equity Transactions", MERCER_ROLLOVER_URL),
             ("Thompson Coburn: Selling to Private Equity, After the Rollover", THOMPSON_COBURN_URL)],
    episodes_intro="Hear owners and operators who have sat across from private equity, then compare them with "
                   "any show above.",
    episodes=[
        ("58-acquisitions-2-5-billion-in-exits",
         "Adam Coffey on 58 acquisitions and leading private equity-backed companies"),
        ("gary-dennis", "Gary Dennis on building Mammoth Holdings through more than 30 acquisitions"),
        ("dave-moorman", "Dave Moorman on selling DynaSis to Novatech and exiting twice"),
        ("shane-crocker", "Shane Crocker on private equity involvement from an operator's perspective"),
        ("alex-dixon", "Alex Dixon, former CEO of Resorts World Las Vegas, on navigating private equity"),
        ("jessica-freiburg", "Jessica Freiburg on the rise of private equity in accounting"),
        ("niilo-pirttij-rvi", "Niilo Pirttijärvi on how AI is changing private equity deal sourcing"),
        ("david-sauers", "David Sauers on private equity interest in Royal Restrooms"),
    ],
)
