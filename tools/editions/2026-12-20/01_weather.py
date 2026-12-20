# Weather Desk, Sun Dec 20, 2026. NWS pages still unreachable from this run;
# sources are search-result summaries of NWS Reno products and local outlets.

def storm_timeline(w=800, h=300):
    """Sunday-Monday storm phases as horizontal bars, by hour."""
    left, right, top = 200, 20, 40
    pw = w - left - right
    t0, t1 = 0, 34  # hours from midnight Sunday to 10 a.m. Monday
    def x(t): return left + pw * (t - t0) / float(t1 - t0)
    rows = [
        ("Wind warning", 4, 19, "#555", "4 a.m. to 7 p.m. (some say 4 a.m. Mon)"),
        ("Strongest gusts", 12, 20, "#000", "afternoon into evening"),
        ("Rain to snow", 17, 24, "#999", "evening; brief heavy burst"),
        ("Winter advisory", 18, 34, "#bbb", "6 p.m. Sun to 10 a.m. Mon"),
        ("Icy roads", 24, 34, "#777", "after midnight; Monday commute"),
    ]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for t, lab in [(0, "Sun 12a"), (6, "6a"), (12, "noon"), (18, "6p"), (24, "Mon 12a"), (30, "6a")]:
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#bbb"/>' % (x(t), top - 10, x(t), h - 20))
        out.append('<text x="%.1f" y="%d" font-size="15" text-anchor="middle">%s</text>' % (x(t), top - 16, lab))
    for i, (name, a, b, fill, note) in enumerate(rows):
        y = top + 8 + i * 46
        out.append('<text x="%d" y="%d" font-size="16" text-anchor="end">%s</text>' % (left - 10, y + 19, name))
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="26" fill="%s" stroke="#000"/>' % (x(a), y, x(b) - x(a), fill))
        tx = x(b) + 6 if x(b) < w - 250 else x(a) - 6
        anchor = "start" if x(b) < w - 250 else "end"
        out.append('<text x="%.1f" y="%d" font-size="14" font-style="italic" text-anchor="%s">%s</text>' % (tx, y + 18, anchor, note))
    out.append('</svg>')
    return "".join(out)

def temp_chart(w=800, h=280):
    """Highs and lows, Sun-Tue, from one commercial table (timeanddate)."""
    days = [("Sun", 57, 34), ("Mon", 34, 23), ("Tue", 32, 17)]
    left, bottom, top = 70, h - 40, 20
    def y(t): return bottom - (bottom - top) * (t - 10) / 50.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for t in (10, 20, 32, 40, 50, 60):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (left, y(t), w - 20, y(t), "#000" if t == 32 else "#ccc"))
        out.append('<text x="%d" y="%.1f" font-size="15" text-anchor="end">%d&#176;</text>' % (left - 8, y(t) + 5, t))
    out.append('<text x="%d" y="%.1f" font-size="14" font-style="italic">freezing</text>' % (w - 100, y(32) - 6))
    step = (w - left - 60) / 3.0
    for i, (d, hi, lo) in enumerate(days):
        cx = left + 40 + i * step + step / 2 - 40
        out.append('<rect x="%.1f" y="%.1f" width="60" height="%.1f" fill="#bbb" stroke="#000"/>' % (cx - 30, y(hi), y(lo) - y(hi)))
        out.append('<text x="%.1f" y="%.1f" font-size="16" text-anchor="middle">%d</text>' % (cx, y(hi) - 6, hi))
        out.append('<text x="%.1f" y="%.1f" font-size="16" text-anchor="middle">%d</text>' % (cx, y(lo) + 18, lo))
        out.append('<text x="%.1f" y="%d" font-size="17" text-anchor="middle">%s</text>' % (cx, h - 12, d))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "Today is the day we've been watching all week. Wind first, then a quick turn to snow tonight, then ice on Monday's roads. Then the cold settles in.",
 "stories": [
  {"id": "wx-sparks", "label": "Warning · NWS Reno via 2News, KOLO and search summaries",
   "headline": "Sparks: gusts to 65 this afternoon, a burst of snow tonight, and ice by midnight",
   "condensed": """**Today, Sunday: High Wind Warning.** Gusts to **65 mph in most valley spots**, **80 mph at times in Washoe Valley** and other wind-prone places, and **over 100 mph on the Sierra crest**, per 2News. The strongest gusts come **this afternoon into the evening.** I-580 through Washoe Valley will be dangerous this evening.

**A timing wrinkle:** 2News says the valley wind warning was **shortened to 4 a.m. to 7 p.m.**, because a new advisory now carries the wind wording overnight. One NWS page still shows the older end time of 4 a.m. Monday. Either way, the wind doesn't switch off at 7.

**Tonight: Winter Weather Advisory, 6 p.m. Sunday to 10 a.m. Monday.** Rain turns quickly to snow in the evening, with a **short, heavy burst and low visibility.** Totals are small: **up to an inch on valley floors, locally 2**, and **1 to 4 inches in the foothills above 5,000 feet**, Virginia City included. The snow level drops to about **4,500 feet by 11 p.m.**, and wet roads can **turn to ice by midnight.**

**Then it gets cold.** One commercial table has **57 today, 34 Monday, 32 Tuesday**, with lows of **23 and 17.** Treat those as rough.

**For you:** bins and decorations in before noon. Phones and battery banks charged. Be home before the evening burst. Monday, leave early and slow.""",
   "art": [(storm_timeline(), "Today and tonight at a glance, from the NWS Reno products as summarized by 2News and KOLO. Edges are approximate, and sources disagree on when the wind warning ends. Staff drawing."),
           (temp_chart(), "Highs and lows, Sunday to Tuesday, from one commercial forecast table (timeanddate.com). The heavy line is freezing. These are rough; the Weather Service's own numbers weren't readable this morning. Staff drawing.")],
   "table": [
     ["When", "What to expect", "Temp", "Notes"],
     ["Sun day", "HIGH WIND WARNING. Gusts 65 in town, 80 Washoe Valley", "upper 50s", "Outages possible"],
     ["Sun eve", "Rain turns to snow; brief heavy burst, low visibility", "falling fast", "Advisory from 6 p.m."],
     ["Sun night", "Up to 1 in. valley, 1-4 in. foothills; ice by midnight", "below freezing", "Snow level ~4,500 ft"],
     ["Mon", "Cold, light snow showers possible", "mid 30s", "Advisory ends 10 a.m."],
     ["Tue", "Cold; light snow possible late", "low 30s, low near 17", "Pipes: see Dec 19 Root Cellar"],
   ],
   "full": [
    ("Your day, hour by hour", """**Morning:** the calmest part of the day. Do the outdoor chores now: bins in, decorations down or tied, car out from under the big tree, gas in the tank if it's low.

**Noon to about 6 p.m.:** the strongest gusts. Stay off I-580 and US 395 north if you can. Indoors, charge everything. If you have a generator, set it up outside, well away from windows, before you need it.

**Evening:** the front passes. Rain becomes snow quickly, and the heavy burst cuts visibility. This is the time not to be driving.

**After midnight:** wet roads freeze. Drip faucets on outside walls if your house has had trouble before.

**Monday morning:** ice on the roads until the sun gets on them. Leave extra time, or start late if you can."""),

    ("Why the wind comes first and the snow comes fast", """This is the storm in the order we described yesterday, with one change: the cold front now looks sharper. Ahead of it, strong southwest flow pours over the Sierra and down into the valleys. That's the wind, and it's mild and mostly dry, because the mountains wring the moisture out on the way over.

When the front arrives this evening, the temperature drops quickly and whatever moisture survives the crossing falls as rain, then snow. A sharp front makes for a short, intense band: KOLO says the passes could see **2 to 3 inches an hour** at the peak, with whiteouts. In the valley the same band means a brief burst that can drop visibility suddenly. It won't last, but it's the worst moment to be on the freeway.

Behind the front the air is much colder, and wet pavement freezes. That's why the advisory runs until 10 a.m. Monday even though the snow itself is light."""),
    ("Why the forecasts disagree on the snow", """2News says up to an inch on valley floors. The NWS point forecast for Sparks, at least the version a search could read, said **under half an inch.** Both can be honest. A point forecast is a smoothed number for one small grid box. An advisory describes the zone, including the higher neighborhoods and the spots where the band stalls. For a short, heavy band like this, a few miles and a few hundred feet of elevation make the difference. Plan for the inch."""),
    ("The I-580 problem", """Washoe Valley is a wind tunnel: the Sierra rises steeply on one side and the valley floor funnels southwest flow along the freeway. Gusts there can run 15 mph or more above the Reno numbers, which is why the warning singles it out. Tall, light vehicles, trailers and box trucks are the ones that tip. Shop Talk today explains why a 65 mph gust pushes on a truck's side about two and a half times as hard as a 40 mph one, and the Root Cellar covers how to drive in it."""),
   ],
   "watch": "Whether NV Energy reports outages this afternoon; the evening snow band's timing; Monday morning school and road reports.",
   "sources": ["2News (KTVN), 'Sunday night and Monday morning will be slick in the valley' and Winter Weather Advisory page, Dec 19-20, 2026, via search summaries", "KOLO, Winter Weather Advisory and High Wind Advisory story, Dec 20, 2026, via search summary", "NWS Sparks point forecast pages, via search summaries (they disagree on the wind warning end time)", "timeanddate.com Reno 14-day table, via search summary (highs and lows)", "ByteWire News, cold front story, via search summary"]},

  {"id": "wx-tahoe", "label": "Warning · NWS Reno via search summaries",
   "headline": "The Sierra: up to 18 inches high up, snow at 2 to 3 inches an hour at the peak, gusts over 100 on the crest",
   "condensed": """The **Winter Storm Warning for the Greater Lake Tahoe Area** runs from this afternoon into Monday morning, with up to **18 inches** in the high country. KOLO says whiteouts are possible over the passes, with snowfall rates of **2 to 3 inches an hour** at the storm's peak, and 2News has crest gusts **above 100 mph.**

**If you have to cross Donner or Echo summit:** don't, today. Monday afternoon is the earliest sensible window, and expect chain controls and icy roads even then.""",
   "full": [],
   "sources": ["KOLO and 2News on the Sierra warning, Dec 20, 2026, via search summaries", "AOL/Weather coverage of the Tahoe Winter Storm Warning, via search summary"]},

  {"id": "wx-midwest", "label": "Forecast · FOX 2 St. Louis, FOX 32 Chicago, WGN via search summaries",
   "headline": "Waterloo and McHenry County: a warm Monday near 60, a rainy midweek front, then a cold, mostly dry Christmas",
   "condensed": """**Waterloo (St. Louis area):** the warm-up peaks now. Forecasts put **mid-50s today and around 60 Monday**, the solstice. A storm Tuesday night into Wednesday looks like **mostly rain** around St. Louis, with snow and some ice possible to the north and west. A strong cold front follows, and one earlier outlook had highs **near freezing by Christmas.** The Weather Service says it's too early for exact Christmas-week numbers. An earlier forecast called **Christmas Day dry.**

**McHenry County (Chicago area):** FOX 32 has **upper 50s Tuesday** with rain possible Tuesday and Wednesday, then **highs in the low 30s on Christmas Eve** and **mid-30s, mostly sunny, on Christmas.** WGN is colder, with highs **possibly in the 20s**, and another forecast has the teens at night with wind chills near single digits. A **white Christmas looks unlikely** in Chicago; McHenry County sits northwest of the city and can run a bit colder.

These come from city forecasts, not town-level ones.""",
   "full": [],
   "sources": ["FOX 2 St. Louis and First Alert 4 forecasts, Dec 16-19, 2026, via search summaries", "NWS St. Louis on Christmas-week uncertainty, via search summary", "FOX 32 Chicago, Dec 19, 2026; WGN Dec 17-18; Yahoo Weather Chicago, via search summaries"]},
 ]}
