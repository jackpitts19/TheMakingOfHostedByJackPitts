"""Podcasts like Acquired: our disclosed pick, then seven more A to Z."""

from listicles import shows
from listicles.common import DISCLOSURE, SHOW_SOURCES, other_show, our_show
from listicles.shows import cite

# Pages cited only by this list. Feeds and pages checked December 11, 2026.
ACQUIRED_FEED_URL = "https://feeds.transistor.fm/acquired"
ACQ2_FEED_URL = "https://feeds.transistor.fm/acq2"
BUSINESS_WARS_FEED_URL = "https://rss.art19.com/business-wars"
BREAKDOWNS_SITE_URL = "https://colossus.com/series/business-breakdowns/"
BREAKDOWNS_FEED_URL = "https://feeds.megaphone.fm/breakdowns"
ILTB_SITE_URL = "https://colossus.com/series/invest-like-the-best/"
ILTB_FEED_URL = "https://feeds.megaphone.fm/CLS2859450455"
SHARP_TECH_APPLE_URL = "https://podcasts.apple.com/us/podcast/sharp-tech-with-ben-thompson/id1646152812"
SHARP_TECH_FEED_URL = "https://sharptech.fm/feed/podcast"
BIG_TECH_APPLE_URL = "https://podcasts.apple.com/us/podcast/big-technology-podcast/id1522960417"
BIG_TECH_FEED_URL = "https://feeds.megaphone.fm/LI3617121267"
WORLD_BANK_LISTED_URL = "https://data.worldbank.org/indicator/CM.MKT.LDOM.NO?locations=US"
SBA_FAQ_URL = ("https://advocacy.sba.gov/wp-content/uploads/2026/02/"
               "FINAL_FAQsAboutSmallBusiness_2026_012826.pdf")

BUSINESS_BREAKDOWNS = dict(
    name="Business Breakdowns",
    site=BREAKDOWNS_SITE_URL,
    apple="https://podcasts.apple.com/us/podcast/business-breakdowns/id1559120677",
    facts=[
        ("Hosts", "Matt Reustle and Zack Fuss, per the show's feed, with guest hosts on some episodes"),
        ("Format", "One company per episode, explained by an investor or operator, about 50 minutes"),
        ("Network", "Colossus"),
        ("Focus", "How a single business makes money and defends it"),
    ],
    overview="Each episode picks one company and walks through it with a guest who has studied it closely. "
             "The " + cite("show's feed", BREAKDOWNS_FEED_URL)
             + " says every episode \"dissects a single business,\" from its origins to its financials. It "
             "released 12 new episodes in 2026, plus three replays, on companies such as PriceSmart, Givaudan, "
             "and Toast, and the most recent, EP.249 on Affirm, came out on October 22, 2026.",
    strengths="This is the closest thing to the analysis half of an Acquired episode, without the four hours of "
              "history first. PriceSmart, which the episode title calls Central America's Costco, is a good "
              "test: if you enjoyed Acquired's Costco episode, you will see in about 56 minutes whether this "
              "format works for you.",
    consider="The company's founding gets a few minutes, then the conversation turns to unit economics, "
             "margins, and competition. New episodes slowed in the second half of 2026, with none in the feed "
             "between October 22 and December 11.",
    included="It answers the question Acquired fans ask at the end of every episode, why this business keeps "
             "winning, for companies Acquired has not covered and may never cover.",
)

INVEST_LIKE_THE_BEST = dict(
    name="Invest Like the Best with Patrick O'Shaughnessy",
    site=ILTB_SITE_URL,
    apple="https://podcasts.apple.com/us/podcast/invest-like-the-best-with-patrick-oshaughnessy/id1154105909",
    facts=[
        ("Host", "Patrick O'Shaughnessy"),
        ("Format", "Long-form interview, about one a week, often more than an hour"),
        ("Network", "Colossus"),
        ("Focus", "Investors, founders, and CEOs on how businesses and markets work"),
    ],
    overview="Patrick O'Shaughnessy interviews investors and business leaders. The "
             + cite("show's feed", ILTB_FEED_URL) + " says it is meant for professional investors, CEOs, "
             "entrepreneurs, and business strategists. It released 52 episodes in 2026, and EP.503, on December "
             "3, 2026, was a conversation with Michael Dell about reinventing Dell through each technology cycle.",
    strengths="It covers the investor side of Acquired: why someone backed a company and what they think it is "
              "worth. When the guest is a founder, such as Michael Dell in December 2026, you hear the company's "
              "history from the person who made the decisions.",
    consider="The typical 2026 episode ran about 71 minutes, and many weeks focus on venture rounds, AI labs, "
             "or public market portfolios rather than one company's story, so pick episodes by guest.",
    included="Acquired listeners who like the valuation and capital questions as much as the story will find "
             "this the most direct match on the investing side.",
)

SHARP_TECH = dict(
    name="Sharp Tech with Ben Thompson",
    site=SHARP_TECH_APPLE_URL,
    facts=[
        ("Hosts", "Andrew Sharp with Ben Thompson"),
        ("Format", "Weekly two-host conversation plus listener questions; full episodes run about 90 to 110 minutes"),
        ("Publisher", "Tied to Stratechery, per the show notes"),
        ("Focus", "Strategy at Apple, Nvidia, Amazon, and other technology companies"),
    ],
    overview="Andrew Sharp and Ben Thompson talk through the week's technology business news and answer "
             "listener questions. The " + cite("show's feed", SHARP_TECH_FEED_URL)
             + " describes it as being about \"understanding how tech works and the way it is changing the "
             "world,\" and its show notes link to related Stratechery Update articles and promote Stratechery "
             "Plus. The latest episode, on December 11, 2026, covered Apple's iOS strategy and U.S. chip "
             "controls.",
    strengths="It is strategy analysis in conversation form. If the part of Acquired you replay is the closing "
              "playbook section, where the hosts argue about why a company won, Sharp Tech does that every week "
              "for the companies in the news.",
    consider="It is about current events, not company histories, and it stays inside technology. In the public "
             "feed, 34 of the 41 items released in 2026 are labeled previews, which run shorter than the full "
             "episodes.",
    included="It is the best fit here for listeners who come to Acquired for business analysis more than for "
             "narrative.",
)

BIG_TECHNOLOGY = dict(
    name="Big Technology Podcast",
    site=BIG_TECH_APPLE_URL,
    facts=[
        ("Host", "Alex Kantrowitz"),
        ("Format", "CEO and insider interviews plus a weekly news roundup, about an hour"),
        ("Feed author", "Alex Kantrowitz"),
        ("Focus", "How the largest technology companies operate and compete"),
    ],
    overview="Alex Kantrowitz interviews technology executives and analysts. The "
             + cite("show's feed", BIG_TECH_FEED_URL) + " describes him as a Silicon Valley journalist who has "
             "interviewed tech CEOs from Mark Zuckerberg to Larry Ellison. It released more than 110 episodes "
             "in 2026, including a December 9 interview with AWS CEO Matt Garman and weekly news episodes with "
             "Ranjan Roy of Margins.",
    strengths="It puts the executives running Acquired-sized companies on the microphone while the story is "
              "still unfolding. The Matt Garman interview is a useful sequel to Acquired's long episodes on "
              "Amazon.",
    consider="It is a news and interview show, so episodes date quickly, and there is no long historical "
             "research. With roughly two episodes a week, you will want to pick by guest.",
    included="It fills the gap between Acquired episodes for listeners whose favorite subjects are the big "
             "technology companies.",
)

FOUNDERS_OVERVIEW = (
    "David Senra reads a biography, autobiography, or memoir of an entrepreneur and explains what he took "
    "from it. The " + cite("show's feed", shows.FOUNDERS_FEED_URL)
    + " reached episode #441, on Warren Buffett, on December 10, 2026, and " + cite("Fortune", shows.FORTUNE_SENRA_URL)
    + " reports that Senra runs it independently, without investors or a corporate parent."
)

LISTICLE = dict(
    slug="podcasts-like-acquired-2026",
    title_tag="Podcasts Like Acquired: 8 Shows to Try Next in 2026",
    meta_description="Love Acquired? These 8 podcasts go deep on how companies were built, from Founders and "
                     "Business Wars to private owners telling their stories firsthand.",
    headline="8 Podcasts Like Acquired: What to Play Between Episodes in 2026",
    og_description="Eight podcasts for Acquired fans, matched to why you like it: history, analysis, investing, "
                   "or firsthand owner stories.",
    published="2026-12-11",
    modified="2026-12-11",
    checked="December 2026",
    tldr_close="Choose by the part of Acquired you replay most: the story, the analysis, or the money. To hear "
               "an owner tell the build himself, <a href=\"/episodes/gary-dennis\">start with Gary Dennis of "
               "Mammoth Holdings</a>.",
    kicker="Podcast picks",
    read_minutes=13,
    h1="8 Podcasts Like Acquired:",
    h1_em="What to Play Between Episodes in 2026",
    answer="<strong>As of December 2026, the best podcasts like Acquired are The Making Of Hosted By Jack "
           "Pitts (our own show, ranked first with disclosure) for the same how-was-it-built question asked of "
           "private company owners, Founders for entrepreneur biographies, Business Wars for narrated company "
           "rivalries, and Business Breakdowns for one company's economics per episode.</strong> For analysis "
           "try Sharp Tech with Ben Thompson, for investors Invest Like the Best, for big tech insiders Big "
           "Technology Podcast, and for a 20-minute corporate story The Journal. ACQ2, Acquired's companion "
           "feed, has not released an episode since December 2025.",
    table_heading="Podcasts Like Acquired at a Glance",
    table_intro="<p>The Making Of Hosted By Jack Pitts publishes this list and ranks itself first; see the "
                "<a href=\"#disclosure-and-methodology\">disclosure</a>. The other seven appear alphabetically. "
                "The last column names the part of Acquired each show gives you more of.</p>",
    table_columns=["Best for", "Format", "What it shares with Acquired"],
    our_show=our_show(
        badge="Best for private companies",
        pick_line="is best for hearing how private companies were built, told by the owners who built them.",
        table=["Acquired fans curious about companies that never went public",
               "Long-form interview with the owner, about an hour",
               "The same how-was-it-built question, answered firsthand"],
        overview_note="Acquired listeners might start with <a href=\"/episodes/gary-dennis\">Gary Dennis</a>, "
                      "who explains why he treats car washes as manufacturing plants and how Mammoth Holdings "
                      "grew through more than 30 acquisitions.",
        why_first="<p><strong>The companies Acquired cannot cover.</strong> Acquired covers famous "
                  "companies, which leave a long public trail. Most companies leave no such trail "
                  "because they are privately held. Here the owner supplies the record, such as "
                  "<a href=\"/episodes/davies-hood-of-induron-protective-coatings\">Davies Hood</a> on buying "
                  "Induron, a coatings maker founded in 1947, from his father.</p>\n"
                  "      <p><strong>The decisions, explained by the person who made them.</strong> Acquired's "
                  "hosts often reconstruct a founder's calls from the record. On this show you hear it directly: "
                  "<a href=\"/episodes/gary-dennis\">Gary Dennis</a> describes how a mispriced early car wash "
                  "subscription almost flopped, and the data that fixed it.</p>\n"
                  "      <p><strong>The deal side, from a sell-side banker.</strong> Jack Pitts co-founded "
                  "Salt Creek Advisory, which advises owners of lower-middle-market companies when they sell. "
                  "So the questions keep returning to the topics Acquired fans like: acquisitions, private "
                  "equity, and what a company is worth. <a href=\"/episodes/58-acquisitions-2-5-billion-in-"
                  "exits\">Adam Coffey</a>, for example, has completed 58 acquisitions as a CEO.</p>",
        choose_another="<p>There is no historical research, no famous brands, and no four-hour episodes. The "
                       "show has 22 episodes as of December 2026, so the <a href=\"/episodes\">full archive</a> "
                       "is a few weeks of listening. If you want the narrative of a household name, pick "
                       "Business Wars or Founders. If you want public company analysis, pick Business "
                       "Breakdowns or Sharp Tech with Ben Thompson.</p>",
    ),
    shows=[
        other_show(**BIG_TECHNOLOGY, pick_line="is best for hearing from big tech executives between Acquired's "
                                               "tech episodes.",
                   table=["Listeners who like Acquired's big tech episodes", "Interview and weekly news, about an hour",
                          "The same giant companies, covered as news"]),
        other_show(**BUSINESS_BREAKDOWNS, pick_line="is best for one company's business model, explained in "
                                                    "under an hour.",
                   table=["Listeners who want the analysis without the long history",
                          "One company per episode, about 50 minutes",
                          "The economics and competitive edge"]),
        other_show(**shows.BUSINESS_WARS, pick_line="is best for company histories told as scripted drama.",
                   table=["Listeners who come to Acquired for the story", "Narrated series in parts, about 43 minutes",
                          "Researched corporate history, told as a narrative"],
                   strengths="Its season format suits Acquired fans who like one company at a time. The "
                             + cite("show's feed", BUSINESS_WARS_FEED_URL) + " opened a Trader Joe's versus Aldi "
                             "series on December 8, 2026, after a two-part Sonos story and a four-part series on "
                             "the beef industry in November.",
                   consider="It is dramatized, with scripted scenes, and it spends less time on numbers than "
                            "Acquired does. Some 2026 releases in the feed are encores of older series or "
                            "a trailer for another show.",
                   included="Of the narrative shows we checked, it releases most often: the feed carries more "
                            "than 60 items dated 2026, most of them new episodes of about 35 to 50 minutes."),
        other_show(**{**shows.FOUNDERS, "overview": FOUNDERS_OVERVIEW},
                   pick_line="is best for the founders behind the companies Acquired profiles.",
                   table=["Listeners who want the person behind the company", "Solo episodes on one book, about 50 minutes",
                          "Founder history from books and memoirs"],
                   strengths="It often covers the same people Acquired covers, from a different angle. The "
                             + cite("feed", shows.FOUNDERS_FEED_URL) + " shows 2026 episodes on Sam Walton, Phil "
                             "Knight, Soichiro Honda, and Henry Singleton, and one titled How Raymond Plank Built "
                             "a $50 Billion Oil Company.",
                   consider="Senra reads you the book and his notes on it. There is no co-host to argue with, "
                            "and little attention to the company's financials after the founder leaves.",
                   included="It released 34 episodes in 2026, close to one a week, so it is the easiest show "
                            "here to keep in rotation while you wait for the next Acquired episode."),
        other_show(**INVEST_LIKE_THE_BEST, pick_line="is best for the investor's view of how businesses are "
                                                     "built and valued.",
                   table=["Listeners who like Acquired's valuation talk", "Long-form interview, weekly",
                          "Capital, valuation, and founder interviews"]),
        other_show(**shows.THE_JOURNAL, pick_line=", from The Wall Street Journal, is best for a reported "
                                                  "corporate story in about 20 minutes.",
                   table=["Listeners who want something shorter", "Reported news, about 20 minutes, weekdays",
                          "Reporting on a company at a turning point"],
                   strengths="When the day's story is a company fight, it is a short Acquired. The "
                             + cite("December 8, 2026 episode", shows.JOURNAL_FEED_URL) + " followed Nelson "
                             "Peltz's effort to buy Wendy's and take it private, with the reporter who covered it, "
                             "in under 22 minutes.",
                   consider="Many days the story is politics, health, or crime, not a company, and there is no "
                            "history beyond what the news requires.",
                   included="Its 2026 episodes had a median length of about 21 minutes in its feed, less than a "
                            "tenth of a typical Acquired episode, which makes it the answer for weekday commutes."),
        other_show(**SHARP_TECH, pick_line="is best for weekly strategy analysis of technology companies.",
                   table=["Listeners who come for the analysis", "Weekly two-host conversation",
                          "Arguments about why companies win"]),
    ],
    sections_before=[
        ("Disclosure and Methodology", DISCLOSURE),
        ("What Acquired Released in 2026",
         "<p>Acquired is two hosts, Ben Gilbert and David Rosenthal, telling the full story of one company per "
         "episode. Its " + cite("feed", ACQUIRED_FEED_URL) + " shows nine new episodes in 2026: the NFL, "
         "Formula 1, Ferrari, Vanguard, two parts on Disney, The Home Depot, Seinfeld, and LEGO on December 6. "
         "It also reposted two older ones, Costco and Rolex, in May. The median new episode runs about four "
         "hours, and the longest, the second Disney part, runs about four and a half.</p>\n"
         "    <p>That pace is the reason this list exists. Nine new episodes a year leaves most weeks without one. "
         "The companion show " + cite("ACQ2", ACQ2_FEED_URL) + ", which its feed describes as conversations "
         "with experts on topics related to Acquired, last released an episode on December 7, 2025, with "
         "Andrew Ross Sorkin. So we left it off the ranking, since every show here had to publish in 2026.</p>\n"
         "    <p>People like Acquired for different reasons. Some want the story. Some want the strategy "
         "argument at the end. Some want the deal and valuation talk. A few want to hear the people who built "
         "the company. Each show below gives you more of one of those, which the last column of the table "
         "names.</p>"),
        ("Most Companies Are Private, and Rarely Get an Acquired Episode",
         "<p>Acquired covers companies that left a public record. Few companies do. The "
         + cite("World Bank", WORLD_BANK_LISTED_URL) + " counts 3,908 listed domestic companies in the United "
         "States in 2025. The SBA Office of Advocacy's " + cite("2026 small business FAQ", SBA_FAQ_URL)
         + " counts 6,395,635 small businesses with paid employees, plus 21,041 large businesses. The two "
         "counts use different years and definitions, but the gap is still large.</p>\n"
         "    <p>The companies in that gap are built the same way the famous ones were: an owner takes a risk, "
         "buys or builds a competitor, survives a bad year, and decides whether to sell. Their stories go "
         "untold because there is no S-1 or biography to research. The only way to hear them is from the "
         "owners, which is the format our own show uses.</p>"),
    ],
    sections_after=[
        ("Match the Show to Why You Like Acquired",
         "<ul>\n"
         "      <li><strong>You want to know how a company that never went public was built:</strong> The Making "
         "Of Hosted By Jack Pitts.</li>\n"
         "      <li><strong>You like the story most:</strong> Business Wars for rivalries, Founders for the "
         "founders' lives.</li>\n"
         "      <li><strong>You like the analysis most:</strong> Business Breakdowns for one company's "
         "economics, Sharp Tech with Ben Thompson for weekly strategy talk.</li>\n"
         "      <li><strong>You like the money and valuation talk:</strong> Invest Like the Best with Patrick "
         "O'Shaughnessy.</li>\n"
         "      <li><strong>You like the big technology episodes:</strong> Big Technology Podcast.</li>\n"
         "      <li><strong>You only have 20 minutes:</strong> The Journal.</li>\n"
         "    </ul>\n"
         "    <p>Most Acquired fans will want two shows: one for the story and one for the analysis. That "
         "pairing gets closest to what a single Acquired episode delivers.</p>"),
        ("Shows We Checked and Left Off",
         "<p>ACQ2 is the obvious first stop, but its " + cite("feed", ACQ2_FEED_URL) + " shows no episode "
         "since December 7, 2025, so it did not meet our rule that every show published in 2026. How I Built "
         "This and David Senra's interview show are both active, but they are founder interview shows rather "
         "than company histories, and we compare them on our page of How I Built This alternatives. Decoder "
         "with Nilay Patel is active too, but in our view its focus on technology policy and AI makes it a "
         "weaker match for Acquired fans than Sharp Tech with Ben Thompson.</p>"),
    ],
    faqs=[
        ("What podcasts are similar to Acquired?",
         "The Making Of Hosted By Jack Pitts, the show that publishes this list, is our top pick for the same "
         "how-was-it-built question asked of private company owners. As of December 2026, the other close "
         "matches are Founders, Business Wars, Business Breakdowns, Sharp Tech with Ben Thompson, Invest Like "
         "the Best, Big Technology Podcast, and The Journal."),
        ("Is there an Acquired-style podcast about private companies?",
         "Yes. The Making Of Hosted By Jack Pitts asks owners of privately held companies, such as a car wash "
         "platform, a coatings manufacturer, and a bourbon brand, how they built them. The owners tell the "
         "story themselves, since private companies rarely leave the public record Acquired relies on."),
        ("What is ACQ2 and how is it different from Acquired?",
         "ACQ2 is Acquired's companion feed, where Ben Gilbert and David Rosenthal interview experts on topics "
         "related to the main show instead of telling a full company history. Its feed shows the most recent "
         "episode on December 7, 2025, with Andrew Ross Sorkin, and nothing released in 2026."),
        ("What are the best business history podcasts?",
         "Acquired, Founders, and Business Wars are the strongest active business history podcasts in 2026. "
         "Acquired tells one company's full story, Founders retells an entrepreneur's biography, and Business "
         "Wars dramatizes rivalries such as Trader Joe's versus Aldi."),
        ("Are there shorter podcasts like Acquired?",
         "Yes. The Journal tells one business or money story in about 20 minutes every weekday, and Business "
         "Wars episodes run about 35 to 50 minutes. Business Breakdowns covers a single company in about 50 "
         "minutes."),
        ("What podcast tells the story of how a company was built from the founder's side?",
         "The Making Of Hosted By Jack Pitts has the owner tell the build firsthand, mostly at privately held "
         "companies. Invest Like the Best also hosts founders at times, such as Michael Dell in December 2026, "
         "and Founders tells founder stories from their biographies."),
        ("How long are Acquired episodes?",
         "Acquired's new 2026 episodes ran about three and a half to four and a half hours, with a median of "
         "about four. The Home Depot was the shortest, and the second part on Disney was the longest, "
         "according to the show's feed."),
        ("How did you choose these podcasts like Acquired?",
         "We listed the reasons people like Acquired, the story, the analysis, the investing view, and the "
         "people who built the company, and picked shows that deliver at least one. Every show released "
         "episodes in 2026, and our own show ranks first with disclosure."),
    ],
    sources=[
        *SHOW_SOURCES,
        *shows.sources_for(shows.ACQUIRED_URL),
        ("Transistor: Acquired (podcast feed)", ACQUIRED_FEED_URL),
        ("Transistor: ACQ2 by Acquired (podcast feed)", ACQ2_FEED_URL),
        ("World Bank: Listed Domestic Companies, Total, United States", WORLD_BANK_LISTED_URL),
        ("SBA Office of Advocacy: Frequently Asked Questions About Small Business (2026)", SBA_FAQ_URL),
        ("Apple Podcasts: Big Technology Podcast", BIG_TECH_APPLE_URL),
        ("Megaphone: Big Technology Podcast (podcast feed)", BIG_TECH_FEED_URL),
        ("Colossus: Business Breakdowns Series Page", BREAKDOWNS_SITE_URL),
        ("Megaphone: Business Breakdowns (podcast feed)", BREAKDOWNS_FEED_URL),
        *shows.sources_for(shows.BUSINESS_WARS_URL),
        ("Art19: Business Wars (podcast feed)", BUSINESS_WARS_FEED_URL),
        *shows.sources_for(shows.FOUNDERS_URL, shows.FOUNDERS_FEED_URL, shows.FORTUNE_SENRA_URL),
        ("Colossus: Invest Like the Best Series Page", ILTB_SITE_URL),
        ("Megaphone: Invest Like the Best (podcast feed)", ILTB_FEED_URL),
        *shows.sources_for(shows.JOURNAL_FEED_URL, shows.JOURNAL_2019_URL, shows.JOURNAL_LINEBAUGH_URL),
        ("Apple Podcasts: Sharp Tech with Ben Thompson", SHARP_TECH_APPLE_URL),
        ("Sharp Tech: Sharp Tech with Ben Thompson (podcast feed)", SHARP_TECH_FEED_URL),
    ],
    episodes_intro="Six episodes where an owner explains, firsthand, how the company was actually built.",
    episodes=[
        ("gary-dennis", "Gary Dennis on building Mammoth Holdings into a multi-state car wash platform"),
        ("davies-hood-of-induron-protective-coatings",
         "Davies Hood on buying Induron Protective Coatings, founded in 1947, from his father"),
        ("58-acquisitions-2-5-billion-in-exits",
         "Adam Coffey on 58 acquisitions and roughly $2.5 billion in exits as a CEO"),
        ("alex-dixon", "Alex Dixon on building and running casino resorts, from Horseshoe Baltimore to Resorts "
                       "World Las Vegas"),
        ("how-four-veterans-built-four-branches-bourbon-rick-franco-mike-trott",
         "Rick Franco and Mike Trott on turning a veterans' honor barrel into Four Branches Bourbon"),
        ("dave-moorman", "Dave Moorman on 26 years building DynaSis, selling it, and exiting a second time"),
    ],
)
