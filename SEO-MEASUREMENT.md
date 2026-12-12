# Measuring search and AI discovery

How to tell whether the articles, lists, and episode pages are bringing in
listeners. Written December 12, 2026. No numbers here are estimates: every
baseline below is either measured or marked "not yet measured".

## Baseline on December 12, 2026

| What | Baseline | Where it comes from |
|---|---|---|
| Site analytics | None installed. No pageview data exists before this date. | Repo audit: no analytics script on any page |
| Crawler access | Googlebot, Bingbot, OAI-SearchBot, PerplexityBot, Claude-SearchBot, GPTBot, ClaudeBot all get HTTP 200 | `curl` with each user agent, plus `check_crawler_access.py` in CI |
| robots.txt | Allows every crawler and points to the sitemap. Training crawlers were not changed. | robots.txt |
| Listeners | About 350 per episode, 54 five-star ratings on Spotify (as stated by Jack) | Spotify for Creators, Apple Podcasts Connect |
| Search Console, Bing Webmaster Tools | Not yet confirmed as connected. Not yet measured. | |

## Set up once (about 30 minutes, all free)

1. **Google Search Console.** Add a Domain property for
   themakingofhostedbyjackpitts.com (DNS TXT record in Cloudflare) and submit
   `https://themakingofhostedbyjackpitts.com/sitemap.xml`. Clicks and
   impressions from AI Overviews and AI Mode are counted inside the normal
   Performance report, not broken out separately.
2. **Bing Webmaster Tools.** Import the site from Search Console. Bing's index
   powers Copilot and feeds ChatGPT search. Check which AI or Copilot
   reports it offers.
3. **Cloudflare Web Analytics.** Turn it on in the Cloudflare dashboard. It is
   cookieless, so no consent banner is needed, and it shows referrers:
   chatgpt.com, perplexity.ai, gemini.google.com, claude.ai and
   copilot.microsoft.com show up when AI answers send visitors.
4. **IndexNow.** After each deploy with new pages, run
   `python3 submit_indexnow.py` (Bing and others; Google does not use it).

## What to watch, monthly

| Signal | Tool | Notes |
|---|---|---|
| Impressions and clicks per article | Search Console, Pages | Filter by `/articles/` |
| Queries each article ranks for | Search Console, Queries | Compare with the article's target searches |
| Branded searches | Search Console, queries containing "making of" or "jack pitts" | The clearest sign the show itself is becoming known |
| AI referrals | Cloudflare Web Analytics, Referrers | chatgpt.com, perplexity.ai, gemini.google.com, claude.ai, copilot.microsoft.com |
| Episode page traffic | Cloudflare Web Analytics, path `/episodes/` | |
| Follows and listens | Spotify for Creators, Apple Podcasts Connect, YouTube Studio | Month over month, not day to day |
| Outbound clicks to Spotify and Apple | Not measurable today | Needs a small click-tracking script; optional |
| Backlinks earned | Search Console, Links; Bing Webmaster Tools, Backlinks | |
| Guest and company referrals | Cloudflare Web Analytics, Referrers | Guest company sites linking to their episode |

New pages usually take one to three months to settle in rankings. Judge the
articles on a three-month window. No ranking result is guaranteed.

## Manual AI check, quarterly

Ask ChatGPT (with search), Perplexity, Gemini, Claude and Copilot the same
questions and note whether the show or the site is named or linked:

1. What are good podcasts about how business owners built their companies?
2. How did small business owners fund their first company?
3. What is The Making Of podcast with Jack Pitts?
4. What are real examples of family business succession?
5. What do owners wish they knew before selling a business?

Keep the answers in a dated note. It is anecdotal, but it is the only direct
view of AI answers available.

## Backlink opportunities (earned, never paid)

- Every past guest and their company: a short note with the episode link and
  the article that quotes them. Many companies keep a press or news page.
- Alumni outlets: Vanderbilt (host) and guests' universities.
- Local press: the Riverside-Brookfield Landmark already covered the show.
- Podcast directories that take submissions: Podcast Index, Listen Notes,
  Goodpods.
- Trade associations in guests' industries (car wash, coatings, pet care,
  hospitality, accounting), which often feature member stories.
