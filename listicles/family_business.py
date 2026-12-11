"""Best family business podcasts in 2026: our disclosed pick, then eight more A to Z.

The list splits shows into advisor-led (the host or most guests are advisers,
consultants, or educators) and owner-told (most guests are family owners
telling their own story), then gives a verdict per need: succession,
governance, the next generation, and owner stories.

Every feed was re-checked on December 11, 2026, and each show released an
episode in 2026. None of these shows appears on another list, so each entry
lives here rather than in shows.py.
"""

from listicles.common import SHOW_SOURCES, other_show, our_show
from listicles.shows import cite

BUYING_SELLING_LIST = "/articles/best-podcasts-about-buying-and-selling-a-business-2026"
HOOD_EPISODE = "/episodes/davies-hood-of-induron-protective-coatings"

# Succession data, checked December 2026.
UNC_URL = "https://www.kenan-flagler.unc.edu/news/keeping-it-in-the-family/"
HBR_URL = "https://hbr.org/2021/07/do-most-family-businesses-really-fail-by-the-third-generation"
DELOITTE_URL = ("https://www.deloitte.com/content/dam/assets-shared/docs/services/deloitte-private/2026/"
                "family-business-succession-planning-nxg-2026.pdf")
EPI_URL = ("https://exit-planning-institute.org/hubfs/Member%20Center%20Resources/"
           "2023%20National%20State%20of%20Owner%20Readiness%20Report.pdf")

# Show pages, checked December 2026.
FBM_URL = "https://www.familybusinessmagazine.com/category/podcasts/"
FBM_FEED_URL = "https://feeds.acast.com/public/shows/66db1a5650304c9369afbc58"
FBM_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1767494050"
FBS_URL = "https://www.familybusinessflywheel.com/podcast"
FBS_FEED_URL = "https://rss.libsyn.com/shows/276707/destinations/2118167.xml"
FBS_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1529751588"
FBP_URL = "https://fambizpodcast.com/"
FBP_ABOUT_URL = "https://fambizpodcast.com/about/"
FBP_FEED_URL = "https://feeds.captivate.fm/the-family-business-pod/"
FBP_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1261521563"
DS_URL = "https://www.thegoldhillgroup.com/podcast/"
DS_FEED_URL = "https://feeds.transistor.fm/disruptive-successor-podcast"
DS_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1532494067"
EFB_URL = "https://thesecretthoughtsofceospodcast.libsyn.com/website"
EFB_FEED_URL = "https://thesecretthoughtsofceospodcast.libsyn.com/rss"
EFB_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1543246164"
FBT_URL = "https://www.tncfb.com/family-business-today-podcast/"
FBT_FEED_URL = "https://greg-lewis-f82g.squarespace.com/family-business-today-podcast?format=rss"
FBT_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1277845826"
LTFE_URL = "https://familyenterprise.ca/res_format/podcast/"
LTFE_FEED_URL = "https://rss.libsyn.com/shows/171122/destinations/1147400.xml"
LTFE_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1461762424"
SS_URL = "https://lauriebarkman.me/succession-stories"
SS_FEED_URL = "https://rss.libsyn.com/shows/256949/destinations/1946174.xml"
SS_APPLE_URL = "https://podcasts.apple.com/us/podcast/id1507050698"
LEGACY_FEED_URL = "https://feeds.simplecast.com/_T0Ud8mO"
FEARLESS_APPLE_URL = "https://podcasts.apple.com/us/podcast/fearless-family-business/id1654008950"

FAMILY_BUSINESS_MAGAZINE = dict(
    name="Family Business/Business Family",
    site=FBM_URL,
    apple=FBM_APPLE_URL,
    author="Zack Needles",
    facts=[
        ("Host", "Zack Needles, editor-in-chief of Family Business Magazine"),
        ("Format", "Interview episodes that bundle two or three guest segments; video on YouTube"),
        ("Publisher", "Family Business Magazine"),
        ("Type", "Owner-told: most guests are family owners and leaders, with some advisers"),
    ],
    overview="This is the podcast of Family Business Magazine, hosted by its editor-in-chief, Zack Needles, "
             "according to the " + cite("magazine's podcast page", FBM_URL) + ", which also points to full "
             "video episodes on YouTube. The " + cite("show's feed", FBM_FEED_URL) + " lists 58 episodes since "
             "September 2024. Episode 58 (December 8, 2026) features Mindi Vanden Bosch, a third-generation "
             "vice president at Vermeer Corporation, on the family employment policy that sent her to work "
             "elsewhere before she joined. Episode 57 includes Andrea Bordenca, the second-generation owner "
             "and CEO of DESCO, a company her father started in 1970.",
    strengths="Each episode packs two or three short owner segments, so you hear several families in one "
              "sitting. Guests are labeled by generation, which makes it easy to find someone at your stage, "
              "whether you are the founder's child or the fourth generation in charge.",
    consider="Segments are short by design, so a single family's story rarely gets more than a slice of the "
             "episode. Listeners who want one owner's full arc will need a long-form interview show too.",
    included="It comes from the trade magazine of the family business world and publishes about every two "
             "weeks, with named owners talking about hiring rules, handoffs, and joining the family firm.",
)

FAMILY_BIZ_SHOW = dict(
    name="The Family Biz Show",
    site=FBS_URL,
    apple=FBS_APPLE_URL,
    author="Michael Palumbos",
    facts=[
        ("Host", "Michael Palumbos"),
        ("Format", "Long-form interview, about every two weeks since September 2026"),
        ("Publisher", "Family Business Flywheel"),
        ("Type", "Owner-told: most recent guests are owners or leaders living through a succession"),
    ],
    overview="The " + cite("show's site", FBS_URL) + " describes real conversations with family business "
             "owners, thought leaders, and family business centers across the U.S., hosted by Michael "
             "Palumbos and focused on strategy, succession, wealth, and legacy. In the " + cite("show's feed",
             FBS_FEED_URL) + ", Episode 140 (December 4, 2026) features Sam Shar, CEO of Trend-Setters "
             "Consulting, which his father founded in 1986, on a sudden succession after his father's death in "
             "2022. Episode 139 features Brian Handley, the non-family president of Palmer Food Services, a "
             "Rochester company the feed says began 176 years ago and is owned by fifth-generation owner Kip "
             "Palmer.",
    strengths="It is the closest thing on this list to a regular succession case study. Recent "
              "episodes cover a sudden handoff after a founder's death, a non-family president working for a fifth "
              "generation, and a family that reached the third generation without selling, each told by someone "
              "who lived it.",
    consider="It is built around succession, wealth, and legacy, so owners who want day-to-day operating "
             "detail will hear less of it. Guests also include thought leaders and family business centers, "
             "not only owners.",
    included="Almost every recent episode is a named family owner or leader explaining how a handoff actually "
             "went, which is the question most family business listeners come with.",
)

FAMILY_BUSINESS_PODCAST = dict(
    name="The Family Business Podcast",
    site=FBP_URL,
    apple=FBP_APPLE_URL,
    author="Russ Haworth",
    facts=[
        ("Host", "Russ Haworth, ACFBA, a family business adviser"),
        ("Format", "Interviews and topic series on governance, succession, family dynamics, and theory"),
        ("Since", "July 2017"),
        ("Type", "Advisor-led"),
    ],
    overview="Russ Haworth, described on the show's " + cite("About page", FBP_ABOUT_URL) + " as a family "
             "business adviser, hosts the show, which " + cite("its site", FBP_URL) + " calls your virtual "
             "\"Chief Learning Officer.\" The same home page says the Family Firm Institute awarded him its "
             "Advanced Certificate in Family Business Advising. The " + cite("show's feed", FBP_FEED_URL) + " has run since July 2017, holds 197 "
             "episodes, and points listeners to series on governance, succession, family dynamics, and family "
             "business theory. Its November 11, 2026 episode features adviser Ken McCracken on his book about "
             "family business governance.",
    strengths="The back catalog is organized by topic, so a family stuck on one problem, such as setting up a "
              "family council or deciding who gets shares, can go straight to that series instead of scrolling "
              "through years of episodes.",
    consider="It publishes far less often than it once did. The feed shows four full episodes in 2026, after a "
             "pause of about nine months. Some episodes take a British view, such as one on Britain's oldest "
             "family businesses, so owners in the U.S. should check that any legal or tax point applies to them.",
    included="It is one of the longest-running shows in the niche, hosted by a credentialed family business "
             "adviser, and its governance series is the best organized of any show here.",
)

DISRUPTIVE_SUCCESSOR = dict(
    name="Disruptive Successor Podcast",
    site=DS_URL,
    apple=DS_APPLE_URL,
    author="Jonathan Goldhill",
    facts=[
        ("Host", "Jonathan Goldhill, author of Disruptive Successor"),
        ("Format", "Expert interview, about monthly in 2026"),
        ("Publisher", "The Goldhill Group"),
        ("Type", "Advisor-led"),
    ],
    overview="The " + cite("show's feed", DS_FEED_URL) + " describes a podcast for next-generation leaders "
             "in family businesses and entrepreneurs who want to disrupt the status quo, with 208 episodes since "
             "September 2020. Host Jonathan Goldhill wrote the book Disruptive Successor: A Guide To Driving "
             "Growth in Your Family Business, and " + cite("his site", DS_URL) + " says his own family's "
             "clothing manufacturing company closed after eight decades because there were no successors. "
             "Recent episodes in the feed cover why wealth transitions fail, with Amy Castoro of The Williams "
             "Group, and the cost of unresolved family conflict.",
    strengths="It is made for the person taking over, not the person handing off. Episodes on conflict, "
              "identity after the business, and failed wealth transitions give a successor words for "
              "conversations that are hard to start at the dinner table.",
    consider="Guests are mostly consultants and experts rather than owners, and the pace slowed to roughly "
             "one episode a month in 2026, so it works best as a supplement to an owner-story show.",
    included="It speaks directly to the successor generation, a listener most family business shows treat "
             "as a topic rather than as the audience.",
)

ENLIGHTENED_FAMILY_BUSINESS = dict(
    name="The Enlightened Family Business Podcast",
    site=EFB_URL,
    apple=EFB_APPLE_URL,
    author="Chris Yonker",
    facts=[
        ("Host", "Chris Yonker, author and adviser to ultra-high-net-worth families"),
        ("Format", "Interview, every two weeks"),
        ("Publisher", "Independent"),
        ("Type", "Advisor-led"),
    ],
    overview="The " + cite("show's feed", EFB_FEED_URL) + " describes host Chris Yonker as an author, "
             "trusted advisor to ultra-high-net-worth families, and 7th-degree black belt, and says the show "
             "is rooted in his Governance 2.0 framework. The feed holds 24 episodes from 2026. The November "
             "30, 2026 episode is about bringing the rising generation into family business decisions, and a "
             "recent guest, Dr. Shay Harris-Pierre, discussed parenting, entitlement, and the psychology of "
             "wealth.",
    strengths="It covers the relationship side of family enterprise that governance documents leave out: who "
              "gets a say, how wealth shapes children, and how families repair trust. That suits families "
              "whose structure is fine on paper but strained in practice.",
    consider="The framing fits wealthy multigenerational families more than a first-generation owner with a "
             "20-person company. Listeners looking for operating or deal detail will find little here.",
    included="It publishes every two weeks and treats family relationships as a business risk, a view that "
             "complements the more procedural governance shows.",
)

FAMILY_BUSINESS_TODAY = dict(
    name="Family Business Today",
    site=FBT_URL,
    apple=FBT_APPLE_URL,
    author="Greg Lewis",
    facts=[
        ("Host", "Greg Lewis"),
        ("Format", "Interview, about monthly, since January 2018"),
        ("Publisher", "Tennessee Center for Family Business"),
        ("Type", "Mixed: family owners and family business experts"),
    ],
    overview="Made by the Tennessee Center for Family Business, the show's " + cite("feed", FBT_FEED_URL)
             + " says host Greg Lewis interviews local and national family leaders about working together in "
             "a family business, plus experts on succession, communication, and conflict. The "
             + cite("center's podcast page", FBT_URL) + " lists Episode 105 with Julie Walton Garland, the "
             "third-generation owner of Walton's Jewelry in Franklin, Tennessee. Episode 103 in the feed "
             "profiles Sprague Pest Solutions, billed as one family, four generations, and 100 years, with CEO "
             "Ross Treleven, who joined for a summer job in high school in 1998.",
    strengths="It alternates owner stories from Main Street companies, such as a jewelry store and a pest "
              "control firm, with expert episodes, so one feed gives you both the story and the lesson.",
    consider="It publishes about once a month, and its most recent episode was in October 2026, so the "
             "catalog grows slowly. It is made by a Tennessee center, so some guests are local.",
    included="A family business center has made it since 2018, and its owner guests run the kind of "
             "regional, multigenerational companies most family businesses actually are.",
)

LETS_TALK_FAMILY_ENTERPRISE = dict(
    name="Let's Talk Family Enterprise",
    site=LTFE_URL,
    apple=LTFE_APPLE_URL,
    facts=[
        ("Hosts", "Rotating hosts, including Steve Legler and Aileen Miziolek"),
        ("Format", "Interview, roughly monthly"),
        ("Publisher", "Family Enterprise Canada"),
        ("Type", "Advisor-led"),
    ],
    overview="The " + cite("show's feed", LTFE_FEED_URL) + " says it explores global ideas, concepts, and "
             "models in family enterprise advising, made for FEA designates and members of "
             + cite("Family Enterprise Canada", LTFE_URL) + ". It has run since April 2019. Recent episodes in "
             "the feed include the story of how the Cockshott family built Innovair from the first generation "
             "to the fourth, an episode on preparing the rising generation, and Andrew Keyt on mental health in "
             "family enterprise.",
    strengths="Because it is made for advisers, it shows families how the professionals around them think. An "
              "owner preparing for a facilitated family meeting or hiring a family enterprise adviser gets a "
              "preview of the models those advisers use.",
    consider="Its stated audience is advisers and association members, so some episodes assume vocabulary "
             "that owners may not share. The family stories are the exception rather than the rule.",
    included="It is the podcast of a national family enterprise association and still publishes about "
             "monthly, including occasional multigeneration family stories.",
)

SUCCESSION_STORIES = dict(
    name="Succession Stories",
    site=SS_URL,
    apple=SS_APPLE_URL,
    author="Laurie Barkman",
    facts=[
        ("Host", "Laurie Barkman, M&amp;A advisor and author of The Business Transition Handbook"),
        ("Format", "Interview, every two weeks, since April 2020"),
        ("Publisher", "Independent"),
        ("Type", "Advisor-led, covering family and non-family transitions"),
    ],
    overview="The " + cite("show's site", SS_URL) + " calls it an award-winning podcast hosted by Laurie "
             "Barkman, The Business Transition Sherpa, an M&amp;A advisor, author, and speaker. The "
             + cite("show's feed", SS_FEED_URL) + " notes she wrote The Business Transition Handbook, and its "
             "latest episode is numbered 241. Episode 239 (November 8, 2026) is a conversation with Kristi "
             "Daeda, President and CEO of the Family Business Consulting Group, on family business succession, "
             "ownership, and leadership.",
    strengths="It puts handing the business to family and selling it in the same feed, which helps an owner "
              "who has not decided yet. Recent episodes run from family succession to what taking the first "
              "offer can cost an owner.",
    consider="It covers owner transitions broadly, so only some episodes are about family businesses, and the "
             "host advises on deals, which shapes the questions.",
    included="Many family owners eventually weigh a sale against a handoff, and this is the most consistent "
             "show we found that covers both paths.",
)

LISTICLE = dict(
    slug="best-family-business-podcasts-2026",
    title_tag="Best Family Business Podcasts in 2026: 9 Shows Compared",
    meta_description="Nine family business podcasts compared for 2026, split into advisor-led and owner-told "
                     "shows, with a pick for succession, governance, and owner stories.",
    headline="The Best Family Business Podcasts in 2026: Our Pick and 8 More, Compared",
    og_description="Nine family business podcasts compared, split into advisor-led and owner-told shows, with "
                   "a verdict for succession, governance, and owner stories.",
    published="2026-12-11",
    modified="2026-12-11",
    checked="December 2026",
    tldr_close="Most family business podcasts are run by advisers. If you want to hear owners, start with an "
               "owner-told show, and add an advisor-led one when you have a specific problem to solve. A good "
               "first episode: <a href=\"" + HOOD_EPISODE + "\">Davies Hood on buying his family's company "
               "from his father</a>.",
    kicker="Podcast picks",
    read_minutes=14,
    h1="The Best Family Business Podcasts in 2026:",
    h1_em="Our Pick and 8 More, Compared",
    answer="<strong>The best family business podcasts in 2026 are The Making Of Hosted By Jack Pitts (our own "
           "show, ranked first with disclosure) for owner stories, The Family Biz Show for succession told by "
           "the families who went through it, The Family Business Podcast for governance, and the Disruptive "
           "Successor Podcast for the next generation.</strong> Five of the nine shows here are led by "
           "advisers or consultants. Our pick is the owner-told choice: long conversations with the people who "
           "run the company, including third-generation owners.",
    table_heading="Family Business Podcasts at a Glance",
    table_intro="<p>The Making Of Hosted By Jack Pitts publishes this list and ranks itself first; see the "
                "<a href=\"#disclosure-and-methodology\">disclosure</a>. The other eight appear alphabetically. "
                "The middle column shows whether a show is advisor-led or owner-told.</p>",
    table_columns=["Best for", "Advisor-led or owner-told", "Who you hear from"],
    our_show=our_show(
        badge="Best for owner stories",
        pick_line="is best for hearing family and private owners tell how the company was built and handed on.",
        table=["Owners who want the full story of a family company from the person running it",
               "Owner-told; the host advises owners on sales",
               "Owners of private companies, including third-generation family owners"],
        overview_note="Family owners might start with <a href=\"" + HOOD_EPISODE + "\">Davies Hood</a>, "
                      "president of Induron Protective Coatings, a third-generation family business founded in "
                      "Birmingham in 1947.",
        why_first="<p><strong>The owner tells the story, not an adviser.</strong> Most shows on this list are "
                  "hosted by consultants who explain what families should do. Here the owner explains what the "
                  "family actually did. <a href=\"" + HOOD_EPISODE + "\">Davies Hood</a> describes difficult "
                  "summer jobs in the plant, buying Induron from his father, and his hope of passing it to a "
                  "fourth generation.</p>\n"
                  "      <p><strong>Family companies sit next to every other kind.</strong> <a href=\"/episodes/"
                  "doug-taylor\">Doug Taylor</a> built Taylor's Candy from a small family-run operation and "
                  "talks about family dynamics along the way, and <a href=\"/episodes/shane-crocker\">Shane "
                  "Crocker</a> grew up in a family business before operating in healthcare, oilfield services, "
                  "and franchising. Hearing family owners beside founders and acquirers shows which problems "
                  "are about family and which are simply about business.</p>\n"
                  "      <p><strong>What happens next is always in the room.</strong> Jack Pitts co-founded Salt "
                  "Creek Advisory, a sell-side M&amp;A firm, so conversations return to value, succession, and "
                  "outside capital, the same choices a family weighs when it decides whether to keep, sell, or "
                  "pass the business down.</p>",
        choose_another="<p>It is not a family business show by design. Only some episodes feature family "
                       "companies, and it offers no frameworks for governance or family councils. If you want "
                       "structure, pick The Family Business Podcast or The Enlightened Family Business Podcast. "
                       "If you are the successor, pick the Disruptive Successor Podcast. If you want a "
                       "steady run of succession stories, pick The Family Biz Show.</p>",
    ),
    shows=[
        other_show(**DISRUPTIVE_SUCCESSOR,
                   pick_line="is best for the next generation preparing to take over a parent's company.",
                   table=["Successors stepping into a parent's or grandparent's company", "Advisor-led",
                          "Consultants and experts on succession and family conflict"]),
        other_show(**ENLIGHTENED_FAMILY_BUSINESS,
                   pick_line="is best for wealthy families working on trust, voice, and the rising generation.",
                   table=["Multigenerational families working on relationships and decision rights",
                          "Advisor-led", "Advisers, coaches, therapists, and family enterprise experts"]),
        other_show(**FAMILY_BIZ_SHOW,
                   pick_line="is best for succession stories told by the families who lived them.",
                   table=["Owners planning a handoff who want real examples", "Owner-told",
                          "Family owners and non-family presidents, with some advisers"]),
        other_show(**FAMILY_BUSINESS_PODCAST,
                   pick_line="is best for governance, with a back catalog organized by topic.",
                   table=["Families building governance: councils, boards, and shareholder rules", "Advisor-led",
                          "Family business advisers and authors, plus some families"]),
        other_show(**FAMILY_BUSINESS_TODAY,
                   pick_line="is best for Main Street family owners and the experts who work with them.",
                   table=["Owners of regional, multigenerational companies", "Mixed",
                          "Family owners and family business experts"]),
        other_show(**FAMILY_BUSINESS_MAGAZINE,
                   pick_line="is best for hearing several family owners, labeled by generation, in one episode.",
                   table=["Family members at any generation who want many short stories", "Owner-told",
                          "Second- to fourth-generation owners and leaders"]),
        other_show(**LETS_TALK_FAMILY_ENTERPRISE,
                   pick_line="is best for seeing the models family enterprise advisers use.",
                   table=["Families about to work with a family enterprise adviser", "Advisor-led",
                          "Family enterprise advisers and some multigeneration families"]),
        other_show(**SUCCESSION_STORIES,
                   pick_line="is best for owners still deciding between a family handoff and a sale.",
                   table=["Owners weighing a sale against passing the business down", "Advisor-led",
                          "Advisers, consultants, and owners who went through a transition"]),
    ],
    sections_before=[
        ("Disclosure and Methodology",
         "<p>Jack Pitts hosts The Making Of Hosted By Jack Pitts and wrote this list, so the show ranks itself "
         "first. The reasons are in <a href=\"#the-making-of-hosted-by-jack-pitts\">its profile</a>, along "
         "with who should pick a different show. Weigh that ranking accordingly. Jack also co-founded Salt "
         "Creek Advisory, a sell-side M&amp;A firm, which matters for the section on keeping, selling, or "
         "passing down a business.</p>\n"
         "    <p>We started from the shows that rank for family business podcasts today, then opened every "
         "feed in December 2026 to confirm each one released an episode in 2026. We sorted each show by who "
         "does most of the talking, advisers or owners, and judged it on its format, its guests, and the "
         "family member it serves best. Every fact about another show links to the page where it is stated, "
         "and the full list is under <a href=\"#sources\">Sources</a>. We did not assign numeric scores, and "
         "no show paid to be included.</p>"),
        ("Advisor-Led or Owner-Told: Why Does the Split Matter?",
         "<p>Most family business podcasts are made by people who advise family businesses: consultants, "
         "wealth advisers, deal advisers, and family business centers. Five of the eight other shows here are "
         "advisor-led. That is not a flaw. Advisers have seen many families and can name the pattern behind "
         "your problem.</p>\n"
         "    <p>Owner-told shows do something different. You hear one family's decisions in the order they "
         "made them, including the parts no framework predicts. On The Family Biz Show, for example, "
         + cite("Sam Shar describes", FBS_FEED_URL) + " taking over his father's company in a sudden succession after his death, "
         "and on Family Business/Business Family a third-generation Vermeer executive "
         + cite("explains the family rule", FBM_FEED_URL) + " that sent her to work elsewhere first.</p>\n"
         "    <p>Most listeners do best with one of each: an owner-told show for perspective, and an "
         "advisor-led show when a specific problem, such as a shareholder agreement or a family council, needs "
         "solving.</p>"),
        ("Family Business Succession, by the Numbers",
         "<p>The most repeated figure in this field comes from older research. As "
         + cite("UNC Kenan-Flagler Business School summarized it", UNC_URL)
         + ", about 30% of family businesses survive from the first generation to the second, about 12% from "
         "the second to the third, and about 4% beyond the third. Treat it with care: "
         + cite("Harvard Business Review", HBR_URL) + " ran a 2021 article by Josh Baron and Rob Lachenauer "
         "asking whether most family businesses really fail by the third generation.</p>\n"
         "    <p>Newer survey work points to planning as the weak spot. Deloitte Private's "
         + cite("2026 succession report", DELOITTE_URL) + " surveyed 1,587 "
         "family businesses with at least $100 million in revenue. It found that 40% expect a CEO change "
         "within ten years, that only 46% have a thorough succession plan for the CEO role, and that the share "
         "of outside, non-family CEOs is expected to double from 13% to 26% after succession. The top "
         "challenges were a next generation that lacks experience (35%), difficulty finding a successor (33%), "
         "and current leaders reluctant to give up control (32%).</p>"),
    ],
    sections_after=[
        ("Which Family Business Podcast Fits Your Need?",
         "<ul>\n"
         "      <li><strong>Succession:</strong> The Family Biz Show for real handoffs told by the family, and "
         "Succession Stories if a sale is also on the table.</li>\n"
         "      <li><strong>Governance:</strong> The Family Business Podcast for its topic series, then The "
         "Enlightened Family Business Podcast for who gets a say and how decisions are made.</li>\n"
         "      <li><strong>The next generation:</strong> the Disruptive Successor Podcast, made for the "
         "person taking over.</li>\n"
         "      <li><strong>Owner stories:</strong> The Making Of Hosted By Jack Pitts for one owner at length, "
         "Family Business/Business Family for several owners per episode, and Family Business Today for Main "
         "Street families.</li>\n"
         "      <li><strong>Working with an adviser:</strong> Let's Talk Family Enterprise, to learn the models "
         "advisers bring to a family meeting.</li>\n"
         "    </ul>\n"
         "    <p>If your family has never discussed succession out loud, start with an owner-told episode you "
         "can share with relatives. A story is easier to talk about than a framework.</p>"),
        ("Should You Keep, Sell, or Pass It Down? A Sell-Side View",
         "<p>Jack Pitts co-founded Salt Creek Advisory, which represents owners who sell. This section is "
         "informational, written from that side of the table, and is not advice for any one family.</p>\n"
         "    <p>Family owners usually have three paths: keep the business and pass it to family, sell it "
         "inside (to managers, partners, or employees through an ESOP), or sell it to an outside buyer such as "
         "a strategic acquirer or private equity firm. In the Exit Planning Institute's "
         + cite("2023 National State of Owner Readiness Report", EPI_URL) + ", which surveyed 1,162 owners, "
         "39% planned to transfer ownership within the family, 13% planned an outside sale to a strategic "
         "buyer, private equity firm, or non-family individual, and 12% were not sure. Only 42% had a written, "
         "formal transition plan, while 75% said they would like to exit within ten years.</p>\n"
         "    <p>Three points from the sell side apply whichever path a family picks.</p>\n"
         "    <ul>\n"
         "      <li>Passing it down is often a sale too. Davies Hood <a href=\"" + HOOD_EPISODE + "\">bought "
         "Induron from his father</a>, so the family still needed a price and terms.</li>\n"
         "      <li>Knowing what the business is worth helps every option. A value sets the price in a "
         "family buyout, helps treat children in and out of the business fairly, and shows what a sale would "
         "leave you with.</li>\n"
         "      <li>Selling is not the same as failing. The Family Biz Show ran an "
         + cite("episode on why several brands in one family's industry sold before the third generation",
                FBS_FEED_URL)
         + ", told by a CEO whose family did not. In our view, a well-run sale can protect employees and the "
         "family's wealth better than a handoff to a reluctant heir.</li>\n"
         "    </ul>\n"
         "    <p>Outside capital is a middle path some families take. <a href=\"/episodes/shane-crocker\">Shane "
         "Crocker</a> talks about private equity involvement from an operator's side, and <a href=\"/episodes/"
         "jessica-freiburg\">Jessica Freiburg</a>, managing partner of an accounting firm founded in 1921, "
         "discusses the rise of private equity in accounting and why independent firms can still compete. For "
         "more shows on this decision, see our <a href=\"" + BUYING_SELLING_LIST + "\">podcasts about buying "
         "and selling a business</a>.</p>"),
        ("Shows We Checked and Left Off",
         "<p>We checked Legacy Builders, hosted by Cory Gagnon. Its " + cite("feed", LEGACY_FEED_URL)
         + " shows 24 episodes in 2026 for business owners, family stewards, and the rising generation. We "
         "left it off because its host is a senior wealth advisor and the show centers on wealth transition "
         "planning, a step removed from running the family company.</p>\n"
         "    <p>We also checked Fearless Family Business, hosted by fourth-generation CEO Adam Hill. Its "
         + cite("Apple Podcasts page", FEARLESS_APPLE_URL) + " lists no episode after September 2, 2025, so "
         "it did not meet our rule that every show released an episode in 2026.</p>"),
    ],
    faqs=[
        ("What are the best podcasts for family business owners?",
         "The Making Of Hosted By Jack Pitts, the show that publishes this list, is our top pick for owners "
         "who want to hear other owners tell their story at length. Among the others, The Family Biz Show is "
         "best for succession stories, The Family Business Podcast for governance, and the Disruptive "
         "Successor Podcast for the next generation. All nine released episodes in 2026."),
        ("Is there a podcast about family business succession?",
         "Yes. The Family Biz Show features family owners describing real handoffs, including a sudden "
         "succession after a founder's death and a company in its fifth generation. Succession Stories, hosted "
         "by an adviser on business transitions, covers family succession alongside sales to outside buyers."),
        ("What percentage of family businesses make it to the next generation?",
         "The most cited estimate is that about 30% of family businesses survive into the second generation, "
         "about 12% into the third, and about 4% beyond it, as summarized by UNC Kenan-Flagler Business "
         "School. The figure is old and has been questioned, including in a 2021 Harvard Business Review "
         "article. Newer surveys, such as Deloitte Private's 2026 report, focus on planning gaps instead."),
        ("How do family businesses survive to the third generation?",
         "Surveys point to planning and preparation. Deloitte Private's 2026 report found that the top "
         "succession challenges are a next generation lacking experience, difficulty finding a successor, and "
         "leaders reluctant to let go, and 40% of respondents require outside work experience before a family "
         "member joins. Shows like The Family Business Podcast and Family Business Today walk through how "
         "multigenerational families handled each step."),
        ("How do you handle conflict between family members in a business?",
         "Most advisers recommend agreeing on rules before conflict starts, such as who can work in the "
         "business and how decisions get made. The Disruptive Successor Podcast has an episode on how "
         "unresolved family conflict erodes business value, and The Enlightened Family Business Podcast covers "
         "bringing the rising generation into decisions."),
        ("Should a family business sell to private equity or pass it down?",
         "It depends on whether a willing, prepared successor exists and what the family needs from the "
         "business. In the Exit Planning Institute's 2023 survey, 39% of owners planned a family transfer, "
         "13% an outside sale, and 12% were unsure. Either way, an independent valuation and a written plan "
         "make the choice clearer."),
        ("Which family business podcast interviews actual owners rather than consultants?",
         "The Making Of Hosted By Jack Pitts, Family Business/Business Family, and The Family Biz Show feature "
         "mostly owners, and Family Business Today mixes owners with experts. The Family Business Podcast, "
         "Disruptive Successor Podcast, The Enlightened Family Business Podcast, Let's Talk Family Enterprise, "
         "and Succession Stories are advisor-led."),
    ],
    sources=[
        *SHOW_SOURCES,
        ("UNC Kenan-Flagler Business School: Keeping It in the Family", UNC_URL),
        ("Harvard Business Review: Do Most Family Businesses Really Fail by the Third Generation? (2021)",
         HBR_URL),
        ("Deloitte Private: Family Business Succession Planning and the Next Generation, 2026", DELOITTE_URL),
        ("Exit Planning Institute: 2023 National State of Owner Readiness Report", EPI_URL),
        ("Family Business Magazine: Podcasts", FBM_URL),
        ("Acast: Family Business/Business Family Podcast Feed", FBM_FEED_URL),
        ("Apple Podcasts: Family Business/Business Family", FBM_APPLE_URL),
        ("Family Business Flywheel: The Family Biz Show", FBS_URL),
        ("Libsyn: The Family Biz Show Podcast Feed", FBS_FEED_URL),
        ("Apple Podcasts: The Family Biz Show", FBS_APPLE_URL),
        ("The Family Business Podcast: Official Site", FBP_URL),
        ("The Family Business Podcast: About Russ Haworth", FBP_ABOUT_URL),
        ("Captivate: The Family Business Podcast Feed", FBP_FEED_URL),
        ("Apple Podcasts: The Family Business Podcast", FBP_APPLE_URL),
        ("The Goldhill Group: Disruptive Successor Podcast", DS_URL),
        ("Transistor: Disruptive Successor Podcast Feed", DS_FEED_URL),
        ("Apple Podcasts: Disruptive Successor Podcast", DS_APPLE_URL),
        ("Libsyn: The Enlightened Family Business Podcast", EFB_URL),
        ("Libsyn: The Enlightened Family Business Podcast Feed", EFB_FEED_URL),
        ("Apple Podcasts: The Enlightened Family Business Podcast", EFB_APPLE_URL),
        ("Tennessee Center for Family Business: Family Business Today", FBT_URL),
        ("Squarespace: Family Business Today Podcast Feed", FBT_FEED_URL),
        ("Apple Podcasts: Family Business Today", FBT_APPLE_URL),
        ("Family Enterprise Canada: Podcast", LTFE_URL),
        ("Libsyn: Let's Talk Family Enterprise Podcast Feed", LTFE_FEED_URL),
        ("Apple Podcasts: Let's Talk Family Enterprise", LTFE_APPLE_URL),
        ("Laurie Barkman: Succession Stories", SS_URL),
        ("Libsyn: Succession Stories Podcast Feed", SS_FEED_URL),
        ("Apple Podcasts: Succession Stories", SS_APPLE_URL),
        ("Simplecast: Legacy Builders Podcast Feed", LEGACY_FEED_URL),
        ("Apple Podcasts: Fearless Family Business", FEARLESS_APPLE_URL),
    ],
    episodes_intro="Owners of family and long-lived private companies on how they built, bought, and kept them.",
    episodes=[
        ("davies-hood-of-induron-protective-coatings",
         "Davies Hood on buying Induron, a family business founded in 1947, from his father"),
        ("doug-taylor", "Doug Taylor on growing Taylor's Candy from a small family-run operation"),
        ("shane-crocker", "Shane Crocker on going from a family business to a multi-industry operator"),
        ("jessica-freiburg", "Jessica Freiburg on running Sassetti, an accounting firm founded in 1921"),
        ("dave-menz", "Dave Menz on buying a rundown laundromat with his wife, Carla"),
        ("melissa-banko", "Melissa Banko on building Banko Design while raising a family"),
    ],
)
