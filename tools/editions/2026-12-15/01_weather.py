# Weather Desk, Tue Dec 15, 2026. The NWS site was unreachable from this run;
# sources are search-result summaries, labeled as such.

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

SPARKS_CHART = temp_chart(["Tue", "Wed", "Thu", "Fri"],
                          [55, 53, 51, 55], [27, 29, 28, 33])

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "A confession first: this morning's computer couldn't open the Weather Service's pages, so the numbers below come from Sunday's NWS point forecasts plus Monday's newer reports, read through search summaries. Where a number is older than a day, I say so.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS, partly a day old",
   "headline": "Sparks: the lid is on the valley. Sunny, mild, a little hazy, and a weekend storm still on the map",
   "condensed": """Another sunny, calm day, high near 55, low tonight near 27 to 29. The rest of the week runs the same: highs 51 to 55, frosty mornings, light wind. Saturday is the warm day, near 60.

**The catch is the air.** A local report Monday said the high-pressure dome has set up an inversion over the Truckee Meadows, trapping cold air and pollutants near the ground, and that the Washoe County Health District has posted a burn code. If the valley looks brown in the morning, that's why.

**The weekend:** NWS Reno's discussion issued Monday kept a 40 to 60 percent chance of valley rain and Sierra snow late in the weekend, with wind picking up Sunday ahead of a Pacific storm.

**For you:** scrape the windshield, check the burn code before lighting a fire, and expect a breezy Sunday.""",
   "art": [(SPARKS_CHART, "Sparks highs and lows, degrees Fahrenheit, from Sunday's NWS point forecast (the newest one this desk could read). Every night stays below the dashed freezing line except Friday.")],
   "table": [
     ["Day", "Sky", "High", "Low (that night)"],
     ["Tue", "Sunny, calm", "55", "27"],
     ["Wed", "Sunny, calm", "53", "29"],
     ["Thu", "Mostly sunny", "51", "28"],
     ["Fri", "Mostly sunny", "55", "33, mostly cloudy"],
     ["Sat", "Mostly sunny, warmest day", "near 60", "Slight chance of rain and snow"],
     ["Sun", "Windy, 40-60% chance of valley rain and Sierra snow late", "mid 50s", "n/a"],
   ],
   "full": [
    ("Where these numbers come from", """The table is the National Weather Service's point forecast for Sparks as of Sunday afternoon. Monday's sources, read as search summaries, agree with it: one weather site listed Tuesday at about 55 with mainly sunny skies and a low near 29, and the Reno forecast office's Monday discussion described the week as dry and 5 to 10 degrees above mid-December averages, with Saturday the warmest day. None of them changed the shape of the week. I'll re-read the forecast office directly the first morning this computer is allowed to reach it."""),
    ("Why an inversion makes the valley feel stuffy", """Yesterday's paper explained the physics: on clear, calm nights the ground radiates heat to space, the air touching it gets colder than the air above, and dense cold air pools in the Truckee Meadows under a lid of warmer air. Smoke and exhaust can't rise through the lid, so they collect, a little more each day.

One detail worth adding: this is why the thermometer on Geiger Grade or at a Tahoe beach can read warmer than downtown Sparks on an inversion afternoon, which feels backwards until you picture the bowl. It's also why a single breezy afternoon can clear a week of haze. The air isn't cleaned; it's swapped. Sunday's wind is the swap."""),
    ("The burn code, explained", """In winter the Washoe County Health District's Air Quality Management Division posts a daily wood-burning code. Green means burning is fine. Yellow asks people to burn only if they must. Red restricts wood stoves and fireplaces that aren't certified clean-burning, because wood smoke is one of the biggest sources of fine particles in the valley on still days. The code changes with the forecast, so it's a day-by-day check, not a weekly one."""),
    ("The weekend storm", """Monday's NWS Reno discussion, as quoted in search results, kept a 40 to 60 percent chance of valley rain and Sierra snow late in the weekend, with increasing wind on Sunday ahead of it. Sparks sits around 4,400 feet; Sunday's forecast snow level near 6,000 feet means rain in town, snow at Tahoe. A 40 to 60 percent chance five or six days out is a signal, not a promise. If it holds through Thursday's discussion, it's real."""),
   ],
   "watch": "Thursday's NWS Reno discussion for the weekend storm, and the daily burn code.",
   "sources": ["NWS point forecast for Sparks, NV, read Dec 13, 2026, ~4:30 p.m. PST", "NWS Reno Area Forecast Discussion, Dec 14, 2026, as quoted in web search results (the NWS page itself was unreachable)", "Hyperlocal Loop, 'Inversions Bring Hazy Skies and Burn Restrictions Across Reno Valley,' Dec 14, 2026, via search summary", "Weather Underground Reno page, via search summary, Dec 15, 2026", "South Tahoe Now, Dec 13, 2026"]},

  {"id": "wx-waterloo", "label": "Forecast · NWS, a day old",
   "headline": "Waterloo: the snow is down, and the cold is coming in behind it",
   "condensed": """Monday's snow came through as forecast. The largest report near the area that I could find was **3 inches, 2 miles northwest of Belleville**, logged Monday afternoon. Other totals around the metro were lower, an inch or two in many places.

**Today:** sunny and cold, high about 34. **Tonight is the coldest night of the week, about 18 degrees**, clear and still. Whatever melted on the driveway yesterday afternoon will be ice this morning and again tonight.

Wednesday warms to about 40, then a 40 percent chance of rain and snow after midnight. Thursday through Saturday are mostly sunny in the upper 30s to mid 40s, and Sunday reaches about 52.

**For your folks:** salt or sand the steps this morning. Tonight is the night to make sure outdoor faucets are covered and the garage door stays shut.""",
   "full": [
    ("Why the morning after is worse than the storm", """Snow that falls at 32 degrees partly melts on pavement that's still a little warm from the ground. Then the sky clears, the sun sets, and the surface radiates heat away under a clear sky. The meltwater freezes into a thin, smooth glaze that looks like wet pavement. That's black ice, and it's at its worst at sunrise the day after a wet snow, in shaded spots and on steps. Sand gives grip immediately; rock salt works only while the surface is above roughly 15 to 20 degrees, which is why it may struggle tonight."""),
    ("The snow totals, and how sure I am", """The 3-inch Belleville report comes from a snowfall tracking site that compiles spotter reports; it lists the report time as Monday afternoon. Two other snow sites gave conflicting metro numbers (0.8 and 2.9 inches) for overlapping windows, so I'm not giving a single St. Louis total. The Weather Service's daily climate report will have the official number."""),
   ],
   "sources": ["NWS point forecast for Waterloo, IL, read Dec 13, 2026, ~6 p.m. CST", "snowfalltotal.com St. Louis page snapshot, Dec 15, 2026, 11:25 UTC, via search summary", "precip.ai St. Louis snow pages, via search summary (conflicting)", "Spectrum News St. Louis, Dec 11, 2026"]},

  {"id": "wx-north", "label": "Forecast · NWS, a day old",
   "headline": "McHenry County: the coldest day of the season so far",
   "condensed": """Woodstock's Sunday forecast called for today to be **mostly sunny but only about 30**, with a west-northwest breeze of 5 to 10 mph, and **tonight near 16**. Wednesday is sunny and 33, then a 30 percent chance of snow after midnight into Thursday morning. Highs stay in the 30s, reaching the low 40s by Sunday. No watches or warnings were posted as of Sunday evening.

**For your brother and sister-in-law:** a 16-degree night is fine for a house with heat. It's hard on car batteries. A battery that was weak in October tends to announce it on mornings like Wednesday's.""",
   "full": [
    ("Why cold kills car batteries", """A lead-acid battery makes current through a chemical reaction, and like most reactions it slows down in the cold. At 0 degrees Fahrenheit a battery can deliver only a fraction of its warm-weather cranking current, while the engine oil is thicker and harder to turn over. The battery that barely started the car in fall can't do it on a cold morning. If the starter sounds slow, that's the warning; a parts store will test a battery for free."""),
   ],
   "sources": ["NWS point forecast for Woodstock, IL, read Dec 13, 2026, ~6:35 p.m. CST"]},
 ]}
