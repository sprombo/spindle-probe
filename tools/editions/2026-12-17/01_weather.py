# Weather Desk, Thu Dec 17, 2026. NWS pages still unreachable from this run;
# sources are search-result summaries of NWS, KOLO and Chicago/St. Louis outlets.

def temp_chart(days, highs, lows, w=800, h=300):
    """Black-and-white high/low range chart, no fonts beyond Georgia."""
    lo, hi = 20, 65
    left, right, top, bot = 50, 20, 20, 50
    pw, ph = w - left - right, h - top - bot
    def y(t): return top + ph * (hi - t) / float(hi - lo)
    step = pw / float(len(days))
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for t in range(20, 66, 10):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#bbb" stroke-width="1"/>' % (left, y(t), w - right, y(t)))
        out.append('<text x="%d" y="%.1f" font-size="16" text-anchor="end">%d&#176;</text>' % (left - 8, y(t) + 5, t))
    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>' % (left, y(32), w - right, y(32)))
    out.append('<text x="%d" y="%.1f" font-size="15" text-anchor="start" font-style="italic">freezing</text>' % (left + 4, y(32) - 6))
    for i, d in enumerate(days):
        cx = left + step * (i + 0.5)
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#555"/>' % (cx - 16, y(highs[i]), 32, y(lows[i]) - y(highs[i])))
        out.append('<text x="%.1f" y="%.1f" font-size="17" text-anchor="middle" font-weight="bold">%d</text>' % (cx, y(highs[i]) - 6, highs[i]))
        out.append('<text x="%.1f" y="%.1f" font-size="17" text-anchor="middle">%d</text>' % (cx, y(lows[i]) + 19, lows[i]))
        out.append('<text x="%.1f" y="%d" font-size="17" text-anchor="middle">%s</text>' % (cx, h - 14, d))
    out.append('</svg>')
    return "".join(out)

SPARKS_CHART = temp_chart(["Thu", "Fri", "Sat", "Sun"],
                          [51, 55, 60, 58], [28, 33, 35, 33])

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "Good news for the forecast desk: a newer Weather Service number turned up this morning, the Reno point forecast with a High Wind Watch on it. I still can't open the Weather Service's pages directly, so it comes through search summaries, and I say which numbers are fresh and which are carried over.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS Reno via search summary; some numbers carried over",
   "headline": "Sparks: two more quiet days, a warm Saturday, then a High Wind Watch for Sunday and snow levels falling to the valley by Monday",
   "condensed": """**Thursday and Friday:** more of the same, sunny and still, highs in the low to mid 50s, frosty nights, hazy mornings under the inversion. **Saturday** is the warm, pleasant one, near 60.

**Sunday is the day to plan around.** The Weather Service has issued a **High Wind Watch from 4 a.m. Sunday to 4 a.m. Monday**. KOLO's Thursday forecast says very windy weather is likely Sunday with **damaging wind possible**. Sunday's high is near 58 with rain arriving mainly after 4 p.m., and the snow level starts high, about 6,600 feet.

**Sunday night into Monday the cold half arrives.** The Sparks point forecast issued Wednesday has rain before 10 p.m. Sunday, then rain and snow, with the snow level dropping from about 6,200 feet to about **4,700 feet after midnight**. Sparks sits near 4,400 feet, so that's close. KOLO says snow levels fall "back down to valley floors" in a cold storm through Monday. A slushy Monday morning in town is possible; an icy one on the passes is likely.

**For you:** do Saturday's outdoor chores on Saturday. Before Sunday morning, tie down or bring in anything light in the yard (trash cans, patio cushions, holiday decorations), and park away from big trees if you can. If you have a Monday drive over the Sierra, have a plan B.""",
   "art": [(SPARKS_CHART, "Sparks highs and lows, degrees Fahrenheit. Thursday through Saturday are Sunday's NWS point-forecast numbers (four days old); Sunday's high of 58 is from the newer NWS Reno forecast. The Sunday-night low of 33 is the staff's reading of 'rain and snow, snow level near 4,700 feet'; treat it as approximate.")],
   "table": [
     ["Day", "Sky", "High", "Low (that night)"],
     ["Thu", "Sunny, calm, hazy morning", "51", "28"],
     ["Fri", "Mostly sunny, warmer", "55", "33"],
     ["Sat", "Mostly sunny, warmest day", "near 60", "mid 30s"],
     ["Sun", "HIGH WIND WATCH. Windy, rain mainly after 4 p.m.", "near 58", "Rain, then rain and snow; snow level to ~4,700 ft"],
     ["Mon", "Cold; chance of snow, mountain snow", "cooler", "n/a"],
   ],
   "full": [
    ("What a High Wind Watch means", """The Weather Service has three levels for wind, and the wording matters. A **Wind Advisory** means gusts strong enough to be a nuisance. A **High Wind Watch** means conditions for a High Wind Warning are possible but not yet certain, usually issued a day or two out. A **High Wind Warning** means it's happening or about to. In Nevada, the warning criteria are, in round terms, sustained winds of 40 mph or more for an hour or gusts of 58 mph or more (that's the national standard; I couldn't read the Reno office's own text this morning to quote the exact numbers it expects).

The phrase to notice in KOLO's forecast is "damaging wind possible." That's the forecasters telling you this isn't just a breezy day. Damaging wind in the Truckee Meadows usually means downed tree limbs, blown-over fences, power outages and high-profile vehicle restrictions on US 395 and I-580 through Washoe Valley, which is one of the windiest stretches of highway in the country."""),
    ("Why the wind comes first and the cold comes last", """This is the classic shape of a strong Pacific trough arriving in the Great Basin, and it's worth knowing because it repeats every winter.

Ahead of the trough, the jet stream aloft dips south and the flow over the Sierra turns to the southwest and speeds up. That's what warms Saturday: air pulled up from the south, and air sinking down the lee side of the Sierra, which warms as it's compressed. The same strong flow aloft is what makes Sunday dangerous. When fast-moving air crosses the Sierra crest and the atmosphere above is stable, the flow can form standing waves that drive the strong winds aloft down to the ground on the east side. Those are the "downslope" winds that hit Washoe Valley, Carson City and the west side of Reno hardest.

Then the cold front itself passes. The wind usually shifts to the west or northwest, the temperature drops, and the snow level falls with it. That's why the forecast goes from a 58-degree Sunday afternoon with rain at 6,600 feet to snow down to about 4,700 feet a few hours after midnight. It's the same storm; you're just standing on two different sides of its front."""),
    ("How to read 'snow level 4,700 feet' in Sparks", """The snow level is the altitude where precipitation is mostly snow. It's not a hard line. A few hundred feet below it, you'll often get a wet mix. Sparks is around 4,400 feet, so a 4,700-foot snow level means the hills just east and north of town and the higher neighborhoods could turn white while the valley floor gets rain and slush.

The other variable is how much moisture is left when the cold air arrives. Cold storms often dry out quickly behind the front, so a low snow level doesn't guarantee much snow. I found no valley snow totals from an official source this morning, and one commercial site's three-and-three-quarter-inch precipitation figure for Monday looked like raw model output, so I've left it out."""),
   ],
   "watch": "Whether the watch is upgraded to a warning Saturday; Monday morning's snow level in the valley; chain controls on I-80 and US 50.",
   "sources": ["NWS point forecast for Reno, NV, with High Wind Watch Dec 20 4 a.m. to Dec 21 4 a.m., via search summary, read Dec 17, 2026", "NWS point forecast for Sparks, NV, issued Dec 16, 2026, via search summary", "KOLO, 'Thursday Web Weather,' Dec 17, 2026, via search summary", "NWS point forecast for Sparks, read Dec 13, 2026 (carried over for Thu-Sat numbers)"]},

  {"id": "wx-waterloo", "label": "Forecast · Local outlets via search summaries; partly stale",
   "headline": "Waterloo: a gray, damp Thursday, then a mild weekend into the 50s",
   "condensed": """The St. Louis forecasts I could find point the same way as Wednesday's: a **wet, chilly Thursday with a high in the low 40s**, then a warm-up that reaches **the 50s by Sunday**. One St. Louis station's ten-day outlook said exactly that, though its page may be an older snapshot, so treat the details loosely.

Wednesday night's light rain-and-snow chance was expected to leave little or nothing on the ground in the Metro East.

**For your folks:** Thursday morning is the one to be careful on steps and the driveway, if anything froze overnight. After that, a good weekend for a walk.""",
   "full": [
    ("Why the Midwest gets the warm-up and Nevada gets the wind", """The same big wave in the jet stream is behind both. When a deep trough digs into the West Coast, the atmosphere compensates with a ridge downstream, over the middle of the country. Ridges mean sinking air, sunshine and southerly winds, which is why St. Louis warms into the 50s this weekend while Nevada braces for wind and snow. Weather forecasters call the pattern "trough west, ridge east." When it flips, usually a few days later, the cold air comes east. If Monday turns cold in Sparks, watch for a cooldown in Illinois by the middle of next week."""),
   ],
   "sources": ["KSDK 10-day outlook, via search summary (page date uncertain)", "St. Louis forecasts as summarized in regional coverage, Dec 15-16, 2026, via search summaries"]},

  {"id": "wx-north", "label": "Forecast · Chicago outlets via search summaries, Dec 17",
   "headline": "McHenry County: an inch or two of snow this morning, heaviest west of Chicago, slick roads, then milder",
   "condensed": """A quick-moving snow system is crossing northern Illinois this morning. Chicago forecasters expect about **a coating to an inch in the city** and **roughly 1 to 2 inches west of Chicago**, where the heaviest totals are forecast. The Weather Service cautioned that isolated heavier bands could push some spots higher. The snow should **move out by early afternoon**.

**Thursday's high is near 36**, and the roads will be slick for the morning commute. After that, temperatures climb into the **40s by Sunday**.

**For your brother and sister-in-law:** McHenry County is on the west side of the metro, so it's in the 1-to-2-inch zone. Leave early, leave extra room, and the afternoon drive should be better than the morning one.""",
   "full": [
    ("Why 'heaviest west of the city'", """For a small system like this, the reason is usually geometry and timing, not the lake. The snow band arrives from the west, so the western suburbs get it first and longest while it's at full strength; by the time it reaches the lakefront it's weakening and moving out. Lake Michigan, a few degrees warmer than the air, can also nibble at the edge of the snow near the shore. Ten miles of distance can mean double the snow in a setup like this."""),
   ],
   "sources": ["Chicago Focal, 'Snow to slick Chicago-area roads Thursday morning, heaviest west of city,' Dec 17, 2026, citing NWS, via search summary", "FOX 32 Chicago and AccuWeather Chicago forecasts, via search summaries"]},

  {"id": "wx-national", "label": "National · Reported",
   "headline": "Elsewhere: the Sierra storm is the big one",
   "condensed": """The national weather story this week is the Pacific storm arriving in California and Nevada on Sunday, with wind first and mountain snow and low snow levels Sunday night into Monday. Chain controls and travel delays are likely across the Sierra on Monday. Ahead of it, a dry and mild weekend covers most of the middle of the country.""",
   "full": [],
   "sources": ["KOLO and NWS Reno via search summaries, Dec 16-17, 2026"]},
 ]}
