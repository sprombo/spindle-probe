# Weather Desk, Sat Dec 26, 2026. NWS pages unreachable directly from this run;
# sources are search-result summaries of NWS products and local outlets.

def day_plan(w=820, h=300):
    """Snow level through Saturday against the height of the valley floor."""
    lo, hi = 4000.0, 7600.0
    top, bot = 40, 230
    Y = lambda ft: bot - (bot - top) * (ft - lo) / (hi - lo)
    X = lambda hr: 90 + (hr - 4) * 38.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="90" y="%.1f" width="684" height="%.1f" fill="#ccc"/>' % (Y(4400), bot - Y(4400)))
    out.append('<text x="764" y="%.1f" font-size="17" text-anchor="end">Sparks sits here, about 4,400 ft</text>' % (Y(4400) + 16))
    y7 = Y(7240)
    out.append('<line x1="90" y1="%.1f" x2="774" y2="%.1f" stroke="#000" stroke-width="2" stroke-dasharray="4,5"/>' % (y7, y7))
    out.append('<text x="764" y="%.1f" font-size="17" text-anchor="end">Donner Summit, about 7,200 ft: snow all day</text>' % (y7 - 8))
    pts = " ".join("%.1f,%.1f" % (X(a), Y(b)) for a, b in ((4, 4700), (9, 4800), (13, 6100), (16, 6000), (19, 4900), (22, 4500)))
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="4"/>' % pts)
    out.append('<text x="%.1f" y="%.1f" font-size="17" text-anchor="middle">snow level peaks near 6,100 ft</text>' % (X(14), Y(6100) - 12))
    out.append('<line x1="90" y1="%d" x2="774" y2="%d" stroke="#000" stroke-width="2"/>' % (bot, bot))
    for hr, t in ((4, "4 am"), (8, "8 am"), (13, "1 pm"), (16, "4 pm"), (19, "7 pm"), (22, "10 pm")):
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#000" stroke-width="2"/><text x="%.1f" y="%d" font-size="17" text-anchor="middle">%s</text>' % (X(hr), bot, X(hr), bot + 7, X(hr), bot + 26, t))
    out.append('<text x="410" y="288" font-size="16" font-style="italic" text-anchor="middle">Below the thick line it rains. Above it, it snows.</text></svg>')
    return "".join(out)

def slab(w=820, h=300):
    """Wind-loaded slab on a weak layer."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<polygon points="30,280 30,150 300,60 760,280" fill="#bbb" stroke="#000" stroke-width="2"/>')
    out.append('<polygon points="300,60 340,50 480,117 760,252 760,280" fill="#fff" stroke="#000" stroke-width="3"/>')
    out.append('<line x1="306" y1="63" x2="758" y2="279" stroke="#000" stroke-width="5" stroke-dasharray="3,5"/>')
    for y in (28, 52, 76):
        out.append('<path d="M60 %d H230 m-14 -7 l14 7 l-14 7" fill="none" stroke="#000" stroke-width="3"/>' % y)
    out.append('<text x="60" y="112" font-size="18">wind</text>')
    out.append('<text x="480" y="66" font-size="18">fresh slab, packed by wind</text><line x1="475" y1="70" x2="445" y2="98" stroke="#000" stroke-width="2"/>')
    out.append('<text x="560" y="118" font-size="18">weak layer underneath</text><line x1="600" y1="126" x2="575" y2="190" stroke="#000" stroke-width="2"/>')
    out.append('<text x="150" y="215" font-size="18">old snow and mountain</text></svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "The second storm didn't get lost on the way. It's here, it's in a hurry, and it should be gone by bedtime.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS Reno (Dec 25), 2News, Weatherboy, via search summaries",
   "headline": "Sparks: rain with snow around the edges, 47 degrees and gusts to 40. Over the hill, stay home until tomorrow",
   "condensed": """**Today in the valley:** rain and snow until about **1 p.m.**, plain rain until about **4**, then a mix again until around **7**. High near **47**. The Weather Service's airport forecast expects **little or no snow to stick** down here.

**The wind is the valley's real weather.** South at 15 to 25 mph with gusts to about **40** at the airport. Channel 2 has nearer **50** in places and **60** in the windy spots, Washoe Valley above all. If yesterday's boxes are in the recycling bin, put something heavy on them.

**Tonight:** clearing and sharply colder, down to about **18**. Everything that's wet at supper will be ice at breakfast.

**Tahoe and the passes:** a **Winter Storm Warning runs from 4 a.m. to 10 p.m. today**. Totals differ by who's counting. Most fall between **8 and 20 inches** up high, and as much as **2 feet** near the crest between Yuba and Donner passes. Ridgetop gusts could top **100 mph**. The Weather Service expects **high avalanche danger** in the backcountry through tonight.

**So:** don't cross today. Caltrans is pointing people to **Sunday through early Monday**. I-80 was open without chain controls at 10:20 last night, but that was before the storm.

**And then?** The Weather Service says the **strongest storm of the series** is lining up for next week.""",
   "art": [(day_plan(), "Why the same storm rains on us, then snows on us, then freezes us. The numbers at 4 a.m. and the peak are from the Weather Service; the shape between them is the staff's sketch.")],
   "table": [
     ["When", "Sparks", "Tahoe and the passes"],
     ["Sat 26", "Rain and snow, then rain, then a mix; 47; gusts to 40 or more", "Heavy snow, ridgetop gusts possibly over 100; don't"],
     ["Sat night", "Clearing, about 18; black ice", "Warning ends about 10 p.m."],
     ["Sun 27", "Mostly sunny, 41", "The travel window opens; plows working"],
     ["Mon 28", "30 percent chance of snow after 10 a.m., mixing with rain; 44", "Window closes, probably early"],
     ["Tue to New Year's", "Unsettled; watch for a bigger storm", "The big one of the set, by the Weather Service's account"],
   ],
   "full": [
    ("The ice you'll meet tomorrow morning", """Today's trick isn't the snow. It's the order of things. The ground gets soaked at 47 degrees, the sky clears after dinner, and the temperature falls by nearly **thirty degrees** before dawn.

A clear night is what does it. Clouds act like a lid and send heat back down. Take the lid off and the pavement radiates its warmth straight to space, so the **road can be colder than the air** just above it. Your car's thermometer reads the air. It may say 34 while the bridge you're on is already glazed.

Bridges and ramps go first, since they lose heat from both sides. Then the shady side of a building, then the spot where a neighbor's downspout crosses the walk. A handful of grit by the front step tonight is worth a bagful tomorrow. If the pavement ahead looks wet and the tires have gone **quiet**, that's not water."""),
    ("Why wind makes avalanches", """You'd think avalanches come from snow falling. Mostly they come from snow being **moved**.

A strong wind scours the side of the ridge that faces it and drops the load just over the top, where the air goes slack. A sheltered slope can collect snow several times faster than the sky is delivering it. And the trip changes the snow. Flakes get smashed into tiny grains that pack like flour, so what lands is a stiff **slab**. It feels wonderfully solid underfoot.

Underneath is whatever was on top yesterday. If that was a crust, or a layer of loose, sugary crystals, the slab isn't attached to anything much. Then one skier puts weight on it, the weak layer **collapses**, and the collapse runs sideways under the slab faster than anyone can ski. The whole slope lets go at once, usually with the skier in the middle of it.

It takes a slope of roughly 30 to 45 degrees, which is exactly the slope that's fun. So the advice for today is dull and complete: stay off steep ground, and out from **under** it as well."""),
   ],
   "watch": "The first firm numbers on next week's storm. They usually sharpen up two or three days out.",
   "sources": ["NWS Reno Winter Storm Warning issued Dec 25, 2026, and point forecasts for Reno-Tahoe airport and Sparks, via search summaries; the snapshots differ by a degree or so and their times weren't always clear", "2News (KTVN), Weatherboy, CBS Sacramento, Dec 25-26, 2026, via search summaries; snowfall estimates range from 3 to 10 inches at lake level up to 2 feet at the crest", "I80pass.com, relaying Caltrans at 10:20 p.m. Dec 25, via search summary; another site reported controls earlier Friday", "Black ice and slab avalanches: general meteorology and snow science (staff)"]},

  {"id": "wx-slab", "label": "Drawing · Staff",
   "headline": "One picture of a wind slab, for anyone with skis and a free afternoon",
   "condensed": """The stiff white wedge looks like the safest thing on the hill. It's resting on the dotted line, and the dotted line isn't holding on to anything.

If you do go into the mountains this week, the **Sierra Avalanche Center** posts a free forecast every morning. Read it the way a pilot reads the weather, before leaving the house and while it's still easy to change your mind.""",
   "art": [(slab(), "Wind strips one side of a ridge and loads the other. Staff drawing, not to scale.")],
   "full": [],
   "sources": ["Staff drawing; standard avalanche education"]},

  {"id": "wx-midwest", "label": "Forecast · First Alert 4, KSDK, NWS Chicago, ABC7, via search summaries",
   "headline": "Waterloo: low 50s and mostly dry until evening. McHenry County: gray, low 40s, with a question mark overnight",
   "condensed": """**Waterloo and St. Louis, today:** mostly cloudy and mild, with a high around **53**. A cold front comes through this evening with **scattered showers**. One forecast gives them a 30 percent chance and another doesn't bother.

**Sunday:** drier, mostly sunny and a bit cooler, about **47**.

**McHenry County, today:** cloudy. Chicago's forecasts say **42 to 44**, and Woodstock usually runs a degree or two under the city. I couldn't find a fresh one for Woodstock itself.

**Tonight:** a chance of rain and snow before about 9, then a chance of plain snow. Nobody's promising more than a little.

**Sunday:** here the forecasters disagree. The Weather Service has sun and about **42**. Channel 7 has light snow in the morning and **41**. Both would be an improvement on last week.

**The drive between the two:** fine by day. If you're on the road after dark tonight in the north, give the bridges some respect.""",
   "full": [
    ("Why two good forecasters can disagree about a dusting", """A big storm is easy to forecast, in the sense that everyone can see it. A **dusting** is hard. It hangs on small things: whether the last of the moisture is still overhead when the cold air arrives, or has left an hour before.

A front like tonight's is a wedge of cold, heavy air shoving under the warm. The rain mostly forms ahead of it, where the warm air's being lifted. The cold comes **behind**. So the snow has to happen in the overlap, and the overlap may be sixty miles wide or may be nothing. Miss the timing by an hour and your forecast flips from "light snow" to "sunny." Neither desk is being careless. They're calling a coin that's still in the air."""),
   ],
   "sources": ["First Alert 4 (KMOV), Dec 24, 2026, and KSDK 10-day pages, via search summaries; KSDK's may be stale", "NWS point forecasts for Chicago, WeatherBug and ABC7 Chicago, via search summaries; no Woodstock forecast found", "Cold fronts: general meteorology (staff)"]},

  {"id": "wx-national", "label": "Reported · Euronews, AA, Shaw Local, via search summaries",
   "headline": "The rest of the country: the big eastern storm is done, and its passengers are still at the airport",
   "condensed": """The storm that soaked the Northeast on Christmas Eve has gone out to sea. The morning bulletins still lead with the **travel mess** it left, with hundreds of flights canceled over the holiday. Airlines need a day or two to get planes and crews back to where the timetable thinks they are, so if you're meeting somebody today, check the flight and not the clock.

**Rivers** in the East can go on rising after the rain has stopped, for the water upstream is still on its way. I found no fresh report this morning on the leaking dam in Coffee County, Georgia.

**In our own three towns' neighborhood:** the same system's winds spoiled some Christmas Eve plans in **McHenry County**, by the Shaw papers' account. I could see only the headline.

**The next one worth watching** is ours, in the West, next week.""",
   "full": [],
   "sources": ["Euronews and Anadolu Agency morning bulletins, Dec 26, 2026, via search summaries", "Shaw Local, 'High winds spoil some Christmas Eve plans in McHenry County,' Dec 25, 2026; headline only", "Our Dec 25 edition for the Georgia dam"]},
 ]}
