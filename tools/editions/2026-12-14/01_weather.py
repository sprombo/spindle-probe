# Weather Desk. NWS point forecasts read Dec 13, 2026, ~4 p.m. PST.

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

SPARKS_CHART = temp_chart(["Mon", "Tue", "Wed", "Thu", "Fri"],
                          [53, 55, 53, 51, 55], [29, 27, 29, 28, 33])

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "Forecasts are the National Weather Service's, read Sunday afternoon. I add the why, and what it means for your week.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · National Weather Service",
   "headline": "Sparks: a week of blue skies, cold mornings, and air that may go stale",
   "condensed": """Sunny and calm every day through Friday, highs 51 to 55, lows 27 to 29. Saturday warms toward 60. A slight chance of rain and snow arrives Saturday night, and Sunday brings a chance of rain with the snow level near 6,000 feet and a breeze.

**The catch:** calm, clear, cold weather is exactly the recipe for valley inversions. NWS Reno warned on Thursday of "hazy mornings and poorer air quality in valleys" this week.

**Monday morning update:** NWS Reno's newest discussion, issued today, makes Saturday the warmest day, near 60 in the western Nevada valleys, then brings wind Sunday ahead of a Pacific storm, with a 40 to 60 percent chance of valley rain and Sierra snow late in the weekend. That's a firmer storm signal than last week's. It also repeats the warning about inversions and hazy air.

**For you:** scrape the windshield before work most mornings. If the valley looks brown by Wednesday, that's the inversion; it's a good week for indoor workouts.""",
   "art": [(SPARKS_CHART, "Sparks highs and lows this week, degrees Fahrenheit, from the NWS point forecast. Monday through Thursday nights dip below the dashed freezing line. The forecast doesn't give weekend lows yet.")],
   "table": [
     ["Day", "Sky", "High", "Low (that night)"],
     ["Mon", "Sunny, calm", "53", "29"],
     ["Tue", "Sunny, calm", "55", "27"],
     ["Wed", "Sunny, calm", "53", "29, partly cloudy"],
     ["Thu", "Mostly sunny", "51", "28, partly cloudy"],
     ["Fri", "Mostly sunny", "55", "33, mostly cloudy"],
     ["Sat", "Mostly sunny", "60", "Slight chance rain and snow"],
     ["Sun", "Chance of rain, breezy, snow level about 6,000 ft", "55", "n/a"],
   ],
   "full": [
    ("Monday morning update", """This edition's computer couldn't open the Weather Service's own pages this morning, so the update comes from search results that quote the Reno office's discussion issued Monday, December 14. Its main points: dry and mild all week, 5 to 10 degrees above mid-December averages; valley inversions and light winds that "could create hazy conditions and air quality concerns"; Saturday near 60; then increasing wind Sunday ahead of a Pacific storm, with a 40 to 60 percent chance of valley rain and Sierra snow late in the weekend. The table above is still Sunday afternoon's point forecast; the storm odds are the part that changed."""),
    ("Right now (Sunday afternoon)", """At 4:23 p.m. Sunday the Reno-area station read 36 degrees with 48% humidity, a dewpoint of 18 and dead-calm wind. The barometer sat at 30.3 inches, which is high: a big dome of air is parked over the Great Basin, and that dome is what keeps the storms away."""),
    ("Why the air may turn hazy", """When the sky is clear and the wind is calm, the ground radiates its heat to space all night. The air touching the ground gets colder than the air a few hundred feet up. Cold air is dense, so it pools in the Truckee Meadows like water in a bowl, with a lid of warmer air on top. That's an inversion.

Normally, air warmed near the ground rises and carries car exhaust and wood smoke away. Under an inversion, the rising stops at the lid. Everything we emit stays in the bowl, a little more each day, until a storm or strong wind stirs it out. Thursday's forecast discussion from NWS Reno said this week's warming trend would bring "inversions" with "hazy mornings and poorer air quality in valleys." The mountains will feel warmer than the valley floor some afternoons. Today's Shop Talk has a longer look at the physics.

Washoe County's Air Quality Management Division posts burn codes in winter. On a red day, wood burning is restricted. If you see brown haze over the valley in the morning, that's your cue to check."""),
    ("The weekend system", """The first chance of precipitation in the Sparks forecast is a slight chance of rain and snow Saturday night, with "the snow level dropping overnight," then a chance of rain Sunday with the snow level near 6,000 feet. Sparks sits around 4,400 feet, so as written that's rain for you and snow for the Sierra. NWS Reno said on Thursday that confidence in later-week storm chances was low, so treat Sunday as a maybe until the forecast firms up later this week."""),
   ],
   "watch": "Wednesday's forecast discussion, for whether the weekend storm is gaining confidence, and the Washoe County burn code each morning.",
   "sources": ["NWS point forecast for Sparks, NV, read Dec 13, 2026, ~4:30 p.m. PST", "NWS Reno Area Forecast Discussion, Dec 14, 2026, as quoted in web search results (the NWS page itself was unreachable)", "NWS Reno Area Forecast Discussion, issued 12:58 p.m. PST Dec 10, 2026"]},

  {"id": "wx-waterloo", "label": "Forecast · Advisory in effect",
   "headline": "Waterloo wakes up to snow: an advisory until 6 p.m. Monday",
   "condensed": """A **Winter Weather Advisory** covers the Waterloo area from midnight to 6 p.m. Monday. Rain turns to snow overnight, then 1 to 3 inches falls Monday, mostly before 5 p.m. High 35.

Then it turns sharply colder: 18 degrees Tuesday night under clear skies. The rest of the week is mostly sunny, warming to 52 by next Sunday.

**Monday morning update:** NWS St. Louis reissued the advisory at 2:03 a.m.; it still runs until 6 p.m. Snow was falling across the St. Louis area by morning, with roads wet at first and then turning slushy, FOX 2 reported. First Alert 4 counted more than 150 schools and organizations in the region closed, delayed or switched to e-learning. Forecasts range from 1 to 3 inches with locally more, mainly south of I-44; one outlet quoted the Weather Service at half an inch to 2 inches for the metro.

**For your folks:** a slow Monday morning is the safe Monday morning. Tuesday night is a good night to make sure the outdoor faucets are covered.""",
   "full": [
    ("The forecast", """Sunday evening at St. Louis Downtown Airport it was 44 and overcast with a northeast wind. Overnight: rain early, then likely snow, possibly mixed with rain, low 33, with less than half an inch possible before dawn. Monday: snow, mostly before 5 p.m., high 35, 1 to 3 inches of new snow. Monday night: a 30% chance of early snow, then clearing, low 23.

Tuesday: sunny, high 34. Tuesday night: clear, low 18. Wednesday: sunny, 40, then a 40% chance of rain and snow after midnight. Thursday through Saturday: mostly sunny, highs 38 to 46. Sunday: sunny and 52."""),
    ("Why the snow is heavy and wet", """Temperatures hovering right around 32 make wet, dense snow. Wet snow weighs several times more per inch than the fluffy kind, which makes it harder to shovel and harder on tree limbs. Waterloo already did a limb pickup after a storm two weeks ago. Lifting with the legs, small scoops and frequent breaks matter more than usual with this kind of snow, especially for older shovelers."""),
   ],
   "sources": ["NWS point forecast for Waterloo, IL, read Dec 13, 2026, ~6 p.m. CST", "NWS St. Louis Winter Weather Advisory reissued 2:03 a.m. CST Dec 14, 2026 (via ABC17)", "FOX 2 St. Louis and First Alert 4 (KMOV), Dec 14, 2026 morning reports, via web search", "Spectrum News St. Louis, Dec 11, 2026; The Telegraph (Alton), Dec 13, 2026", "City of Waterloo news page (Nov 30 limb pickup notice)"]},

  {"id": "wx-north", "label": "Forecast",
   "headline": "McHenry County: gray Monday, then the coldest stretch so far",
   "condensed": """Woodstock is cloudy Monday with a high near 37, then sunny and cold: Tuesday's high is just 30 and Tuesday night drops to 16. A 30% chance of snow arrives late Wednesday night into Thursday morning. Highs stay in the 30s all week, reaching 43 by Sunday. No watches or warnings.""",
   "full": [
    ("The forecast", """Sunday evening at DeKalb's airport it was 29 with a wind chill of 23. Monday: cloudy, high near 37, light north-northeast wind. Monday night: gradual clearing, 24. Tuesday: mostly sunny but only 30, with a west-northwest wind of 5 to 10 mph. Tuesday night: 16. Wednesday: sunny, 33, then a 30% chance of snow after midnight. Thursday: a chance of snow before noon, then partly sunny, 34. Friday 32, Saturday 37, Sunday 43."""),
   ],
   "sources": ["NWS point forecast for Woodstock, IL, read Dec 13, 2026, ~6:35 p.m. CST"]},

  {"id": "wx-nation", "label": "National · NWS",
   "headline": "Elsewhere: floods in the Southeast, snow in the northern Rockies, and a lake in Death Valley",
   "condensed": """The National Weather Service's top national headline Sunday was heavy rain and possible flash flooding across the Southeast and northern Florida through Monday, with Flood Watches in effect. Light to moderate snow continues in the northern Rockies through Monday.

And the strangest weather story of the month: the Dec. 1 to 2 storm dropped 1.73 inches of rain on Death Valley, refilling the ancient Lake Manly on the floor of Badwater Basin. Good News has the details.""",
   "full": [],
   "sources": ["NWS national hazards banner, read Dec 13, 2026", "National Park Service, Death Valley news release, Dec 9, 2026"]},
 ]}
