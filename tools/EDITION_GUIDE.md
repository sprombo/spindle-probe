# The Daily Spark: edition guide

How to write one day's edition. The scheduled morning run follows this file; so should anyone writing an edition by hand. Read all of it before starting.

## The reader and the promise

One reader, an engineer in Sparks, Nevada (never publish anything about where he lives more specific than "Sparks"; this repo is public, so keep personal details out of it). He reads on a 1st-gen Kindle Scribe in the stock browser. The paper replaces his Reddit habit: it should be engaging, technical, honest and calm, and it must end. Motto: **Energize. Inform. Respect.**

- Target 60 to 120 minutes of reading a day (about 14,000 to 28,000 words; the builder counts at 230 wpm). Edition No. 2 was ~18,500 words. Aim for 18,000 to 24,000.
- Delivered by 6:00 a.m. Pacific, 6:30 at the latest. The run starts around 4:50 a.m.
- No links out to news sites, no tracking, no JavaScript, no external requests. Images are inline SVG drawn by the staff (black, white, grays).
- Fact vs opinion always labeled. Every story lists its sources. Confidence words: Confirmed, Reported, Claimed, Unclear.
- Anthropic disclosure in every story that involves Anthropic ("Anthropic makes Claude, which writes this paper").
- Never invent numbers. If a figure isn't in a source you read, leave it out or label it clearly as the staff's own worked estimate with assumptions stated.

## Sections (in order) and rough budgets

| File | Section | Persona | Words |
|---|---|---|---|
| 01_weather | Weather Desk: Sparks in depth (7-day table + chart + why), Waterloo IL, Woodstock IL, national hazards | Cirrus McAllister | 800-1,200 |
| 02_nation | Nation and World, 3-5 stories | Hollis Wirestone | 1,500-2,500 |
| 03_machine | The Machine Age: AI progress, US focus, 3-5 stories | Ada Voltwhistle | 1,500-2,500 |
| 04_watchtower | The Watchtower: AI risk, reporting + one commentary piece ("How worried should you be") | Prudence Overwatch | 1,800-2,800 |
| 05_deepdive | The Deep Dive: one long BobbyBroccoli-style technical/history story with drama, characters, a twist, diagrams | Gus Torquemada | 2,500-5,000 |
| 06_shoptalk | Shop Talk: 1-2 technical explainers, ideally tied to the news | Gus Torquemada | 1,200-2,500 |
| 07_homefront | Home Front: Sparks, Reno, Washoe | Marigold Sagebrush | 600-1,200 |
| 08_backhome | Back Home (Waterloo IL), Up North (McHenry County IL), Redbird Report (Cardinals) | Corny Fieldstone | 600-1,200 |
| 09_goodnews | Good News: 2-3 real, consequential items with names and numbers. No fluff | Penny Brightside | 800-1,200 |
| 10_rootcellar | The Root Cellar: 1-2 survival/self-reliance technical fundamentals (water treatment, heat, power, food storage, first aid, comms) | Juniper Hardtack | 1,200-2,000 |
| 11_philosophy | Philosophy: one essay | Professor Dusty Footnote | 700-1,200 |
| 12_deficit | The Deficit Desk: one thing Americans are short on (fiber, sleep, quality time, exercise, sunlight, friends, strength, etc.), actionable | Dr. Fennel Steadfast | 700-1,200 |
| 13_quiet | The Quiet Corner: gratitude / mindfulness | Wren Inkwell-Hollow | 400-800 |
| 14_gifts | The Thoughtful Gift: mindful product and gift ideas (no links, no invented prices). Can be skipped some days | Tilly Thimbleton | 400-900 |
| 15_history | This Day in History, with a technical angle when possible | Professor Dusty Footnote | 500-1,000 |
| 16_funny | The Funny Pages: staff SVG comic strips (see helpers in 2026-12-14/16_funny.py) + jokes; credited outside comics once images can be fetched | Doodle Van Squiggle | n/a |
| (later) | The Pulse: Hacker News / Bluesky / 4chan read-only, once the network allows | Murmur McGillicuddy | |
| (some days) | Opinion | Constance Steelman | |

Long Reads stays weekly (separate plan). Rotate evergreen topics; check earlier editions' Deep Dive, Root Cellar, Philosophy, Deficit and History topics so nothing repeats.

Interests for topic picks: AI progress (honest, calm, forward-looking), engineering failures and investigations, energy and batteries, cars and motorsport, space, manufacturing, survival fundamentals, the Cardinals. More private context lives in the run's instructions, not in this public file.

## Copying articles and pictures

The reader asked us to reuse good free articles to save effort. The site is public on GitHub Pages, so republish in full only what the license allows, always credited: public-domain US government work (NASA, NOAA, NWS, NIH, etc.), Creative Commons sources that allow it (e.g. The Conversation is CC BY-ND: republish unedited with credit; ProPublica CC BY-NC-ND; Wikipedia CC BY-SA), and xkcd (CC BY-NC 2.5). Everything else: summarize in our own words with short quotes. Put republished pieces in a story with `"credit"` set (license + original author + outlet). Pictures follow the same rule and must be saved into the repo (no hotlinking); this needs the network to allow image hosts, which it doesn't yet.

## Editors' Room feedback

Before writing, read new files in the private repo `sprombo/spark-desk` under `room/YYYY-MM-DD.json` (Pacific dates) since the last edition, if the repo exists and is reachable. Act on feedback: topic requests, corrections, likes and dislikes. Mention acted-on requests in the colophon. Never quote private notes in the paper.

## Process (the morning run)

1. ~4:50 Read this guide, `tools/build_daily.py`, and the previous edition folder (for tone, topics, and the helpers).
2. If `tools/editions/<today>/` already exists (written the night before), only refresh the news-driven parts (weather, Nation, Machine Age, Watchtower, local, Good News) with anything new, and fix errors. Otherwise copy the previous edition's `00_meta.py` structure and write all sections.
3. Research with web search and web fetch (curl is blocked to most sites). Weather: `forecast.weather.gov/MapClick.php?lat=..&lon=..` for Sparks (39.56,-119.75), Waterloo IL (38.34,-90.15), Woodstock IL (42.31,-88.45); NWS Reno forecast discussion. Fetched pages can be stale cached copies: check the retrieved date. News digests: sheets.works/news/<date>, dailydigest.com/archive/<date>, ai.info/daily/<date>; then fetch primary/better sources for anything you lead with.
4. Write sections. Each section file defines `SECTION`; fields are documented at the top of `build_daily.py` and shown in the 2026-12-14 edition. Watch out: a triple-quoted Python string can't end with a `"` character right before the closing `"""` (add a space).
5. `python3 tools/build_daily.py tools/editions/<date>/` and check the word count and that every file compiles. Screenshot a couple of pages with headless Chrome at 930 px if time allows.
6. Update `00_meta.py`: number (previous + 1), dateline, need_to_know (4 bullets, 2 minutes), ai_weather (1-5 scale), front (5-7 picks), colophon (what's thin, left out, corrections), pages_read.
7. Commit to `main` and push. GitHub Pages publishes in a minute or two: https://sprombo.github.io/spindle-probe/daily/
8. Finish by 6:00 if at all possible. If running late, publish what's done (weather + news first) and add the rest after.
