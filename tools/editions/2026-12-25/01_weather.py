# Weather Desk, Fri Dec 25, 2026. NWS pages unreachable directly from this run;
# sources are search-result summaries of NWS products and local outlets.

def snow_level(w=820, h=300):
    """Places by elevation against a rising snow level of 5,100 ft."""
    lo, hi = 4000.0, 7600.0
    top, bot = 40, 235
    Y = lambda ft: bot - (bot - top) * (ft - lo) / (hi - lo)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<polygon points="40,%d 40,%.1f 230,%.1f 420,%.1f 600,%.1f 780,%.1f 780,%d" fill="#ddd" stroke="#000" stroke-width="2"/>'
               % (bot, Y(4400), Y(4500), Y(5820), Y(7240), Y(6225), bot))
    y = Y(5100)
    out.append('<line x1="40" y1="%.1f" x2="780" y2="%.1f" stroke="#000" stroke-width="3" stroke-dasharray="10,6"/>' % (y, y))
    out.append('<text x="46" y="%.1f" font-size="18">snow level, Friday afternoon: about 5,100 ft</text>' % (y - 10))
    for x, ft, name in ((110, 4437, "Sparks, about 4,400"), (420, 5820, "Truckee, about 5,800  "), (600, 7240, "Donner Summit, about 7,200"), (740, 6420, "Lake Tahoe, 6,225")):
        yy = Y(ft)
        out.append('<circle cx="%d" cy="%.1f" r="6" fill="#000"/>' % (x, yy))
        ty = 256 if name.startswith("Sparks") else yy - 14
        anchor = "end" if name.startswith("Truckee") else "middle"
        if name.startswith("Lake"):
            out.append('<text x="772" y="%.1f" font-size="17" text-anchor="end">%s</text>' % (Y(6225) + 32, name))
        else:
            out.append('<text x="%d" y="%.1f" font-size="17" text-anchor="%s">%s</text>' % (x if x > 120 else 130, ty, anchor, name))
    out.append('<text x="410" y="290" font-size="16" font-style="italic" text-anchor="middle">Above the dashed line, snow. Below it, rain or slush.</text></svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "Merry Christmas. The first storm is on its way out, the second is parking the car, and there's a good stretch of afternoon in between.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS Reno (Dec 24), KOLO, The Watchers, via search summaries",
   "headline": "Sparks: maybe a few early flakes, then a mostly sunny Christmas in the mid 40s. Tomorrow is the travel problem",
   "condensed": """**Today:** the Weather Service's forecast for the airport has a **30 percent** chance of snow before about 7 a.m. with little or nothing sticking, then **mostly sunny** with a high near **44**. An older forecast for Sparks itself was gloomier, with snow likely until about 10 and a chance of showers after. The newer one is the airport's, so I'd bet on the sun and keep a hat handy.

**The road over the hill:** the Tahoe advisory was due to run until **10 a.m.** The forecast there was for heavy bursts early, with **2 to 4 inches** of new snow at South Lake Tahoe this morning. Snow should taper off by afternoon. I **couldn't get this morning's chain controls**. The last reports I found, from Thursday, showed none on I-80, and that's too old to drive on.

**Tomorrow:** a second, quicker storm. The Weather Service expects **heavier Sierra snow, a rain and snow mix in the valleys, and gusty wind** on Saturday. A storm watch for the lake runs from about **4 a.m. Saturday to 4 a.m. Sunday**.

**After that:** more storms are possible right through **New Year's Eve**.

**So:** if you or a guest must cross, **this afternoon** is the window. Saturday isn't.""",
   "art": [(snow_level(), "Why the same storm is a snowstorm in Truckee and a drizzle in Sparks. Elevations are approximate; the snow level is from the Weather Service's Sparks forecast. Staff drawing, not to horizontal scale.")],
   "table": [
     ["When", "Sparks", "Tahoe and the passes"],
     ["Fri (Christmas)", "Early flakes possible, then mostly sunny, near 44", "Snow tapering; the travel window opens after midday"],
     ["Sat 26", "Rain and snow mix, gusty", "Storm watch about 4 a.m. Sat to 4 a.m. Sun; heavier snow"],
     ["Sun 27", "Clearing, I'd guess; nothing firm", "Leftovers early; plows working"],
     ["Mon 28 to New Year's Eve", "More storms possible, per NWS", "Same, and more so"],
   ],
   "full": [
    ("Watch, warning, advisory: why your phone may show all three", """Look up this storm and you'll find an advisory, a watch and a **Winter Storm Warning** that talks about as much as **three feet**. They're not contradicting each other. They're describing different sides of a mountain.

Pacific storms arrive from the west, loaded with water. The air is shoved up the long California slope, cools as it rises, and drops most of what it's carrying there. By the time it tumbles down toward us it's been wrung out like a dishcloth. So the **west** slope, which is handled by a different Weather Service office, gets the warning and the big numbers. The lake gets the watch. We get a 30 percent chance and a hat.

The catch is that Interstate 80 crosses **both** sides. If you're driving to Sacramento, the forecast that matters isn't yours. It's theirs."""),
    ("What a snow level is, and why it isn't the freezing level", """The forecast puts today's **snow level** at about **5,100 feet** by afternoon. Sparks sits near 4,400, so anything that falls late would likely be rain.

You might think the snow level is where the air hits freezing. It's usually somewhat **lower** than that, often by several hundred feet to a thousand. A snowflake doesn't vanish the moment it meets air at 33 degrees. Melting takes heat, the flake has to borrow it from the air around it, and that takes time. So it carries on falling, getting wetter, for a good way before it gives up and becomes a drop.

When it snows very hard, all those melting flakes chill the air they fall through, and the snow level is **dragged down** with them. It's one of the ways a cold rain in Sparks turns into big sloppy flakes for twenty minutes and then turns back. If that happens tomorrow, nobody was wrong. The storm made its own weather."""),
   ],
   "watch": "Whether the Saturday watch becomes a warning. That should be settled today.",
   "sources": ["NWS point forecasts for Reno-Tahoe airport, Sparks and South Lake Tahoe, and NWS Reno discussion of Dec 24, 2026, via search summaries (the Sparks page was about three days old)", "KOLO, 'Snow arrives tonight, showers continue into Christmas morning,' Dec 24, 2026, via search summary", "The Watchers, 'Winter Storm Warning for Sierra Nevada,' Dec 24, 2026, via search summary", "Caltrans status as relayed by drivingover.com and others, Dec 24; stale by this morning", "Snow level and mountain rain shadow: general meteorology (staff)"]},

  {"id": "wx-midwest", "label": "Forecast · KSDK, First Alert 4, WGN, Sun-Times, NWS, via search summaries",
   "headline": "Waterloo: sunny and in the 40s. McHenry County: dry, blustery and in the upper 30s, with a milder Saturday behind it",
   "condensed": """**Waterloo and St. Louis, today:** a cold start in the low **20s**, then plenty of sun and an afternoon in the **40s**, upper 40s by First Alert 4's reckoning. A fine day to try out whatever has wheels.

**Saturday:** milder still, around **50 to 55**, with spotty showers possible in the evening. **Sunday:** drying out, mid to upper **40s**.

**McHenry County, today:** some sun, more clouds later, a stiff **southwest wind** and a high of about **36 to 38**. It'll feel colder than the number on the bank.

**Saturday:** cloudy and into the **low 40s**. There's a small chance of **light snow** Saturday night into Sunday. **Sunday:** about **38 to 40**, with some sun.

**If you're driving between the two:** I found nothing on the calendar this weekend to stop you. That's rare enough this month to be worth printing.""",
   "full": [
    ("The warm wind that isn't warm", """Both towns are having the same weather, a few hours apart. A sprawl of high pressure slid over them on Christmas Eve, and today it's moving off to the east. Air circles a high **clockwise**. So once the center has passed you, you're on its western side, and the wind comes round to the **southwest**.

That's why today's wind is blustery and yet the thermometer is climbing. It's bringing air from Oklahoma. Hold your back to it and, by an old rule named for the Dutch professor **Buys Ballot**, low pressure is on your left. Out on the Plains, that's Saturday's weather, coming this way."""),
   ],
   "sources": ["KSDK and First Alert 4 (KMOV) forecasts, Dec 24, 2026, via search summaries", "WGN, Chicago Sun-Times, Weather Underground (Woodstock) and NWS point forecasts for the Chicago area, Dec 23-24, 2026, via search summaries; they differ by a degree or two", "Buys Ballot's law: standard meteorology (staff)"]},

  {"id": "wx-national", "label": "Reported · ABC, NBC, Washington Post, Fox Weather, Georgia Sun, via search summaries; counts differ",
   "headline": "The storm that crossed the country reached the sea: five deaths, a leaking dam in Georgia, and a flood that stopped George Washington",
   "condensed": """**The East:** heavy rain and wind on Christmas Eve put more than **50 million** people under flood watches from Delaware to Maine. More than **200,000** households lost power. New Jersey declared a state of emergency. In **Lodi**, two workers had to be rescued when the Saddle River came up Main Street.

**Flights:** ABC counted more than **600** cancellations and nearly **6,000** delays. The __Washington Post__ said more than 500 and corrected an earlier, higher figure of its own. LaGuardia lost more than a quarter of its schedule. Today should be better, but the planes and crews are all in the wrong places.

**Deaths:** at least **five** are being counted, though one of the usual sums is shaky. One was a crash on a snowy Minnesota road, and one the Texas tornado we've reported. Three more were men killed on Wednesday when a warehouse under construction fell near **Laredo**. The wind there was only **25 to 30 mph**, and the cause is **still being investigated**. Gus explains in Shop Talk why a half-built building is a special kind of fragile.

**Georgia:** a small dam at **Baymeadows Lake**, in Coffee County, partly failed on Christmas Eve. People downstream were urged to leave, a highway closed and the governor declared an emergency. Deputies said **every dirt road in the county** had washed out.

**And New Jersey called off a famous boat trip.** Two hundred and fifty years to the day after Washington crossed the Delaware, the river's too high to do it. That's in Shop Talk, too.""",
   "full": [
    ("How a small dam dies", """Thousands of the country's dams are like the one in Georgia: a bank of packed **earth** across a creek, put up long ago to make a pond. Dirt is a perfectly good material for a dam. It has two enemies, and both are water in the wrong place.

The first is **overtopping**. A concrete dam can have water pour over it for days. An earth one can't. The flow runs down the dry back face, picks up speed, and starts cutting a notch. The notch lets more water through, which cuts faster. From a trickle over the top to a hole through the middle may take only hours. That's why every earth dam needs a **spillway**, a hard-lined lower path for the extra water. When a spillway's too small, or blocked by branches, the dam becomes its own.

The second is **piping**. Water always seeps through a little. If it starts carrying soil out with it, it leaves a tiny tunnel, which lets in more water, which carries out more soil. From outside there's nothing to see but a wet patch at the foot of the bank. If the patch runs clear, that's seepage. If it runs **muddy**, the dam is leaving, a spoonful at a time.

I don't know which of these happened at Baymeadows, and the reports say nobody's sure yet. If you ever live below an earth dam, that muddy patch is the thing to know about."""),
    ("Meanwhile, in Wales", """Britain had its **warmest Christmas night** on record. A station in Wales never fell below **12.8 degrees Celsius**, about **55 Fahrenheit**, the Met Office confirmed. That's a warmer night than Sparks will have a day. One warm night says little about the climate by itself. But a warm Christmas now breaks records more often than a cold one does, and that does say something."""),
   ],
   "watch": "Rivers in the Northeast keep rising for a day or more after the rain stops.",
   "sources": ["ABC News, NBC News, Washington Post, ABC7 New York, Dec 24, 2026, via search summaries", "LiveNow Fox and Fox Weather on the death toll; WSVN and MySA on the Laredo collapse; Dec 24-25, 2026, via search summaries. Whether the collapse belongs in the storm's count is our caution", "Yahoo/Fox Weather, The Georgia Sun and others on Coffee County, Dec 24-25, 2026, via search summaries", "The Pink News and Met Office on the UK record, Dec 25, 2026, via search summary; conversion by staff", "Earth-dam failure modes: standard civil engineering (staff)"]},
 ]}
