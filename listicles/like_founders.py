"""Podcasts like Founders: our disclosed pick, then six more A to Z."""

from listicles import shows
from listicles.common import DISCLOSURE, SHOW_SOURCES, other_show, our_show
from listicles.shows import cite

# Pages cited only by this list. Feeds and pages checked December 15, 2026.
FOUNDERS_APPLE_URL = "https://podcasts.apple.com/us/podcast/founders/id1141877104"
SENRA_APPLE_URL = "https://podcasts.apple.com/us/podcast/david-senra/id1836497887"
SENRA_FEED_URL = "https://feeds.megaphone.fm/david-senra"
ACQUIRED_FEED_URL = "https://feeds.transistor.fm/acquired"
BUSINESS_HISTORY_URL = "https://www.pushkin.fm/podcasts/business-history"
BUSINESS_HISTORY_APPLE_URL = "https://podcasts.apple.com/us/podcast/business-history/id1844409167"
BUSINESS_HISTORY_FEED_URL = ("https://www.omnycontent.com/d/playlist/e73c998e-6e60-432f-8610-ae210140c5b1/"
                             "7f3d9150-a284-4eb5-afdd-b36b012c131c/d0eda9ea-f1f7-4dbc-aeac-b36b012c1726/"
                             "podcast.rss")
GBB_URL = "https://www.bbc.co.uk/programmes/p0g7xj36"
GBB_APPLE_URL = "https://podcasts.apple.com/us/podcast/good-bad-billionaire/id1701585239"
GBB_FEED_URL = "https://podcasts.files.bbci.co.uk/p0g7xj36.rss"
HTTOTW_URL = "https://www.takeoverpod.com/"
HTTOTW_APPLE_URL = "https://podcasts.apple.com/us/podcast/how-to-take-over-the-world/id1333158713"
HTTOTW_FEED_URL = "https://feeds.megaphone.fm/ATHLLC5883700320"
TKP_URL = "https://fs.blog/knowledge-project-podcast/"
TKP_APPLE_URL = "https://podcasts.apple.com/us/podcast/the-knowledge-project/id990149481"
TKP_FEED_URL = "https://feeds.megaphone.fm/FSMI7575968096"
OUTLIERS_URL = "https://fs.blog/outliers/"
BUSINESS_MOVERS_FEED_URL = "https://rss.art19.com/business-movers"
CAUTIONARY_FEED_URL = ("https://www.omnycontent.com/d/playlist/e73c998e-6e60-432f-8610-ae210140c5b1/"
                       "c0ae8c6e-22f0-4e9b-ac1c-ae390037ac53/7f5a4714-6b10-4ccf-a424-ae390037ac70/podcast.rss")

ACQUIRED = dict(
    name="Acquired",
    site=shows.ACQUIRED_URL,
    apple="https://podcasts.apple.com/us/podcast/acquired/id1050462261",
    facts=[
        ("Hosts", "Ben Gilbert and David Rosenthal"),
        ("Format", "Two hosts tell one company's history, start to finish"),
        ("Length", "About four hours (2026 median)"),
        ("Latest checked", "LEGO, December 6, 2026"),
        ("Start with", "Walmart (July 18, 2022), just under three hours"),
    ],
    overview="Ben Gilbert and David Rosenthal take one company per episode and work through its whole history. "
             "The " + cite("show's feed", ACQUIRED_FEED_URL) + " promises \"the playbooks that built the world's "
             "greatest companies,\" and the notes for recent episodes often list books behind the story. LEGO, "
             "released December 6, 2026, lists The LEGO Story and Brick by Brick among them.",
    strengths="Senra stays close to one person and one book. Acquired widens the frame to the competitors, the "
              "deals, and what happened after the founder stepped back. Start with Walmart: Sam Walton has "
              "had several Founders episodes, so you may already know the background.",
    consider="You need time. The shortest of its nine new episodes in 2026, The Home Depot, runs more than three "
             "and a half hours, and a new one arrives every five or six weeks, so it cannot replace a weekly habit.",
    included="Founders often leaves you wanting to know what became of the company. This is the show that "
             "answers that question at full length.",
)

BUSINESS_HISTORY = dict(
    name="Business History",
    site=BUSINESS_HISTORY_URL,
    apple=BUSINESS_HISTORY_APPLE_URL,
    facts=[
        ("Hosts", "Jacob Goldstein and Robert Smith, both former Planet Money hosts"),
        ("Format", "Two hosts tell one story from business history, weekly on Wednesdays"),
        ("Length", "About 45 minutes (2026 median)"),
        ("Network", "Pushkin Industries"),
        ("Latest checked", "Ancient Rome's Middle Class, December 9, 2026"),
        ("Start with", "Sam the Banana Man (October 14, 2026), 56 minutes"),
    ],
    overview="Two former Planet Money hosts retell a story from the history of business each week. "
             + cite("Pushkin's show page", BUSINESS_HISTORY_URL) + " says they look at businesses big and small "
             "to \"find out what you can learn from those who founded them.\" The "
             + cite("feed", BUSINESS_HISTORY_FEED_URL) + " opened in the fall of 2025, so you can still catch up "
             "on all of it.",
    strengths="The subjects could come straight off Senra's shelf: Andrew Carnegie, Jay Gould, Henry Ford, the "
              "widow behind Veuve Clicquot, and Wayne Huizenga, who bought up trash haulers and then built "
              "Blockbuster Video. Sam the Banana Man follows Samuel Zemurray from one load of bananas to "
              "running United Fruit.",
    consider="The hosts are telling a story, not handing you a list of rules to use on Monday. A few "
             "items in the feed are reruns or previews of other shows. Some weeks "
             "the subject is an industry or an invention, with no single founder at the center.",
    included="It is the easiest swap on this page for a Founders episode: close to the same length, the same "
             "kind of subject, and a new one nearly every week.",
)

DAVID_SENRA = dict(
    name="David Senra (interview show)",
    series_name="David Senra",
    site=shows.SENRA_SITE_URL,
    apple=SENRA_APPLE_URL,
    facts=[
        ("Host", "David Senra, the same host as Founders"),
        ("Format", "Long interviews, recently on Wednesdays and Sundays"),
        ("Length", "About 78 minutes (2026 median)"),
        ("Since", "September 2025, as its own feed"),
        ("Latest checked", "DHH and Tobi L&uuml;tke, December 13, 2026"),
        ("Start with", "Kenn Ricci of Flexjet (October 28, 2026), 71 minutes"),
    ],
    overview="This is Senra's second show. In the " + cite("feed's first item", SENRA_FEED_URL)
             + ", dated September 19, 2025, he announced a new podcast under his own name and said Founders "
             "would still come out every week. " + cite("His site", shows.SENRA_SITE_URL) + " describes it as "
             "\"conversations with the greatest living founders,\" and "
             + cite("TBPN reported", shows.SENRA_TBPN_URL) + " that Daniel Ek of Spotify was the first guest.",
    strengths="The questions come from someone who has read more than 400 biographies of entrepreneurs, according "
              "to his site. The Kenn Ricci episode plays like a "
              "Founders story told by its subject: he bought a small charter company for $27,500, lost control "
              "of the business, then bought it back.",
    consider="You hear what a founder chooses to say, without a biographer checking it. Guests lean toward "
             "technology and very large companies, and not all are founders; Alex Spiro, on December 9, 2026, is "
             "a trial lawyer.",
    included="If Senra himself is why you listen, this is the natural next feed. It put out 56 episodes between "
             "January 1 and December 13, 2026, against 34 for Founders.",
)

GOOD_BAD_BILLIONAIRE = dict(
    name="Good Bad Billionaire",
    site=GBB_URL,
    apple=GBB_APPLE_URL,
    facts=[
        ("Hosts", "Simon Jack, BBC business editor, and Zing Tsjeng, journalist and author"),
        ("Format", "Two hosts tell one billionaire's life story, on Mondays, in seasons"),
        ("Length", "About 42 minutes (2026 median)"),
        ("Network", "BBC World Service"),
        ("Latest checked", "Daniela Amodei, November 16, 2026"),
        ("Start with", "Tao Huabi: Crispy chilli godmother (July 27, 2026), 35 minutes"),
    ],
    overview="Each episode follows one very rich person from the early years to the first million and then the "
             "first billion. Simon Jack and Zing Tsjeng then score the subject on wealth, controversy, power, "
             "and legacy, and ask listeners to decide: good, bad, or just another billionaire. The "
             + cite("BBC's own page", GBB_URL) + " calls the scorecard \"playful, totally unscientific.\"",
    strengths="Its subjects come from well beyond the United States. The Tao Huabi episode tells how a widow in "
              "Guizhou, China, who could not read turned a food stall recipe into Lao Gan Ma, the chilli oil "
              "brand, without borrowing or listing the company.",
    consider="Athletes, pop stars, and film directors share the list with company builders, so skim the titles. "
             "It also takes breaks between seasons: the " + cite("feed", GBB_FEED_URL) + " shows gaps from early "
             "March to June and from early August to mid-September 2026.",
    included="Founders looks for what you can copy. This show also scores its subjects on controversy and asks "
             "for a verdict, which makes it a useful second opinion on the same kind of life.",
)

HOW_TO_TAKE_OVER_THE_WORLD = dict(
    name="How to Take Over the World",
    site=HTTOTW_URL,
    apple=HTTOTW_APPLE_URL,
    facts=[
        ("Host", "Ben Wilson"),
        ("Format", "Mostly solo biography episodes, with sources listed in the show notes"),
        ("Length", "From about 40 minutes to more than two and a half hours in 2026"),
        ("Cost", "Free feed, plus a paid premium tier"),
        ("Latest checked", "The Pilgrims, November 26, 2026"),
        ("Start with", "Jon Huntsman Sr. (November 20, 2026), 76 minutes"),
    ],
    overview="Ben Wilson studies the lives of people who reached the top of history and asks how they did it. The "
             + cite("show's feed", HTTOTW_FEED_URL) + " says it looks at their \"strategies, tactics, mindset, "
             "and work habits.\" Subjects include Andrew Carnegie, Edwin Land of Polaroid, Coco Chanel, Thomas "
             "Edison, and Elon Musk, next to Napoleon, Cleopatra, and Joan of Arc.",
    strengths="It is the closest match on this page in method: one host, a life story, and lessons at the end, "
              "with the books named. Senra calls it " + cite("\"one of my favorite podcasts\"", SENRA_FEED_URL)
              + " in the notes to his October 14, 2026 interview with Wilson, though his interview show is also "
              "one of its sponsors. The Jon Huntsman Sr. episode "
              "draws on two books by the chemical company founder.",
    consider="Only some subjects are business people. In 2026 the feed spent three long episodes on Adolf "
             "Hitler, from his rise to his defeat, which is heavy listening. New episodes follow no fixed schedule.",
    included="For listeners who care about the biography lesson above all, this is the first one we would try.",
)

KNOWLEDGE_PROJECT = dict(
    name="The Knowledge Project",
    site=TKP_URL,
    apple=TKP_APPLE_URL,
    facts=[
        ("Host", "Shane Parrish of Farnam Street"),
        ("Format", "Interviews, plus Outliers episodes on one notable figure, mostly on Tuesdays"),
        ("Length", "About 69 minutes (2026 median); Outliers profiles run from about 40 minutes to nearly three hours"),
        ("Latest checked", "Ron Johnson on the Apple Store, December 8, 2026"),
        ("Start with", "K.C. Irving: Competing with Giants (November 3, 2026), about two hours"),
    ],
    overview="This is mainly Shane Parrish's interview show about how people think and decide. Founders fans "
             "should look for the Outliers episodes inside it. When he "
             + cite("introduced the series", TKP_FEED_URL) + " in February 2025, Parrish wrote that he had "
             "\"learned as much from reading biographies as from interviewing amazing people.\" "
             + cite("Farnam Street keeps a list", OUTLIERS_URL) + " of many of them on one page.",
    strengths="The 2026 Outliers include Ray Kroc, Phil Knight, J.W. Marriott, Harrison McCain, Chung Ju-yung, "
              "John D. Rockefeller, K.C. Irving, and David Ogilvy. Start with Irving, who bought a ship when a "
              "railway raised his rates and built a refinery when oil suppliers squeezed him. No Founders "
              "episode title names him.",
    consider="Outliers and interviews share one feed, and recent Outliers no longer carry the label in their "
             "episode titles, so use the Farnam Street list to find them. The interviews range into habits, "
             "health, and investing.",
    included="It is our pick for strategy, because Outliers puts the show's questions about decisions to the kind "
             "of builders Founders fans already like.",
)

LISTICLE = dict(
    slug="podcasts-like-founders-2026",
    title_tag="Podcasts Like Founders (David Senra): 7 Picks for 2026",
    meta_description="Seven podcasts like Founders with David Senra, matched to why you listen: biography "
                     "lessons, company history, living founders, or strategy. Checked Dec. 2026.",
    headline="7 Podcasts Like Founders: What to Hear After David Senra's Show in 2026",
    og_description="Seven podcasts for Founders fans, matched to why you listen: biography lessons, company "
                   "history, living founders, or strategy.",
    published="2026-12-15",
    modified="2026-12-15",
    checked="December 2026",
    tldr_close="Not sure? Play the Jon Huntsman Sr. episode of How to Take Over the World for a biography, then "
               "<a href=\"/episodes/dave-menz\">Dave Menz</a> on our show for an owner telling his own story.",
    kicker="Podcast picks",
    read_minutes=15,
    h1="7 Podcasts Like Founders:",
    h1_em="What to Hear After David Senra's Show in 2026",
    answer="<strong>If you like Founders for biography lessons, try How to Take Over the World. For company "
           "history, try Acquired or Business History. For living founders, try David Senra's own interview show. "
           "For strategy, try The Knowledge Project.</strong> Our show, The Making Of Hosted By Jack Pitts, "
           "interviews private company owners and is listed first, with disclosure. Good Bad Billionaire "
           "completes the seven. Every show here released an episode in the 60 days before December 15, 2026.",
    table_heading="Podcasts Like Founders at a Glance",
    table_intro="<p>The Making Of Hosted By Jack Pitts publishes this list and ranks itself first; see the "
                "<a href=\"#disclosure-and-methodology\">disclosure</a>. The other six appear alphabetically. "
                "For those six, lengths come from each feed's 2026 episodes. The last column shows what carries "
                "over from Founders.</p>",
    table_columns=["Best for", "Format", "Typical length", "What carries over from Founders"],
    our_show=our_show(
        badge="Best for private owners",
        pick_line="is best for hearing living owners of private companies tell their own stories. It is an "
                  "interview show, not a biography show.",
        table=["Founders fans who also want to hear from owners no one has written a book about",
               "Interview with one owner",
               "About an hour",
               "The question of how it was built, answered by the owner"],
        overview_note="A good first listen for a Founders fan is <a href=\"/episodes/dave-menz\">Dave Menz</a>, "
                      "who spent 17 years in a corporate job, then bought a rundown laundromat that was losing "
                      "money.",
        why_first="<p><strong>First, the plain reason.</strong> This is our show and our website, so treat the "
                  "top spot as a disclosed house pick. We are not claiming it beats Founders at what Founders "
                  "does. It does something else.</p>\n"
                  "      <p><strong>It starts where the books stop.</strong> Senra works mainly from biographies and "
                  "memoirs. Most people who own a laundromat, a candy company, or a coatings plant never get "
                  "one. Here the owner is the source. <a href=\"/episodes/davies-hood-of-induron-protective-"
                  "coatings\">Davies Hood</a> explains how he bought Induron, a family company founded in 1947, "
                  "from his father.</p>\n"
                  "      <p><strong>You can hear the part that went wrong.</strong> "
                  "<a href=\"/episodes/from-selling-ice-to-building-a-140-person-pet-care-business-scott-burnley\">"
                  "Scott Burnley</a> talks about a dog flu outbreak that left his pet care company struggling to "
                  "make payroll. <a href=\"/episodes/gary-dennis\">Gary Dennis</a> describes an early car wash "
                  "subscription that was priced wrong and almost flopped. For more, read our <a href=\"/articles/"
                  "lessons-from-business-owners\">lessons from business owners</a>.</p>",
        choose_another="<p><strong>Skip it if you want biographies.</strong> Jack Pitts does not read a book and "
                       "teach from it, and there are no episodes on Carnegie, Rockefeller, or Jobs. Skip it too if you "
                       "want famous guests or a deep back catalog: there are 22 episodes as of December 2026, and "
                       "a new one comes every few weeks. How to Take Over the World is the better pick for "
                       "biography lessons, and David Senra's interview show is the better pick for famous "
                       "founders. If you are curious anyway, our <a href=\"/articles/the-making-of-podcast-"
                       "episode-guide\">episode guide</a> sorts the episodes by topic.</p>",
    ),
    shows=[
        other_show(**ACQUIRED, pick_line="is best for the full history of the company a founder built.",
                   table=["Founders fans who want the whole company story, not just the person",
                          "Two hosts, one company", "About 4 hours",
                          "Deep reading, turned into a story with lessons"]),
        other_show(**BUSINESS_HISTORY, pick_line="is best for company history in under an hour, from two former "
                                                 "Planet Money hosts.",
                   table=["Listeners who want a story from business history every week",
                          "Two hosts, one story", "About 45 minutes",
                          "Many of the same people"]),
        other_show(**DAVID_SENRA, pick_line="is best for living founders, interviewed by the host of Founders.",
                   table=["Listeners who come back for David Senra himself",
                          "Long interview", "About 78 minutes",
                          "The same host, and founders as the subject"]),
        other_show(**GOOD_BAD_BILLIONAIRE, pick_line="is best for a more skeptical look at how fortunes are "
                                                     "made.",
                   table=["Listeners who want life stories with the criticism left in",
                          "Two hosts, one billionaire", "About 42 minutes",
                          "One person's rise per episode"]),
        other_show(**HOW_TO_TAKE_OVER_THE_WORLD, pick_line="is best for biography lessons, and the closest to "
                                                           "Founders in method.",
                   table=["Listeners who love the biography format and also enjoy wider history",
                          "One host, one life", "40 minutes to 2.6 hours",
                          "A solo host drawing lessons from books"]),
        other_show(**KNOWLEDGE_PROJECT, pick_line="is best for strategy and decisions, above all in its Outliers "
                                                  "episodes.",
                   table=["Listeners who take notes and want to know why a decision worked",
                          "Interviews plus founder profiles", "About 69 minutes",
                          "Outliers profiles of business figures"]),
    ],
    sections_before=[
        ("What Founders Is, and How It Differs From the David Senra Show",
         "<p>Founders is a solo podcast. David Senra reads a biography, autobiography, or memoir of an "
         "entrepreneur, then shares the ideas he thinks you can use. Its "
         + cite("Apple Podcasts page", FOUNDERS_APPLE_URL) + " puts it this way: \"Every week I read a biography "
         "of an entrepreneur and find ideas you can use in your work.\" The show began in 2016, and "
         + cite("Fortune reported", shows.FORTUNE_SENRA_URL) + " in July 2026 that Senra had read 415 biographies "
         "and was still its only employee.</p>\n"
         "    <p>The " + cite("Founders feed", shows.FOUNDERS_FEED_URL) + " shows 34 episodes from January 1 to "
         "December 10, 2026, with a middle length of about 50 minutes. Number 441, The Mind of Warren Buffett, is "
         "the newest. Not every subject ran a company. Napoleon, President James Garfield, and Bob Dylan all had "
         "episodes in 2026.</p>\n"
         "    <p>The second show is called simply " + cite("David Senra", SENRA_APPLE_URL) + ". It started in "
         "September 2025 on its own feed, and in it he interviews people, most of them living founders. So when "
         "someone recommends \"the David Senra podcast,\" ask which one. Founders is the book show. David Senra is "
         "the interview show.</p>"),
        ("Disclosure and Methodology", DISCLOSURE),
        ("How We Checked These Shows",
         "<p>For this page we set a tighter rule than usual. On December 15, 2026, we opened the public feed for "
         "every show listed and required a full episode in the previous 60 days. Trailers and ads for other "
         "podcasts did not count. Each of the six other profiles names the newest episode we found; ours was "
         "<a href=\"/episodes/jessica-freiburg\">Jessica Freiburg</a>, released December 10.</p>\n"
         "    <p>Lengths come from the same feeds. Where we give a typical length, it is the median of the "
         "episodes released in 2026, leaving out trailers, anything under 20 minutes, and two older Acquired episodes "
         "(Costco and Rolex) that its feed now dates to May 2026. Each starter episode was "
         "chosen from its title, length, and show notes to suit someone who already likes Founders.</p>"),
    ],
    sections_after=[
        ("How to Choose Your Next Show",
         "<p>Think about the last Founders episode you told a friend about. What did you repeat?</p>\n"
         "    <ul>\n"
         "      <li><strong>A rule you wanted to use at work:</strong> start with How to Take Over the World, or an "
         "Outliers episode of The Knowledge Project.</li>\n"
         "      <li><strong>A fact about how the company grew:</strong> Acquired if you have a long drive, Business "
         "History if you have a commute.</li>\n"
         "      <li><strong>Something Senra said:</strong> go to his interview show.</li>\n"
         "      <li><strong>A doubt about whether the founder was a good person:</strong> Good Bad Billionaire.</li>\n"
         "      <li><strong>A wish to hear from someone who owns a normal business:</strong> The Making Of Hosted "
         "By Jack Pitts.</li>\n"
         "    </ul>\n"
         "    <p>If the long company story is what you want, we have a separate page of "
         "<a href=\"/articles/podcasts-like-acquired-2026\">podcasts like Acquired</a>. If you would rather hear "
         "founders talk about their own brands, see <a href=\"/articles/podcasts-like-how-i-built-this-2026\">"
         "podcasts like How I Built This</a>.</p>"),
        ("Hear the Same Founder on Two Shows",
         "<p>One good way to test a new show is to play its episode on someone Founders has already taught you "
         "about. You know the story, so you can judge the telling. These six pairs are all in the shows' public "
         "feeds.</p>\n"
         "    <ul>\n"
         "      <li><strong>Chung Ju-yung of Hyundai:</strong> Founders #440 (50 minutes, November 2026), then The "
         "Knowledge Project's The Hyundai Founder Who Put a Country on His Back (2 hours 20 minutes, May "
         "2026).</li>\n"
         "      <li><strong>Sam Walton:</strong> Founders #434 (49 minutes, September 2026), then Acquired on "
         "Walmart (2 hours 53 minutes, July 2022).</li>\n"
         "      <li><strong>Andrew Carnegie:</strong> Founders #283 on his autobiography (52 minutes, December "
         "2022), then the two-part How to Take Over the World series (December 2025), which lists the same book "
         "as a source.</li>\n"
         "      <li><strong>Sam Zemurray, the banana king:</strong> Founders on The Fish That Ate the Whale (90 "
         "minutes, September 2023), then Business History's Sam the Banana Man (56 minutes, October 2026).</li>\n"
         "      <li><strong>John D. Rockefeller:</strong> Founders #405 (58 minutes, November 2025), then Good Bad "
         "Billionaire (47 minutes, July 2025), whose notes bring up his critics as well as his reach.</li>\n"
         "      <li><strong>Ari Emanuel:</strong> Founders #436 on his autobiography (70 minutes, October 2026), "
         "then Emanuel himself on David Senra two days later (84 minutes).</li>\n"
         "    </ul>\n"
         "    <p>The last pair is the clearest way to hear how Senra's two shows differ. First he reads the man's "
         "book. Then he sits down with the man.</p>"),
        ("From Famous Founders to Owners You Have Never Heard Of",
         "<p>Biographies have a blind spot. They get written about people who became famous, so the lessons come "
         "from the rare cases that went very well. That does not make them wrong. It does mean it helps to hear "
         "from owners whose companies are closer in size to yours.</p>\n"
         "    <p>The Making Of is where we try to fill that gap. Dave Menz worked 90 to 100 hour weeks "
         "while he turned broken businesses into profitable ones. Melissa Banko started her design firm in a spare "
         "bedroom in 2014 and later learned that growth does not always mean success. David Sauers built Royal "
         "Restrooms into a nationwide franchise after a frustrating visit to a local festival gave him the idea. "
         "If money is the part "
         "you are stuck on, we collected how several guests <a href=\"/articles/how-business-owners-funded-their-"
         "first-company\">funded their first company</a>.</p>"),
        ("Shows We Checked and Left Off",
         "<ul>\n"
         "      <li><strong>Business Movers</strong> would have been an easy yes, since it tells the stories of "
         "business leaders. But its " + cite("feed", BUSINESS_MOVERS_FEED_URL) + " has had no new story since August "
         "2025. A short update followed that September, and its only 2026 items are promotions for other "
         "podcasts. The old series are still there to play.</li>\n"
         "      <li><strong>Business Wars</strong> is active, with a Trader Joe's versus Aldi series "
         + cite("running in December 2026", "https://rss.art19.com/business-wars") + ". It is about rival "
         "companies more than one person's life, and we cover it on our Acquired page.</li>\n"
         "      <li><strong>How I Built This</strong> is active too. It is a founder interview show, and it has its "
         "own page here.</li>\n"
         "      <li><strong>Invest Like the Best</strong> released an episode on "
         + cite("December 15, 2026", "https://feeds.megaphone.fm/CLS2859450455") + ". Recent guests are mostly "
         "investors and technology leaders, which makes it a better fit for Acquired fans.</li>\n"
         "      <li><strong>Cautionary Tales</strong> with Tim Harford comes out "
         + cite("every Friday", CAUTIONARY_FEED_URL) + ", but its subject is human error "
         "in general, from shipwrecks to hoaxes, and founders turn up only now and then.</li>\n"
         "    </ul>"),
    ],
    faqs=[
        ("What podcasts are similar to Founders with David Senra?",
         "The closest in method is How to Take Over the World, where Ben Wilson draws lessons from the lives of "
         "historic figures. The Knowledge Project's Outliers episodes profile business builders such as Ray Kroc. "
         "Business History and Acquired tell company stories, and Good Bad Billionaire examines how the very rich "
         "made their money."),
        ("What is the Founders podcast about?",
         "Founders is a solo podcast by David Senra. He reads a biography, autobiography, or memoir of an "
         "entrepreneur and explains the ideas listeners can use in their own work. It began in 2016 and reached "
         "episode 441, on Warren Buffett, in December 2026. Most 2026 episodes run between 35 and 65 minutes."),
        ("Is the David Senra podcast the same as Founders?",
         "No. They are two separate shows with the same host. On Founders, David Senra talks alone about a book on "
         "an entrepreneur. On David Senra, which started in September 2025, he interviews guests, mostly living "
         "founders such as Tobi Lütke of Shopify and Kenn Ricci of Flexjet. Both were releasing new episodes in "
         "December 2026."),
        ("What are the best podcasts about entrepreneur biographies?",
         "Start with Founders, which covers one entrepreneur's book at a time. Three others do similar "
         "work. How to Take Over "
         "the World covers business and political figures, The Knowledge Project profiles one business builder at "
         "a time in its Outliers episodes, and the BBC's Good Bad Billionaire tells one billionaire's life story "
         "per episode."),
        ("What should I listen to after Founders?",
         "Pick a person you already know from Founders and play another show's version. After the Chung Ju-yung "
         "episode, try The Knowledge Project on Hyundai. After Sam Walton, try Acquired on Walmart. After Sam "
         "Zemurray, try Business History's Sam the Banana Man. Knowing the story makes it easier to judge the new "
         "show."),
        ("Is there a podcast like Founders with living business owners?",
         "Yes, though the format changes from book lessons to interviews. David Senra's self-titled show "
         "interviews well-known founders. The Making Of Hosted By Jack Pitts, which publishes this list, "
         "interviews mostly owners of private companies, such as a laundromat owner and a third-generation "
         "coatings manufacturer. It is not a biography podcast."),
        ("Which podcast like Founders has the shortest episodes?",
         "Of the seven shows on this list, Good Bad Billionaire and Business History are the shortest. Their "
         "typical 2026 episodes run about 42 and 45 minutes, a little under the 50 minutes of a typical Founders "
         "episode. Acquired is the longest, at about four hours, so save it for a trip or split it up."),
    ],
    sources=[
        *SHOW_SOURCES,
        ("Apple Podcasts: Founders", FOUNDERS_APPLE_URL),
        *shows.sources_for(shows.FOUNDERS_URL, shows.FOUNDERS_FEED_URL, shows.FORTUNE_SENRA_URL,
                           shows.ACQUIRED_URL),
        ("Transistor: Acquired (podcast feed)", ACQUIRED_FEED_URL),
        ("Pushkin Industries: Business History", BUSINESS_HISTORY_URL),
        ("Omny: Business History (podcast feed)", BUSINESS_HISTORY_FEED_URL),
        *shows.sources_for(shows.SENRA_SITE_URL),
        ("Apple Podcasts: David Senra", SENRA_APPLE_URL),
        ("Megaphone: David Senra (podcast feed)", SENRA_FEED_URL),
        *shows.sources_for(shows.SENRA_TBPN_URL),
        ("BBC World Service: Good Bad Billionaire", GBB_URL),
        ("BBC: Good Bad Billionaire (podcast feed)", GBB_FEED_URL),
        ("Apple Podcasts: How to Take Over the World", HTTOTW_APPLE_URL),
        ("Megaphone: How to Take Over the World (podcast feed)", HTTOTW_FEED_URL),
        ("Farnam Street: The Knowledge Project", TKP_URL),
        ("Farnam Street: Outliers Episode List", OUTLIERS_URL),
        ("Megaphone: The Knowledge Project (podcast feed)", TKP_FEED_URL),
        ("ART19: Business Movers (podcast feed)", BUSINESS_MOVERS_FEED_URL),
        ("ART19: Business Wars (podcast feed)", "https://rss.art19.com/business-wars"),
        ("Megaphone: Invest Like the Best (podcast feed)", "https://feeds.megaphone.fm/CLS2859450455"),
        ("Omny: Cautionary Tales with Tim Harford (podcast feed)", CAUTIONARY_FEED_URL),
        *shows.sources_for(shows.HIBT_FEED_URL),
    ],
    episodes_intro="Seven episodes for Founders fans, each with someone who built or bought the company "
                   "telling the story firsthand.",
    episodes=[
        ("dave-menz", "Dave Menz on leaving a 17-year corporate job to fix a laundromat that was losing money"),
        ("gary-dennis", "Gary Dennis on treating car washes like manufacturing plants at Mammoth Holdings"),
        ("davies-hood-of-induron-protective-coatings",
         "Davies Hood on going from summer jobs in the plant to owning Induron"),
        ("doug-taylor", "Doug Taylor on growing Taylor's Candy from a small family-run operation"),
        ("david-sauers", "David Sauers on the festival that sparked Royal Restrooms"),
        ("melissa-banko", "Melissa Banko on starting in a spare bedroom and learning when to scale back"),
        ("from-selling-ice-to-building-a-140-person-pet-care-business-scott-burnley",
         "Scott Burnley on going from selling ice to a pet care company with about 140 employees"),
    ],
)
