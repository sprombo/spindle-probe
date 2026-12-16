# Weather Desk, Wed Dec 16, 2026. NWS pages unreachable from this run again;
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

SPARKS_CHART = temp_chart(["Wed", "Thu", "Fri", "Sat"],
                          [53, 51, 55, 60], [29, 28, 33, 35])

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "Same confession as yesterday: this computer still can't open the Weather Service's own pages, so I'm working from Sunday's NWS point forecasts plus newer reports read through search summaries. The shape of the week is solid. The exact degrees are three days old, and I mark them that way.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS numbers 3 days old, newer reports agree",
   "headline": "Sparks: three more hazy, still days, a warm Saturday near 60, then the storm door opens Sunday night",
   "condensed": """Today looks like yesterday: sunny, calm, a high in the low 50s and a frosty night in the upper 20s. Thursday is the same. **Friday and Saturday warm up**, and Saturday is the day to be outside, near 60.

**The air is still the weak spot.** High pressure is holding the inversion lid on the Truckee Meadows through the work week. KOLO's forecasters described it as quiet and stagnant, with morning air-quality trouble and pleasant afternoons. Check the burn code before you light a fire.

**The change:** Sacramento's KCRA, writing Tuesday evening, said a storm will bring some disruptive snow to the Sierra **Sunday night into Monday**, dry through Sunday daylight, with **up to a foot at the Tahoe-area summits** and chain controls likely Monday. In town that probably means rain and wind, not snow, but nobody has published a Reno snow level for this one yet.

**For you:** a good weekend for outdoor work on Saturday. If you have a Monday morning drive over the hill, plan around it now.""",
   "art": [(SPARKS_CHART, "Sparks highs and lows, degrees Fahrenheit, from Sunday's NWS point forecast (the newest point forecast this desk could read). Saturday's low is the staff's reading of 'mid 30s, slight chance of rain and snow'; treat it as approximate.")],
   "table": [
     ["Day", "Sky", "High", "Low (that night)"],
     ["Wed", "Sunny, calm, hazy morning", "53", "29"],
     ["Thu", "Mostly sunny", "51", "28"],
     ["Fri", "Mostly sunny, warmer", "55", "33, clouds arriving"],
     ["Sat", "Mostly sunny, warmest day", "near 60", "mid 30s"],
     ["Sun", "Breezy, dry by day; rain and Sierra snow after sunset", "50s", "Rain likely overnight"],
     ["Mon", "Showers in town, heavy mountain snow early", "cooler", "n/a"],
   ],
   "full": [
    ("What changed since yesterday's paper", """Yesterday I wrote that the NWS Reno discussion gave a 40 to 60 percent chance of valley rain and Sierra snow "late in the weekend." The newer reports narrow the timing: KOLO's forecast says showers move in late Sunday, and KCRA's Tuesday-evening forecast for the Tahoe side says the daylight hours on Sunday stay dry, with rain and snow beginning after sunset and the steadiest snow early Monday morning.

Last week the forecasters weren't sure this storm would reach us at all. One Saturday update aimed it at the Pacific Northwest. It now looks like it'll clip the central Sierra. That's how a forecast six days out is supposed to behave: wide at first, narrowing as the computer models agree."""),
    ("Why the warm-up comes before the storm", """It's a pattern you can almost set your watch by in the Great Basin. Ahead of a Pacific trough, the wind aloft turns to come from the southwest, which pulls warmer air up from the south. That's Saturday's 60. The same southwest flow tends to mix the valley out by Saturday afternoon, ending the inversion, so the haze should lift a day before the rain arrives.

Then the trough itself swings through: colder air, falling snow levels, and wind. On Sunday afternoon you may notice the Sierra crest grow a cap of cloud, a lenticular or a wall of "foehn" clouds hanging over the ridge. That's the wind hitting the mountains hard enough to make standing waves in the air. It's the most reliable free storm warning in Nevada."""),
    ("Reading 'up to a foot at the summits'", """"Up to a foot" is a top-of-range number for the highest passes. Donner Summit sits at about 7,000 feet, Mount Rose at about 8,900. Sparks is around 4,400 feet. Every thousand feet of elevation changes the outcome a lot in a marginal storm, so the same system can bury the passes and give the valley a wet Monday commute. If you need to cross the Sierra Monday, look for Caltrans and NDOT chain controls before you leave."""),
   ],
   "watch": "Thursday's NWS Reno discussion for the snow level and timing; the daily burn code until the inversion breaks.",
   "sources": ["NWS point forecast for Sparks, NV, read Dec 13, 2026 (carried over, 3 days old)", "KOLO weather forecast pages, Dec 12-14, 2026, via search summaries", "KCRA, 'NorCal forecast,' Dec 15, 2026 evening, via search summary", "South Tahoe Now, Dec 13, 2026, citing NWS Reno, via search summary", "NWS Reno Area Forecast Discussion, Dec 12, 2026, via search summary"]},

  {"id": "wx-waterloo", "label": "Forecast · NWS St. Louis, via search summaries",
   "headline": "Waterloo: after two hard freezes, a little rain and snow tonight, then a slow warm-up to 51 by Sunday",
   "condensed": """Monday's snow mostly melted on contact in the St. Louis area, leaving a dusting on the grass; Tuesday night was the coldest of the week, near 18 to 19 degrees.

**Today:** milder, near 40. **Tonight into Thursday morning:** a 40 percent chance of light rain and snow, with **little or no accumulation** expected, heaviest in northeast Missouri rather than the Metro East.

**Then a gentle climb:** about 38 Friday, 44 Saturday and **51 Sunday**. One St. Louis forecaster said the rest of the week looks dry apart from tonight's system.

**For your folks:** if anything falls tonight, it'll land on cold pavement. Thursday morning's steps and driveway are worth a look before the first walk to the mailbox.""",
   "full": [
    ("Why 'little accumulation' still deserves respect", """A tenth of an inch of snow is nothing to shovel, but it's enough to cover a thin glaze of ice. After two nights in the teens, the ground and the concrete are cold all the way down. Light snow or drizzle that falls tonight won't melt off from below the way it would in November. Walk like a penguin: short steps, weight over the front foot, hands out of pockets."""),
   ],
   "sources": ["NWS St. Louis forecast as summarized in regional coverage, Dec 14-15, 2026, via search summaries", "St. Louis Post-Dispatch and First Alert 4, Dec 14, 2026, via search summaries", "Nacionale, 'Will it snow again in Missouri this week?', via search summary"]},

  {"id": "wx-north", "label": "Forecast · NWS numbers 3 days old",
   "headline": "McHenry County: a sunny, cold Wednesday and a chance of snow overnight",
   "condensed": """Sunday's NWS forecast for Woodstock called for **today sunny and about 33**, then a **30 percent chance of snow after midnight** into Thursday morning. Highs stay in the 30s through the week and reach the low 40s by Sunday. I found no newer official numbers this morning; an older commercial outlook showed snow Thursday too, which at least points the same way.

**For your brother and sister-in-law:** if it snows, it'll be light and fluffy at these temperatures, the easy kind to push. Thursday's commute is the one to watch.""",
   "full": [
    ("Why cold snow is light snow", """Snow that forms in air well below freezing grows as delicate, branching crystals that trap a lot of air; it can be 15 or 20 inches of snow for every inch of melted water. Near 32 degrees, the flakes partly melt and stick together into heavy, wet clumps closer to 8 or 10 to 1. Same weight of water, very different shovel. That's why a lake-effect-free, mid-20s snow in northern Illinois is a broom job and a 33-degree snow in St. Louis is a back job."""),
   ],
   "sources": ["NWS point forecast for Woodstock, IL, read Dec 13, 2026 (carried over)", "AccuWeather Woodstock 10-day outlook, snapshot from about Dec 9-10, 2026, via search summary (stale; mentioned only for direction)"]},

  {"id": "wx-national", "label": "National · Reported",
   "headline": "Elsewhere: valley fog in California, a Sierra storm for Monday",
   "condensed": """The one weather story with national reach this week is the Pacific storm arriving Sunday night. Sacramento forecasters expect only a little rain in the Central Valley but disruptive mountain snow, with chain controls and long delays likely Monday on the Tahoe routes. Before then, California's Central Valley is back under morning tule fog, the same high-pressure pattern that's holding the haze over Sparks.""",
   "full": [],
   "sources": ["KCRA, Dec 15, 2026, via search summary"]},
 ]}
