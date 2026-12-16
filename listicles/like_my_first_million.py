"""Podcasts like My First Million: our disclosed pick, then seven more A to Z (eight in all)."""

from listicles import shows
from listicles.common import DISCLOSURE, SHOW_SOURCES, other_show, our_show
from listicles.shows import cite

# Pages cited only by this list. Feeds and pages checked December 15, 2026.
MFM_APPLE_URL = "https://podcasts.apple.com/us/podcast/my-first-million/id1469759170"
MFM_FEED_URL = "https://feeds.megaphone.fm/HS2300184645"
AA_SITE_URL = "https://www.acquanon.com/"
AA_APPLE_URL = ("https://podcasts.apple.com/us/podcast/"
                "acquisitions-anonymous-1-for-business-buying-selling/id1533153678")
AA_FEED_URL = "https://rss.buzzsprout.com/1964407.rss"
KOERNER_APPLE_URL = ("https://podcasts.apple.com/us/podcast/"
                     "the-koerner-office-business-ideas-and-deep-dives/id1705154662")
KOERNER_FEED_URL = "https://anchor.fm/s/10796c924/podcast/rss"
MONEYWISE_URL = "https://joinhampton.com/moneywise-podcast"
MONEYWISE_APPLE_URL = "https://podcasts.apple.com/us/podcast/moneywise/id1725976637"
MONEYWISE_FEED_URL = "https://feeds.transistor.fm/moneywise-27589e38-d6d0-4020-8132-692ba0cc9f06"
OPERATORS_URL = "https://www.9operators.com/"
OPERATORS_APPLE_URL = "https://podcasts.apple.com/us/podcast/operators/id1684446059"
OPERATORS_FEED_URL = "https://anchor.fm/s/d8c3d8e4/podcast/rss/"
SIDE_HUSTLE_FEED_URL = "https://feeds.megaphone.fm/YAP9195874886"
STARTER_STORY_URL = "https://www.starterstory.com/"
STARTER_STORY_APPLE_URL = "https://podcasts.apple.com/us/podcast/starter-story/id1856101070"
STARTER_STORY_FEED_URL = "https://rss2.flightcast.com/lxa7w57rz7gkz3huwi6pr6et.xml"
HUBSPOT_STARTER_STORY_URL = "https://blog.hubspot.com/marketing/hubspot-starter-story-acquisition"
STARTUP_IDEAS_APPLE_URL = "https://podcasts.apple.com/us/podcast/the-startup-ideas-podcast/id1593424985"
STARTUP_IDEAS_FEED_URL = "https://rss2.flightcast.com/ordbkg8yojpehffas7vr7qpc.xml"
# Shows checked and left off.
GAME_FEED_URL = "https://rss2.flightcast.com/zz5nwp81tktx53wb8fw6qq7j.xml"
DOAC_FEED_URL = "https://rss2.flightcast.com/xmsftuzjjykcmqwolaqn6mdn"
FERRISS_FEED_URL = "https://rss.art19.com/tim-ferriss-show"
PROF_G_FEED_URL = "https://feeds.megaphone.fm/WWO6655869236"
SIDE_HUSTLE_PRO_FEED_URL = "https://feeds.acast.com/public/shows/659c22ccb31581001651ebcd"
UPFLIP_FEED_URL = "https://rss.pdrl.fm/0612f9/feeds.buzzsprout.com/1812063.rss"

ACQUISITIONS_ANONYMOUS = dict(
    name="Acquisitions Anonymous",
    site=AA_SITE_URL,
    apple=AA_APPLE_URL,
    facts=[
        ("Hosts", "Michael Girdley, Bill D'Alessandro, Mills Snell, and Heather Endresen"),
        ("Format", "The hosts review one business for sale, on Tuesdays and Fridays"),
        ("Length", "About 34 minutes (2026 median)"),
        ("Latest episode checked", "December 15, 2026"),
        ("Start with", "This Rubber Duck Business Makes $321K... But Wants $2.7 MILLION (November 24, 2026), "
                       "41 minutes"),
    ],
    overview="Each episode takes a real listing and asks whether anyone should buy it. Its "
             + cite("feed", AA_FEED_URL) + " has lately covered a horse bedding company and a recording studio.",
    strengths="The numbers are on the table from the start. The show's notes put the rubber duck maker at "
              "$775,000 in yearly revenue, with an asking price of about 8.4 times its earnings. The hosts work through old inventory, licensing "
              "rights, and how a deal could be paid for.",
    consider="The hosts judge from a listing, so you do not hear from the owner. Terms such as EBITDA and SBA loan "
             "come up often.",
    included="It turns picking apart an odd company into a twice-weekly habit, with a price tag attached.",
)

KOERNER_OFFICE = dict(
    name="The Koerner Office",
    series_name="The Koerner Office - Business Ideas and Deep Dives with Chris Koerner",
    site=KOERNER_APPLE_URL,
    facts=[
        ("Host", "Chris Koerner"),
        ("Format", "Solo idea episodes and interviews, on Tuesdays and Fridays"),
        ("Length", "About 42 minutes (2026 median)"),
        ("Latest episode checked", "December 15, 2026"),
        ("Start with", "10 Simple Businesses From the Book Behind Buffett's Billions (December 4, 2026), "
                       "29 minutes"),
    ],
    overview="Koerner looks for small businesses an ordinary person could start, then explains how. His "
             + cite("feed", KOERNER_FEED_URL) + " describes him as a serial entrepreneur who has started 75 "
             "businesses. Recent guests check fuel bills for companies and manage Google reviews for local shops.",
    strengths="The starter episode pulls 10 ideas from a 1936 book that, Koerner says, Warren Buffett read as a "
              "boy, and gives a modern version of each. Interviews get down to what to charge and whom to call first.",
    consider="Many titles lead with a big income figure, which is one person's report, not a forecast. The notes "
             "also promote his newsletter, paid community, and software.",
    included="It is the closest match here for the brainstorm episodes. Koerner has been a My First Million guest at "
             "least three times since June 2025.",
)

MONEYWISE = dict(
    name="Moneywise",
    site=MONEYWISE_URL,
    apple=MONEYWISE_APPLE_URL,
    author="Hampton",
    facts=[
        ("Host", "Daniel Berk"),
        ("Format", "Interviews about personal money, plus short solo episodes, on Tuesdays"),
        ("Length", "About 46 minutes (2026 median); solo episodes can run under 20"),
        ("Publisher", "Hampton, a membership community for founders"),
        ("Latest episode checked", "December 15, 2026"),
        ("Start with", "He Sold For Over $40M. Here's His Exact Cut. (July 21, 2026), 40 minutes"),
    ],
    overview="Wealthy guests, many of them founders, say what they are worth, what they spend, and what they would do "
             "differently. " + cite("Hampton's show page", MONEYWISE_URL) + " lists Berk as host. Sam Parr hosted "
             "earlier episodes, " + cite("older notes in the feed", MONEYWISE_FEED_URL) + " show.",
    strengths="In the starter episode, Jesse Pujji covers "
              "his share of an advertising agency sale, how he invested it, and what his family spends.",
    consider="It is about life after the money arrives, so there is little on finding an "
             "idea.",
    included="If you lean in when Parr and Puri ask a guest what they earn, start here.",
)

OPERATORS = dict(
    name="Operators",
    site=OPERATORS_URL,
    apple=OPERATORS_APPLE_URL,
    facts=[
        ("Hosts", "Sean Frank (Ridge), Mike Beckham (Simple Modern), Matt Bertulli (Pela Case and Lomi), and "
                  "Jason Panzer (HexClad), in changing groups"),
        ("Format", "Panel talk, founder interviews, and a series on building a new brand"),
        ("Length", "About 71 minutes (2026 median)"),
        ("Latest episode checked", "December 14, 2026"),
        ("Start with", "How Ecommerce Founders Get Rich: Exits, Dividends, Debt &amp; Salary (August 5, 2026), "
                       "60 minutes"),
    ],
    overview="People who run consumer brands compare notes on what is working. The "
             + cite("show's site", OPERATORS_URL) + " also describes Operators Build, a series in which the team puts "
             "$500,000 into a new online brand and reports on it in public. Those episodes began in August 2026 in "
             + cite("the same feed", OPERATORS_FEED_URL) + ".",
    strengths="In the starter episode, four chief executives walk "
              "through the ways an owner gets paid, from dividends to a sale, and compare how much salary to take.",
    consider="It stays close to ecommerce, and many recent episodes are about ads and landing pages. If you do not "
             "sell a product online, choose by title.",
    included="It is our pick for banter because the same few owners keep coming back to talk shop and compare "
             "mistakes.",
)

SIDE_HUSTLE_SHOW = dict(
    name="The Side Hustle Show",
    site=shows.SIDE_HUSTLE_URL,
    facts=[
        ("Host", "Nick Loper of Side Hustle Nation"),
        ("Format", "How-to interviews, weekly on Thursdays with extra Monday episodes"),
        ("Length", "About 48 minutes (2026 median, new episodes only)"),
        ("Latest episode checked", "December 14, 2026"),
        ("Start with", "754: He Sold $3M in Coffee From a Bike (August 13, 2026), 41 minutes"),
    ],
    overview="Nick Loper has asked people how they earn money outside a regular job since 2013. The "
             + cite("feed", SIDE_HUSTLE_FEED_URL) + " had reached episode 775 by mid-December 2026, with recent "
             "guests in party games and self-storage.",
    strengths="Vlad Priadko, the coffee bike guest, did not want a lease or a staff, so he put an espresso setup on "
              "a cargo trike. The talk covers which events pay best and how to find the first customers.",
    consider="Of 75 episodes in the 2026 feed, 15 are labeled Greatest Hits, meaning older interviews run again.",
    included="It suits the listener who likes the ideas but has evenings and a small budget, not investors.",
)

STARTER_STORY = dict(
    name="Starter Story",
    site=STARTER_STORY_URL,
    apple=STARTER_STORY_APPLE_URL,
    author="Pat Walls",
    facts=[
        ("Host", "Pat Walls, who founded Starter Story in 2017"),
        ("Format", "Short founder case studies, recently on Wednesdays and Sundays"),
        ("Length", "About 15 minutes (2026 median, " + cite("feed", STARTER_STORY_FEED_URL) + ")"),
        ("Publisher", "HubSpot Media"),
        ("Latest episode checked", "December 13, 2026"),
        ("Start with", "I Make $30K/Month From the Most Boring Website on the Internet (October 28, 2026), "
                       "13 minutes"),
    ],
    overview="One founder explains one business: what it is, what it earns, how it started, and how it found "
             "customers. " + cite("HubSpot bought the company", HUBSPOT_STARTER_STORY_URL) + " in 2026, "
             "so it now shares an owner "
             "with My First Million.",
    strengths="The starter episode is about Excel Exercises, a site that does one thing: help people practice Excel. "
              "Jake, its founder, explains how he built it and how it grew.",
    consider="Nearly all recent guests make apps or software, so the mix of businesses is narrow, and 15 minutes "
             "leaves little room for the years that went badly.",
    included="It is the quickest way on this page to hear a founder share revenue figures.",
)

STARTUP_IDEAS = dict(
    name="The Startup Ideas Podcast",
    site=STARTUP_IDEAS_APPLE_URL,
    author="Greg Isenberg",
    facts=[
        ("Host", "Greg Isenberg, CEO of Late Checkout"),
        ("Format", "Guest demos, brainstorms, and solo episodes, about two a week"),
        ("Length", "About 38 minutes (2026 median)"),
        ("Latest episode checked", "December 15, 2026"),
        ("Start with", "8 AI-Proof Businesses I'd build in 2027 (November 4, 2026), 22 minutes"),
    ],
    overview="Isenberg and his guests talk through products a small team could build now. Its "
             + cite("Apple Podcasts page", STARTUP_IDEAS_APPLE_URL) + " promises free startup ideas twice a week. "
             "In " + cite("the 2026 feed", STARTUP_IDEAS_FEED_URL) + " that often means a guest sharing a screen "
             "and showing how an AI tool works.",
    strengths="The starter episode gives you a way to sort ideas. It sets out eight kinds of business that are hard "
              "to copy, from physical companies to marketplaces, and says which ones Isenberg ranks highest.",
    consider="More than half of its 2026 titles mention AI or a chatbot by name. Episodes about a new model can date "
             "quickly.",
    included="It shares the main promise of My First Million and narrows it to software and online companies.",
)

LISTICLE = dict(
    slug="podcasts-like-my-first-million-2026",
    title_tag="Podcasts Like My First Million: 8 Picks Compared for 2026",
    meta_description="Eight podcasts like My First Million, matched to why you listen: business ideas, host "
                     "banter, real numbers, founder stories, or buying a small business.",
    headline="8 Podcasts Like My First Million: What to Play Next in 2026",
    og_description="Eight podcasts for My First Million fans, matched to why you listen: ideas, banter, real "
                   "numbers, founder stories, or buying a small business.",
    published="2026-12-15",
    modified="2026-12-15",
    checked="December 2026",
    tldr_close="Not sure? Play the rubber duck episode of Acquisitions Anonymous for the fun of it, then "
               "<a href=\"/episodes/gary-dennis\">Gary Dennis</a> on our show to hear how a side hustle became a "
               "car wash company.",
    kicker="Podcast picks",
    read_minutes=13,
    h1="8 Podcasts Like My First Million:",
    h1_em="What to Play Next in 2026",
    answer="<strong>If you like My First Million for business ideas, try The Koerner Office or The Startup Ideas "
           "Podcast. For host banter, try Operators. For real numbers, try Moneywise. For founder stories, try "
           "Starter Story. For buying small businesses, try Acquisitions Anonymous.</strong> The Side Hustle Show "
           "suits people with a day job. Our own show, The Making Of Hosted By Jack Pitts, interviews owners of "
           "private companies and is listed first, with disclosure. That makes eight.",
    table_heading="Podcasts Like My First Million at a Glance",
    table_intro="<p>The Making Of Hosted By Jack Pitts publishes this list and ranks itself first; see the "
                "<a href=\"#disclosure-and-methodology\">disclosure</a>. The other seven are in alphabetical "
                "order, with lengths taken from each feed's 2026 episodes.</p>",
    table_columns=["Best for", "Format", "Typical length", "What carries over from My First Million"],
    our_show=our_show(
        badge="Best for private owners",
        pick_line="is best for hearing owners of private companies explain how the idea turned into a business. It "
                  "is a long interview, not a brainstorming show.",
        table=["Listeners who have heard plenty of ideas and want to know what running one is like",
               "Interview, usually one guest",
               "About an hour",
               "Curiosity about how ordinary businesses make money"],
        overview_note="Start with <a href=\"/episodes/gary-dennis\">Gary Dennis</a>, who left investment banking "
                      "and went from one self-serve car wash to more than 30 acquisitions.",
        why_first="<p><strong>It is our show.</strong> The top spot is a house pick, and we do not claim the show "
                  "does what Sam Parr and Shaan Puri do.</p>\n"
                  "      <p><strong>What it adds is the long middle.</strong> An idea takes a minute to say and "
                  "years to run. <a href=\"/episodes/david-sauers\">David Sauers</a> got his from a frustrating "
                  "visit to a local festival. His interview follows the 20-plus years it took to grow Royal "
                  "Restrooms, a luxury portable restroom company, into a nationwide franchise.</p>",
        choose_another="<p><strong>Skip it if you want a list of ideas by the end of the episode.</strong> Nobody "
                       "brainstorms, there is no co-host to joke with, and guests do not always share revenue. "
                       "New episodes come every few weeks, and there are 22 as of December 2026. For fresh ideas "
                       "every week, choose The Koerner Office. For hosts trading opinions, choose Operators or "
                       "Acquisitions Anonymous.</p>",
    ),
    shows=[
        other_show(**ACQUISITIONS_ANONYMOUS,
                   pick_line="is best for learning how to judge a small business that is for sale.",
                   table=["Listeners who would sooner buy a company than start one",
                          "Host panel, one listing", "About 34 minutes",
                          "Hosts debating an unusual business"]),
        other_show(**KOERNER_OFFICE,
                   pick_line="is best for business ideas you could start locally, often with little money.",
                   table=["Fans of the idea episodes who want steps to follow",
                          "Solo or interview", "About 42 minutes",
                          "A steady supply of small business ideas"]),
        other_show(**MONEYWISE,
                   pick_line="is best for real numbers, including net worth and monthly spending.",
                   table=["Anyone curious about what founders keep, spend, and regret",
                          "Interview or short solo", "About 46 minutes",
                          "Frank talk about money; Sam Parr once hosted"]),
        other_show(**OPERATORS,
                   pick_line="is best for banter between people who run large consumer brands.",
                   table=["Ecommerce owners, and fans of a regular group of hosts",
                          "Panel or interview", "About 71 minutes",
                          "Regular hosts who talk shop together"]),
        other_show(**SIDE_HUSTLE_SHOW,
                   pick_line="is best for starting something small while you keep your job.",
                   table=["People with a paycheck and a few free hours a week",
                          "How-to interview", "About 48 minutes",
                          "Odd ways to earn money, explained"]),
        other_show(**STARTER_STORY,
                   pick_line="is best for short founder stories with revenue figures.",
                   table=["Listeners who want one founder's story in a quarter of an hour",
                          "Short case study", "About 15 minutes",
                          "Founders who share their revenue"]),
        other_show(**STARTUP_IDEAS,
                   pick_line="is best for software and AI business ideas.",
                   table=["Builders looking for an online product to work on",
                          "Demo, brainstorm, or solo", "About 38 minutes",
                          "New ideas, sorted by someone who builds"]),
    ],
    sections_before=[
        ("What My First Million Is",
         "<p>My First Million is a business podcast hosted by Sam Parr and Shaan Puri and published by HubSpot "
         "Media. Its " + cite("Apple Podcasts page", MFM_APPLE_URL) + " says the two \"brainstorm new business ideas "
         "based on trends &amp; opportunities they see in the market,\" sometimes with well-known guests. The "
         + cite("show's own site", shows.MFM_URL) + " sums it up as \"two guys, talking about business,\" and says "
         "both have sold companies.</p>\n"
         "    <p>The " + cite("feed", MFM_FEED_URL) + " starts in June 2019. It shows 109 episodes between January 1 "
         "and December 11, 2026, two of them built from older clips. That is two to three most weeks, and the typical one runs about 59 minutes. Episode "
         "891, Is AI coming for me and the boys?, was the newest when we looked. Some episodes are the two hosts "
         "trading ideas, and others are interviews with investors or founders.</p>"),
        ("Disclosure and Methodology", DISCLOSURE),
        ("How We Checked These Shows",
         "<p>On December 15, 2026, we opened the feed of every show listed. To stay on the page, a show "
         "needed a new episode within 60 days. Reruns did not count. Our newest is "
         "<a href=\"/episodes/jessica-freiburg\">Jessica Freiburg</a>, "
         "from December 10.</p>\n"
         "    <p>Typical length is the median of 2026 episodes, leaving out labeled reruns and anything shorter "
         "than 10 minutes. We chose starter episodes from their titles, lengths, and show notes. Income figures "
         "are claims by the shows and their guests, which we did not audit.</p>"),
    ],
    sections_after=[
        ("How to Choose Your Next Show",
         "<p>What was the last My First Million episode you sent to a friend?</p>\n"
         "    <ul>\n"
         "      <li><strong>A local business idea:</strong> The Koerner Office, or The Side Hustle Show if you are "
         "keeping your job.</li>\n"
         "      <li><strong>An app or AI idea:</strong> The Startup Ideas Podcast, or Starter Story to hear from "
         "someone who shipped one.</li>\n"
         "      <li><strong>Sam and Shaan joking around:</strong> Operators or Acquisitions Anonymous.</li>\n"
         "      <li><strong>A guest whose net worth you looked up:</strong> Moneywise.</li>\n"
         "      <li><strong>A plain company that does well:</strong> The Making Of Hosted By Jack Pitts, or our "
         "list of <a href=\"/articles/best-podcasts-about-boring-businesses-2026\">boring business "
         "podcasts</a>.</li>\n"
         "    </ul>\n"
         "    <p>Ready to buy? See our <a href=\"/articles/best-podcasts-about-buying-and-selling-a-business-"
         "2026\">podcasts about buying and selling a business</a>.</p>"),
        ("Try a Host You Already Heard on My First Million",
         "<p>Five of the seven other shows have a host who has been a My First Million guest, and a sixth shares "
         "a recent guest. Play the first episode, and if you like the person, play the second.</p>\n"
         "    <ul>\n"
         "      <li><strong>Chris Koerner:</strong> The Side Hustle King: 11 Easy Businesses Anyone Can Start "
         "(September 2025), then 11 Proven Businesses My Listeners Started on The Koerner Office (October "
         "2026).</li>\n"
         "      <li><strong>Greg Isenberg:</strong> 5 AI Tools I'd Use to Make $1M (October 2025), then his solo "
         "AI-proof episode above.</li>\n"
         "      <li><strong>Pat Walls:</strong> Dumb iPhone Apps Are Making People Rich Again (February 2026), "
         "then any Starter Story case study.</li>\n"
         "      <li><strong>Sean Frank:</strong> How to win in ecom in 2025 (March 2025), then the Operators "
         "episode on how founders get paid.</li>\n"
         "      <li><strong>Michael Girdley:</strong> Why Fireworks Are A Cash Cow (June 2022), then any recent "
         "Acquisitions Anonymous.</li>\n"
         "      <li><strong>Jesse Pujji:</strong> 6 businesses ideas I'd write a check for today (December 2026), "
         "then his Moneywise interview.</li>\n"
         "    </ul>"),
        ("Shows We Checked and Left Off",
         "<p>All but the last of these passed the 60-day check. We left them off for fit or overlap.</p>\n"
         "    <ul>\n"
         "      <li><strong>How I Built This</strong> has <a href=\"/articles/podcasts-like-how-i-built-this-2026\">"
         "its own page</a> here.</li>\n"
         "      <li><strong>The Game with Alex Hormozi</strong> is mostly " + cite("one host's advice", GAME_FEED_URL)
         + " on sales and managing people.</li>\n"
         "      <li><strong>Side Hustle Pro</strong>, hosted by Nicaila Matthews Okome, "
         + cite("interviews Black women entrepreneurs", SIDE_HUSTLE_PRO_FEED_URL) + " who turned side hustles into "
         "businesses. It is worth a listen; we kept this list to one side hustle show.</li>\n"
         "      <li><strong>The Diary Of A CEO</strong> now ranges " + cite("from religion to boxing", DOAC_FEED_URL)
         + ".</li>\n"
         "      <li><strong>The Tim Ferriss Show</strong> covers " + cite("habits, learning, and Zen", FERRISS_FEED_URL)
         + " as well as companies.</li>\n"
         "      <li><strong>The Prof G Pod</strong> spends much of its time on "
         + cite("politics, markets, and the news", PROF_G_FEED_URL) + ".</li>\n"
         "      <li><strong>The UpFlip Podcast</strong> would have fit. Its " + cite("newest episode", UPFLIP_FEED_URL)
         + " is from September 21, 2026, outside "
         "our window.</li>\n"
         "    </ul>"),
    ],
    faqs=[
        ("What podcasts are similar to My First Million?",
         "The Koerner Office and The Startup Ideas Podcast are the most similar to My First Million, because both "
         "focus on new business ideas. Operators offers host banter, Moneywise shares personal money figures, "
         "Starter Story tells short founder stories, and Acquisitions Anonymous reviews small businesses for "
         "sale."),
        ("What are the best podcasts for business ideas?",
         "Our picks for business ideas are My First Million, The Koerner Office, The Startup Ideas Podcast, and The "
         "Side Hustle Show. Choose The Koerner Office for local services, The Startup Ideas Podcast for software "
         "and AI products, and The Side Hustle Show for work you can do around a job."),
        ("What should I listen to after My First Million?",
         "After My First Million, start with a guest you already liked. Chris Koerner, Greg Isenberg, Pat Walls, "
         "Sean Frank, and Michael Girdley have all been on the show, and each hosts a podcast on this list. Jesse "
         "Pujji, a December 2026 guest, also has a Moneywise episode."),
        ("How is My First Million different from an owner interview show?",
         "My First Million is mainly about what could be built, while an owner interview show is about what one "
         "person did build. Sam Parr and Shaan Puri may cover several ideas in an episode. The Making Of Hosted By "
         "Jack Pitts, our show, usually spends about an hour with one guest."),
        ("Who hosts My First Million, and how long are the episodes?",
         "Sam Parr and Shaan Puri host My First Million, published by HubSpot Media. The typical 2026 episode runs "
         "about 59 minutes, though a few are under half an hour and one passed two hours. New episodes come out "
         "two to three times most weeks."),
        ("Is there a podcast like My First Million about buying small businesses?",
         "Yes, Acquisitions Anonymous is the closest fit. Its hosts review a real business for sale twice a week "
         "and debate the price, the risks, and whether they would buy it. Episodes typically run about 34 minutes. "
         "Subjects in 2026 included a flamethrower maker and a rubber duck company."),
    ],
    sources=[
        *SHOW_SOURCES,
        ("Apple Podcasts: My First Million", MFM_APPLE_URL),
        *shows.sources_for(shows.MFM_URL),
        ("Megaphone: My First Million (podcast feed)", MFM_FEED_URL),
        ("Acquisitions Anonymous: Official Site", AA_SITE_URL),
        ("Buzzsprout: Acquisitions Anonymous (podcast feed)", AA_FEED_URL),
        ("Apple Podcasts: The Koerner Office", KOERNER_APPLE_URL),
        ("Anchor: The Koerner Office (podcast feed)", KOERNER_FEED_URL),
        ("Hampton: Moneywise Podcast with Daniel Berk", MONEYWISE_URL),
        ("Transistor: Moneywise (podcast feed)", MONEYWISE_FEED_URL),
        ("Operators: Official Site", OPERATORS_URL),
        ("Anchor: Operators (podcast feed)", OPERATORS_FEED_URL),
        *shows.sources_for(shows.SIDE_HUSTLE_URL),
        ("Megaphone: The Side Hustle Show (podcast feed)", SIDE_HUSTLE_FEED_URL),
        ("Apple Podcasts: Starter Story", STARTER_STORY_APPLE_URL),
        ("Flightcast: Starter Story (podcast feed)", STARTER_STORY_FEED_URL),
        ("HubSpot: What We're Building with Starter Story", HUBSPOT_STARTER_STORY_URL),
        ("Apple Podcasts: The Startup Ideas Podcast", STARTUP_IDEAS_APPLE_URL),
        ("Flightcast: The Startup Ideas Podcast (podcast feed)", STARTUP_IDEAS_FEED_URL),
        *shows.sources_for(shows.HIBT_FEED_URL),
        ("Flightcast: The Game with Alex Hormozi (podcast feed)", GAME_FEED_URL),
        ("Acast: Side Hustle Pro (podcast feed)", SIDE_HUSTLE_PRO_FEED_URL),
        ("Flightcast: The Diary Of A CEO (podcast feed)", DOAC_FEED_URL),
        ("ART19: The Tim Ferriss Show (podcast feed)", FERRISS_FEED_URL),
        ("Megaphone: The Prof G Pod (podcast feed)", PROF_G_FEED_URL),
        ("Buzzsprout: The UpFlip Podcast (podcast feed)", UPFLIP_FEED_URL),
    ],
    episodes_intro="Seven episodes of The Making Of for My First Million fans, picked for the idea behind the "
                   "business or the deals that grew it.",
    episodes=[
        ("gary-dennis", "Gary Dennis on a side hustle idea that became Mammoth Holdings' first car wash"),
        ("david-sauers", "David Sauers on why carrying out an idea matters more than having one"),
        ("dave-menz", "Dave Menz on buying a laundromat that was losing money, with no outside capital"),
        ("58-acquisitions-2-5-billion-in-exits",
         "Adam Coffey on 58 acquisitions and what he would do if he were 23 again"),
        ("adam-stevenson", "Adam Stevenson on landscaping, a music label, a cafe, and supercar driving"),
        ("jesse-choe", "Jesse Choe on raising $1M at 19 and the pivots that led to Bidflow"),
        ("doug-taylor", "Doug Taylor on growing Taylor's Candy and acquiring Windy City Popcorn"),
    ],
)
