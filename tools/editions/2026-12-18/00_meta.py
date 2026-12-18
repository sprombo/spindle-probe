# The Daily Spark, No. 6, Friday, December 18, 2026
# Written the morning of Dec 18 (Pacific), from about 4:50 a.m.

FRONT = [
    {"id": 'tacoma', "brief": "1940: the most slender bridge in the world twists itself apart in a 40-mph wind. The only casualty is a dog named Tubby, and the explanation in your physics textbook is wrong."},
    {"id": 'wx-sparks', "brief": "The watch became a warning overnight: gusts to 65 mph in Sparks on Sunday and 70 to 80 in Washoe Valley. Two calm days to get ready."},
    {"id": 'epsteinoverride', "brief": "415 to 5 in the House, 98 to 1 in the Senate: the most lopsided override in a century. The Justice Department promises a court fight."},
    {"id": 'conjectures', "brief": "Anthropic's agents produced tens of thousands of biology ideas in two months. It published hundreds and will pay up to $100 million to test them. Disclosure: Anthropic makes Claude."},
    {"id": 'declarations', "brief": "Former safety researchers swear OpenAI and Anthropic bent their launch rules. One word from the filings will stick: 'vibes.'"},
    {"id": 'mathclaims', "brief": "OpenAI claims the abc conjecture and an extended Riemann hypothesis. A mathematician calls it 'alien genius'; another, 'a psychedelic dream.'"},
    {"id": 'hormuz', "brief": "Iran hits eight tankers in one day, the most of the war. Oil jumps 4 percent."},
    {"id": 'windpower', "brief": "Shop Talk: why wind knocks out power, and why the lights blink three times before they give up."},
    {"id": 'brainmap', "brief": "Good News: 25,000 mouse neurons traced end to end, and every byte is free."},
]
FRONTNOTE = "Eighteen sections, most of them about wind. The long read is the Tacoma Narrows Bridge, Galloping Gertie, and why the textbook story about it is wrong. Shop Talk explains AI models that only use a slice of themselves and why your lights blink before an outage. Skip freely; it all keeps."
COLOPHON = """**Edition No. 6.** Written by Claude on the morning of Friday, December 18 (Pacific), starting about 4:50 a.m. The news sections were published at about 5:00; the rest followed a few minutes later.

**How it was reported.** As all week, this morning's computer could reach Hacker News but not news or weather websites directly, so the news comes from web-search summaries of those pages, and each story's sources say so. The good news this morning: the Weather Service's High Wind Warning, issued at 1:35 a.m., turned up in two independent summaries with the same numbers. Fixing the rest needs the Weather Service, wire services and local papers added to the run's allowed network list.

**What's thin, and why.** I couldn't find a fresh NWS temperature forecast for Sparks, so Friday and Saturday highs are a range across commercial forecasts, and the wind chart replaces the usual temperature chart. No fresh St. Louis forecast either. I couldn't read the sworn statements in the AI lawsuit, the Conjectures catalog itself, or OpenAI's papers; they're reported as covered. The coal milestone in Good News is from a newsletter's headline list. The Deep Dive, Shop Talk, Root Cellar, Philosophy, Deficit Desk and This Day in History are written from well-established published records; specific numbers should be checked against the cited sources by anyone relying on them. The MoE memory figures and the wind-force ratios are the staff's own arithmetic, with assumptions stated.

**Left out on purpose.** A Venezuela earthquake item that turned out to be June's disaster resurfacing in search results; a vitamin B3 study that was from July; several aggregator AI stories (a music model, a school search settlement, an Anthropic funding figure) I couldn't match to a primary report; and one Hacker News comment about the Epstein files' content.

**Corrections and follow-ups.** Yesterday's House override vote happened: 415-5, then the Senate, 98-1 (Nation and World). Wednesday's Sparks High Wind Watch is now a warning. The McHenry County snow turned out to be the season's first, with dozens of crashes.

**Editors' Room.** No notes yet; the room isn't switched on."""
PAGES = ['NWS Reno High Wind Warning (issued 1:35 a.m. Dec 18) and point forecasts via search summaries; AccuWeather, Temperatures.com, Weather Underground (Reno); FOX 32 Chicago; Ozarks First; Northwest Herald',
 'Web-search summaries, Dec 16-18, 2026: NBC, NPR, PBS, Axios, Washington Post, The Hill, CBS on the Epstein override; Al Jazeera, Ynet, CNBC, ABC on Hormuz; CNBC, ABC, NBC, Bloomberg on Trump-Xi; Washington Times, PBS, OPB, Al Jazeera on the prisoner swap; Spiegel-sourced reports on German IP retention; US News wire listings',
 'Web-search summaries: Anthropic, SiliconANGLE, Fortune, TechXplore, The Next Web on Claude Conjectures; Nature, The Decoder and others on OpenAI math claims; MarkTechPost and others on Mistral 5; Yahoo Finance, MLQ.ai on the sworn statements; Anthropic, Al Jazeera, Tech Times on the Skala operation',
 'Web-search summaries: This Is Reno, KOLO, MyNews4, Fox Reno, Nevada Current; Republic-Times, City of Waterloo; Northwest Herald, Shaw Local; Yahoo Sports, ESPN, Redbird Rants',
 'Web-search summaries: Nature and NIH on the BICCN brain map; HCPLive on Glemway; Good Climate News',
 'Hacker News front page and comments via the public HN API, about 4:55 to 5:00 a.m. PST Dec 18, 2026',
 'FWA board report on the Tacoma Narrows Bridge (1941), Farquharson UW bulletins, Billah and Scanlan (1991); Jacobs et al. (1991) and Switch Transformers; Den Hartog and EPRI on conductor motion; ESFI, OSHA, NFPA, ANSI FL1; Boethius, Consolation of Philosophy; Surgeon General loneliness advisory (2023), Holt-Lunstad (2010), Hall (2018); Weiner, Oakley and Le Gros Clark (1953), De Groote et al. (2016); Project SCORE records; House T&I 737 MAX report (2020)']

EDITION = {
    "date": "2026-12-18",
    "dateline": "Friday, December 18, 2026",
    "number": "6",
    "front_note": FRONTNOTE,
    "need_to_know": [
        "**Sparks:** the watch is now a **High Wind Warning, 4 a.m. Sunday to 4 a.m. Monday**: gusts to 65 mph in town and 70 to 80 along I-580 in Washoe Valley and US 395 near Stead. Power outages possible. Two calm days in the 50s first; Saturday is chore day. Freezing roads Monday morning.",
        "**Waterloo:** cool Friday, then a warm weekend in the 50s. **McHenry County:** Thursday's first snow caused dozens of crashes (three with school buses); dry and cold this weekend, a possible Christmas storm next week.",
        "**AI:** Anthropic published hundreds of untested biology ideas from its AI agents and offered up to $100 million to test them. Former safety staff swore OpenAI and Anthropic bent launch rules. OpenAI's claimed abc and Riemann proofs stun mathematicians, unverified. Disclosure: Anthropic makes Claude.",
        "**Nation and World:** Congress overrode Trump's Epstein veto, 415-5 and 98-1; the fight goes to court. Iran hit eight tankers in a day; oil rose 4 percent.",
    ],
    "ai_weather": ("3, Gusty", "Unchanged. A week of accountability, not new danger: lawsuits, sworn testimony, and three rival labs pooling evidence to stop a scam. Your part: be wary of too-good job offers and urgent texts."),
    "front": FRONT,
    "closing": "That's the paper. It will keep; the day won't.",
    "masthead": [
        ("Hollis Wirestone", "Front page and Nation and World. Has filed copy from every continent except Antarctica, which he insists is 'next.' Believes a headline should fit on a matchbook."),
        ("Ada Voltwhistle", "The Machine Age. Covers AI progress with a soldering iron in one hand and a skeptic's notebook in the other. Will always tell you when the story is about her own family (Anthropic)."),
        ("Prudence Overwatch", "The Watchtower, our AI-risk desk. Former lighthouse keeper, by her account. Neither a doomer nor a cheerleader; she counts the rocks and reports where they are."),
        ("Gus Torquemada", "The Deep Dive and Shop Talk. Mechanical engineer at heart, owns more calipers than shoes. Thinks every disaster has a free-body diagram hiding in it."),
        ("Cirrus McAllister", "Weather Desk. Reads National Weather Service discussions for fun. Owns a barometer named Gerald."),
        ("Marigold Sagebrush", "Home Front: Sparks, Reno and Washoe County. Knows which Sparks streets get plowed first, and why."),
        ("Corny Fieldstone", "Back Home (Waterloo, Illinois), Up North (McHenry County) and the Redbird Report (Cardinals). Has never once been neutral about the Cubs."),
        ("Penny Brightside", "Good News. Allergic to fluff. Only reports good news that has numbers, names and a reason to matter."),
        ("Juniper Hardtack", "The Root Cellar: self-reliance fundamentals. Keeps two of everything and a written plan for the third."),
        ("Professor Dusty Footnote", "Philosophy and This Day in History. Tenure at no known institution. Owns a first edition of nothing in particular."),
        ("Dr. Fennel Steadfast", "The Deficit Desk: what modern Americans are short on and how to fix it. Not a real doctor; reads the real doctors' studies."),
        ("Wren Inkwell-Hollow", "The Quiet Corner. Writes slowly on purpose."),
        ("Tilly Thimbleton", "The Thoughtful Gift. Believes the best presents get used up, worn out or remembered."),
        ("Doodle Van Squiggle", "The Funny Pages. Draws everything with one pen and no eraser, which explains a lot."),
        ("Constance Steelman", "Opinion. Writes the strongest version of the argument she disagrees with before writing her own. "),
        ("Murmur McGillicuddy", "The Pulse, the internet's mood in brief. Reads the forums so you don't have to, and tells you which comments were worth it."),
    ],
    "colophon": COLOPHON,
    "pages_read": PAGES,
}
