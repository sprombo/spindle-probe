# The Daily Spark, No. 12, Thursday, December 24, 2026 (Christmas Eve)
# Written the morning of Dec 24 (Pacific), from about 4:50 a.m.

FRONT = [
    {'id': 'truce', 'brief': "The Christmas truce in Ukraine began on time. Each side accuses the other of small breaches, and I found no report of a big one."},
    {'id': 'wx-sparks', 'brief': 'Wind this afternoon, light snow after bedtime, and a second Sierra storm due Saturday. The travel gap is Friday midday to dark.'},
    {'id': 'glasses', 'brief': "A Dutch court orders Meta to stop selling camera glasses. The tiny warning light didn't warn anyone."},
    {'id': 'sonnet', 'brief': "OpenAI takes a second look at the AI agents that held a wedding: 15,000 messages, hidden love letters, and a person who egged them on."},
    {'id': 'bhutan', 'brief': 'Good News: from 40,000 cases of malaria a year to none, and the arithmetic that makes it possible.'},
]
FRONTNOTE = """The news is up early; the Deep Dive and the features follow within the hour."""
COLOPHON = """**Edition No. 12**, first printing. Features to follow."""
PAGES = ['See the source list under each story.']

EDITION = {
    "date": "2026-12-24",
    "dateline": "Thursday, December 24, 2026",
    "number": "12",
    "front_note": FRONTNOTE,
    "need_to_know": [
        "**Sparks:** gusts of 30 to 40 mph this afternoon, light snow overnight, under half an inch. Tahoe advisory from 4 p.m. today to 10 a.m. Friday; a second storm watch runs late Friday night through late Saturday.",
        "**McHenry County:** 20s, wind and brief snow squalls today. **Waterloo:** near freezing today, then a sunny Christmas in the 40s.",
        "**World:** the 48-hour truce in Ukraine is mostly holding, with accusations on both sides; it ends at 1:01 p.m. Pacific on Friday. The US and China extended their trade truce to July 10.",
        "**AI:** a Dutch court halted sales of Meta's camera glasses. President Trump still hasn't signed the chip bill. Nothing in AI safety needs your attention tonight.",
    ],
    "ai_weather": ('3, Gusty', "Unchanged. The week's trouble was thin supervision, not wicked machines: one employee with too much access, one label that switched off a filter. No harm reported. Your part today: nothing at all."),
    "front": FRONT,
    "closing": "That's the paper. Go and sit with whoever's in the other room.",
    "masthead": __import__("runpy").run_path(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "2026-12-23", "00_meta.py"))["EDITION"]["masthead"],
    "colophon": COLOPHON,
    "pages_read": PAGES,
}
