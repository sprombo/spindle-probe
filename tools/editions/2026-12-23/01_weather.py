# Weather Desk, Wed Dec 23, 2026. NWS pages unreachable directly from this run;
# sources are search-result summaries of NWS products and local outlets.

def travel_windows(w=820, h=330):
    """Which parts of which days look bad, by region. Staff reading of forecasts."""
    days = ["Wed 23", "Thu 24", "Fri 25", "Sat 26", "Sun 27"]
    # region: list of (start day index as float, end, level 1 watch / 2 bad)
    rows = [("Sierra passes", [(1.6, 2.7, 2), (3.0, 5.0, 1)]),
            ("Sparks and Reno", [(1.5, 1.9, 1), (1.9, 2.5, 1), (3.0, 5.0, 1)]),
            ("Iowa, Minn., Wis.", [(0.0, 1.4, 2)]),
            ("McHenry County", [(0.5, 0.8, 2), (0.8, 1.5, 1)]),
            ("Waterloo", [(0.0, 0.5, 1)]),
            ("East Coast", [(0.7, 1.8, 1)])]
    left, top = 170, 40
    dw = (w - left - 20) / 5.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, d in enumerate(days):
        out.append('<text x="%.1f" y="26" font-size="17" text-anchor="middle">%s</text>' % (left + dw * (i + 0.5), d))
    for r, (name, bars) in enumerate(rows):
        y = top + r * 40
        out.append('<text x="%d" y="%d" font-size="17" text-anchor="end">%s</text>' % (left - 10, y + 22, name))
        out.append('<rect x="%d" y="%d" width="%.1f" height="30" fill="#fff" stroke="#000"/>' % (left, y, dw * 5))
        for a, b, lev in bars:
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="30" fill="%s" stroke="#000"/>' % (left + a * dw, y, (b - a) * dw, "#333" if lev == 2 else "#bbb"))
    for i in range(1, 5):
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#777" stroke-dasharray="4,4"/>' % (left + dw * i, top, left + dw * i, top + 230))
    out.append('<rect x="%d" y="%d" width="24" height="18" fill="#333" stroke="#000"/><text x="%d" y="%d" font-size="16">avoid if you can</text>' % (left, h - 36, left + 32, h - 21))
    out.append('<rect x="%d" y="%d" width="24" height="18" fill="#bbb" stroke="#000"/><text x="%d" y="%d" font-size="16">keep an eye on it</text>' % (left + 220, h - 36, left + 252, h - 21))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "Today the trouble is in the middle of the country. Tomorrow afternoon it's the Sierra's turn. Sparks sits between, mostly as a spectator.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS Reno, 2News and OpenSnow, via search summaries",
   "headline": "Sparks: cold and dry today, windy tomorrow, and a light snow while you sleep on Christmas Eve",
   "condensed": """**Today:** cold and mostly dry. The Weather Service in Reno, in Tuesday afternoon's discussion, kept it that way through much of Thursday, with a slight warmup tomorrow. **This is the last easy day to cross the Sierra** before Christmas.

**Thursday, Christmas Eve:** dry in town for most of the day, and **windy**. Gusts of **30 to 40 mph** are expected along the US 395 and I-580 corridor. The Sparks forecast has snow likely **after 10 p.m.**

**Christmas morning:** snow likely in Sparks **before about 10 a.m.**, then a chance of rain and snow as it warms. The Reno forecast has a high near **44**, a **70 percent** chance of something falling, and less than **half an inch** of new snow.

**So, a white Christmas?** Possibly for an hour or two, if you're up early. One local forecast calls the odds in Reno "pretty low", with the foothills doing better. Gerald the barometer has asked me not to get anyone's hopes up.

**The mountains:** a **Winter Storm Watch** runs from **4 p.m. Thursday to 4 p.m. Friday** for the Tahoe area: **5 to 10 inches** near the lake, **10 to 16** above 7,000 feet. Ridge gusts could reach **80 mph**.

**After that:** the Weather Service says more storms may affect travel from **Saturday through New Year's Eve**.""",
   "art": [(travel_windows(), "The holiday's trouble spots, as I read the forecasts this morning. Black means avoid travel if you can; gray means watch it. The edges are approximate and the weekend is a guess. Staff drawing.")],
   "table": [
     ["When", "What to expect", "Notes"],
     ["Wed", "Cold, mostly dry", "Last easy day over the passes"],
     ["Thu (Christmas Eve)", "Slightly milder; wind gusts 30-40 mph on the 395 corridor; snow likely after 10 p.m.", "Be off the passes by early afternoon"],
     ["Fri (Christmas)", "Snow likely before 10 a.m., then rain or snow; high near 44", "Under half an inch in Reno; passes still snowy"],
     ["Sat to New Year's Eve", "More storms possible", "NWS flags holiday travel; details not settled"],
   ],
   "full": [
    ("Why the mountains get a foot and we get a dusting", """Air that climbs the Sierra cools as it rises, and cold air can't hold much water, so it drops its load on the way up and over the crest. Then it comes down our side. Sinking air warms and dries. By the time the storm reaches Sparks, it's had its pockets emptied.

What we get is called **spillover**: flakes that were made over the crest and blown downwind before they could fall. How much spills depends on two things. One is **wind**: a stronger wind aloft throws the snow farther. The other is **how deep and cold the cloud is**, since a snowflake falls only about three feet a second and needs time to make the trip.

Here's some staff arithmetic. A flake starting 6,000 feet above the valley needs about **33 minutes** to come down. In a 50 mph wind it travels some **28 miles** in that time. Donner Summit is about 34 miles from Sparks as the crow flies. So with strong winds aloft we're right around the edge of the throw, and when the winds ease on Friday, the spillover quits first in the valley."""),
    ("What the numbers disagree about", """For Donner Summit I found **10 to 16 inches** in one Weather Service discussion and **up to 2 feet** in a news report. The higher number is likely the top of the range at the highest spots, and it's the kind that gets into headlines. Plan for a foot and be pleased if it's less.

The start time also varies by office. Sacramento's watch, for the west side, begins **Thursday morning**. Reno's begins at **4 p.m.** That's because the storm arrives from the west, so if you're driving in from California, use the earlier one."""),
   ],
   "watch": "Whether the Winter Storm Watch becomes a warning today, and whether Thursday's snow reaches I-80 before dark.",
   "sources": ["NWS Reno point forecasts and forecast discussion of Dec 22, 2026, via search summaries (the Sparks page was about a day old)", "2News, 'Winter Storm Watch for Christmas Eve and Day,' via search summary", "OpenSnow, Tahoe Daily Tribune and deeparrival.com on snow levels and ridge winds, via search summaries", "Spillover arithmetic: staff estimate, assuming a fall speed of 3 feet per second and a 50 mph wind"]},

  {"id": "wx-midwest", "label": "Forecast · CBS, ABC7, MyStateline, Patch, FOX 2, via search summaries",
   "headline": "McHenry County: a stormy few hours this afternoon, then a crash into the 20s. Waterloo is already on the cold side",
   "condensed": """**McHenry County:** all of it is now inside the national Storm Prediction Center's **Level 2 of 5** risk for severe storms today. CBS Chicago gives the window as **1 to 7 p.m.**; a local forecast for the northern suburbs puts it **after 3.** The main danger is straight-line wind over **60 mph**, with a low but real chance of an isolated tornado.

**It may not happen.** The Weather Service wrote this morning that there is "a plausible scenario in which little if any severe weather occurs" in the area. Morning rain could leave the air too cool for strong storms. It also warned against writing the day off.

**What to do:** by lunchtime, know which **interior, lowest-floor room** you'd use, keep a phone charged, and bring in anything the wind could throw. If you're flying out of O'Hare or Midway, expect delays this afternoon.

**Tonight:** the temperature tumbles into the **low 20s**, and rain may turn to snow. Wet roads and sidewalks will freeze. Christmas Eve is windy.

**Waterloo and St. Louis:** the cold front was due early this morning, so the temperature **falls through the day** instead of rising. Christmas Eve is in the **30s** with maybe a few flurries. FOX 2 doesn't expect significant snow around St. Louis.""",
   "full": [
    ("How to hold a forecast that might be nothing", """"Level 2 of 5" sounds like a grade, and people read it as "a C-minus storm". It means something else: that severe storms are possible, but expected to be scattered. Most houses inside a Level 2 area on a given day see nothing worse than rain. A few see trees down.

The sensible response is one that's **cheap if you're wrong**. Charging a phone costs nothing. Canceling the day might. So do the cheap things early, go about your afternoon, and look at the radar when the sky to the west goes dark. The Weather Service's own phrase, that quiet is "plausible", is what an honest forecast sounds like."""),
   ],
   "watch": "Any severe thunderstorm or tornado watch issued around midday for northern Illinois.",
   "sources": ["CBS Chicago, ABC7 Chicago, Patch (Crystal Lake) and MyStateline, Dec 22-23, 2026, via search summaries", "NWS Chicago wording of Dec 23, 2026, as quoted by the above", "FOX 2 St. Louis, Dec 22, 2026, via search summary"]},

  {"id": "wx-national", "label": "Reported · ABC13, East Texas Banner, Quartz, WHO 13, MPR and others, via search summaries",
   "headline": "The same storm killed one person in East Texas last night and has shut interstates in Iowa",
   "condensed": """**Texas:** a tornado crossed southern **Jasper County** on Tuesday evening, through **Buna** and **Evadale**. One person who'd been hurt at a mill died at a hospital, and another was in critical condition. The sheriff's office estimates **100 to 150 homes** damaged; the county judge says **150 to 200**. The Weather Service hasn't rated it yet.

**Iowa:** a **blizzard warning** covers most of the central and western parts of the state. **I-35 is closed north of Ames**, and **I-80 is closed** from the west side of Des Moines to Council Bluffs.

**Minnesota and Wisconsin:** a winter storm warning covers the Twin Cities into early Thursday. As much as a **foot** of snow is possible in parts of Minnesota and western Wisconsin, and up to **20 inches** near Lake Superior. Minnesota closed I-35 south of Albert Lea on Tuesday night. Jefferson Lines canceled more than **30** bus routes.

**Flying today:** Delta, Sun Country and Southwest are letting affected passengers rebook without a fee. If you connect through Minneapolis or Chicago, look at your options now, before the line forms.

**Why close a freeway that's been plowed?** Because in a blizzard the snow on the road isn't the problem. Gus explains in Shop Talk.""",
   "full": [
    ("One storm, two faces", """It seems odd that a single storm can bring a tornado to the Gulf Coast and a whiteout to Iowa on the same night. It's the ordinary anatomy of a strong winter low. Such a storm is a pump. On its southeast side it draws warm, wet air north from the Gulf, and that's where thunderstorms grow. On its northwest side it pulls Arctic air south, and the moisture that was lifted over the top falls into it as snow.

The stronger the pump, the greater the contrast. This afternoon it's northern Illinois that sits near the seam."""),
   ],
   "sources": ["ABC13 Houston, KPRC, East Texas Banner and Quartz on Jasper County, Dec 22-23, 2026, via search summaries", "WHO 13 Des Moines and Memesita on Iowa closures, via search summaries", "MPR News, Yahoo and NBC News on Minnesota and Wisconsin, via search summaries"]},
 ]}
