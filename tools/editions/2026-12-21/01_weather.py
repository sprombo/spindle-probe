# Weather Desk, Mon Dec 21, 2026. NWS pages still unreachable from this run;
# sources are search-result summaries of NWS products and local outlets.
import math

def daylight_chart(w=800, h=300, lat=39.55):
    """Day length through the year at Sparks' latitude, staff calculation
    (standard sunrise equation with a -0.83 degree horizon for refraction
    and the sun's radius)."""
    left, right, top, bottom = 70, 20, 20, h - 40
    def daylen(n):
        decl = -23.44 * math.cos(2 * math.pi * (n + 10) / 365.0)
        phi, d = math.radians(lat), math.radians(decl)
        c = (math.sin(math.radians(-0.83)) - math.sin(phi) * math.sin(d)) / (math.cos(phi) * math.cos(d))
        return 2 * math.degrees(math.acos(c)) / 15.0
    def x(n): return left + (w - left - right) * n / 365.0
    def y(hr): return bottom - (bottom - top) * (hr - 8) / 8.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for hr in (8, 10, 12, 14, 16):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#ccc"/>' % (left, y(hr), w - right, y(hr)))
        out.append('<text x="%d" y="%.1f" font-size="15" text-anchor="end">%d h</text>' % (left - 8, y(hr) + 5, hr))
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    starts = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    for m, s in zip(months, starts):
        out.append('<text x="%.1f" y="%d" font-size="14" text-anchor="start">%s</text>' % (x(s) + 4, h - 14, m))
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#ddd"/>' % (x(s), top, x(s), bottom))
    pts = " ".join("%.1f,%.1f" % (x(n), y(daylen(n))) for n in range(0, 366, 2))
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="3"/>' % pts)
    n = 354  # Dec 21
    out.append('<circle cx="%.1f" cy="%.1f" r="7" fill="#000"/>' % (x(n), y(daylen(n))))
    out.append('<text x="%.1f" y="%.1f" font-size="15" text-anchor="end">today: about %.1f h</text>' % (x(n) - 10, y(daylen(n)) + 5, daylen(n)))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "The windstorm has gone east. Today is cold, quiet and the shortest day of the year, and the next real weather in Sparks looks like Christmas Eve.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS point forecast via search summary; local TV",
   "headline": "Sparks: a cold, partly sunny solstice near 38, a chance of light snow, then a calm stretch before Christmas Eve storms",
   "condensed": """**Today:** the Weather Service's Sparks forecast calls for **partly sunny, a high near 38**, and a **40 percent chance of snow, mainly after 10 a.m.** Overnight, the low was forecast **around 21**, so any water left on the roads from last night is ice this morning. AccuWeather's Reno page adds a chance of **a light coating** this evening. Gerald the barometer and I both expect little more than a dusting in town.

**Commute:** leave slowly. Shaded streets and bridges stay icy longest. One local report this morning had a **leaning power pole on Second Avenue at Sun Valley Drive** closing eastbound lanes while NV Energy crews worked on it; it isn't clear whether that dates from Sunday's wind or later.

**The rest of the week:** the Weather Service in Reno says to expect **bigger changes later in the week**, with **two winter storms from Christmas Eve through December 28** that could affect holiday travel. Tahoe is set for a **white Christmas**; whether the valley floor gets one depends on snow levels nobody can pin down yet.

**For you:** a good week to run errands early, before Thursday. If you're crossing the Sierra for Christmas, go Tuesday or Wednesday, not Thursday.""",
   "art": [(daylight_chart(), "Hours of daylight through the year at Sparks' latitude. Today, the winter solstice, is the bottom of the curve: about nine hours and twenty minutes of sun, against about fifteen in June. Staff calculation from the standard sunrise equation; real values shift a minute or two with terrain and air.")],
   "table": [
     ["When", "What to expect", "Temp", "Notes"],
     ["Mon", "Partly sunny, 40% chance of snow after 10 a.m.", "high near 38", "Icy start; low near 21 overnight"],
     ["Mon night", "Light coating possible", "cold", "AccuWeather (Reno)"],
     ["Tue-Wed", "Quieter; no storm in the forecasts I could read", "cold", "Best window for errands and Sierra travel"],
     ["Thu (Christmas Eve)", "First of two winter storms begins", "colder", "NWS Reno: travel impacts possible"],
     ["Fri-Mon (Dec 25-28)", "Second storm; snow in the Sierra, maybe the valley", "uncertain", "Watch for updates"],
   ],
   "full": [
    ("How Sunday went", """By the reports I could find, Sunday did what the forecast said: a **High Wind Warning** with gusts to **65 mph** around Reno and Carson City until **7 p.m.**, then rain turning to snow, with a **Winter Weather Advisory** for up to an inch on valley floors and **1 to 4 inches above 5,000 feet.** Reno-Tahoe International reported **numerous flight delays and cancellations.** I found no reliable Sunday outage count for Reno-Sparks; if you lost power, you know more than I do this morning."""),
    ("The solstice, properly", """The **winter solstice** is the moment the sun reaches its farthest point south, over the Tropic of Capricorn. This year it falls on **Monday, December 21, around midday Pacific time.** (Staff estimate: last year's solstice plus one tropical year of 365 days, 5 hours and 49 minutes puts it **just before 1 p.m. PST**; an almanac will give the exact minute.)

At Sparks' latitude, about 39.5 degrees north, that gives roughly **nine hours and twenty minutes of daylight** today, the shortest of the year. Here's the oddity, which Shop Talk explains in full: **the earliest sunset already happened**, around December 8 or 9, and **the latest sunrise doesn't come until early January.** The day is shortest today, but the mornings keep getting darker for another two weeks."""),
    ("Why the next storms are hard to call", """Christmas-week storms are a forecaster's least favorite kind. Two systems are lined up, and the snow level in each depends on how much cold air the first one leaves behind. Five days out, the models agree that storms are coming and disagree on details that matter most in the valley: timing, snow level and how much moisture gets over the Sierra. Expect the forecast to firm up Tuesday."""),
   ],
   "watch": "Tuesday's NWS Reno discussion for Christmas Eve timing and snow levels; any Winter Storm Watch for the Sierra.",
   "sources": ["NWS point forecast for Sparks (39.56, -119.75), issued Dec 19, 2026, via search summary", "AccuWeather Reno, Dec 20 update, via search summary", "KOLO and 2News on Sunday's warnings, via search summaries", "Hyperlocal Loop on the Sun Valley Drive power pole and airport delays, via search summary", "South Tahoe Now, 'White Christmas in store for Lake Tahoe,' Dec 20, 2026, quoting NWS Reno, via search summary", "Daylight chart: staff calculation"]},

  {"id": "wx-midwest", "label": "Forecast · FOX 2, KSDK-area and Chicago stations, NWS, via search summaries",
   "headline": "Waterloo and McHenry County: near 60 and rainy midweek, a windy front Wednesday, then the coldest air of the season for Christmas",
   "condensed": """**Waterloo (St. Louis area):** a warm start to the week, with highs in the **low 60s** ahead of the storm. The Weather Service in St. Louis shows a **90 percent chance of rain Tuesday night**, lows in the low 40s, and the most widespread rain **Wednesday morning.** Gusts could reach **30 to 35 mph** as the front passes, and temperatures fall from the low 60s to **around 40 by Wednesday evening**, with **flurries or a few pockets of snow** possible that night. Christmas looks cold and mostly dry.

**McHenry County (Chicago area):** FOX 32 has the Chicago area in the **mid to upper 40s today** and around **56 Tuesday**, with near-record warmth possible. **Wednesday is the worst day:** rain early, possibly afternoon thunderstorms and gusty winds. Then **the coldest air of the season** for Christmas Eve and Christmas Day, with highs in the **low to mid 30s.** One detail matters for McHenry: forecasters expect the snow behind the storm to fall **northwest of the city.** McHenry County is northwest of the city, so it has a better chance of some snow Wednesday night than Chicago does. The local office still gives the metro **under a 20 percent chance of a white Christmas.**""",
   "full": [],
   "sources": ["NWS St. Louis forecast and FOX 2 St. Louis, Dec 18-20, 2026, via search summaries", "FOX 32 Chicago, 'Chicago could hit 60 this week,' and WGN, Dec 19-20, 2026, via search summaries", "NWS Chicago on near-record warmth and Christmas cold, via search summary"]},

  {"id": "wx-national", "label": "Hazards · ABC News, The Watchers, AccuWeather, weather.com, via search summaries",
   "headline": "The nation: a storm knocks out power to about half a million in the Northwest, and heads east for December 23 and 24",
   "condensed": """**The Northwest:** a Pacific storm, part of the same stormy pattern that brought our wind, put **more than 500,000 customers** out of power across **Washington, Oregon and northwestern California**, ABC News reported, as heavy snow, wind and soaked ground brought trees down. The Watchers counted **427,793** Washington customers out early Monday UTC, **228,730** of them in King County. Northern California had **more than 23,000** out, mostly in Del Norte and Humboldt counties.

**Next:** the storm crosses the country. The Weather Service expects **December 23 and 24** to be the most disruptive travel days east of the Rockies: heavy snow from the Plains into the Upper Midwest, rain and thunderstorms farther south and east, and East Coast cities from Washington to Boston slowed Wednesday night into Thursday. Transportation Secretary Sean Duffy called the holiday air-travel crush the **highest "in 20 years."**

**If you're flying:** Tuesday is your friend. Wednesday and Thursday east of the Rockies are not.""",
   "full": [],
   "sources": ["ABC News, 'Winter storm brings travel chaos to Pacific Northwest, set to spread east,' Dec 20, 2026, via search summary", "The Watchers, Washington outage count, Dec 21, 2026, via search summary", "AOL on California outages, via search summary", "AccuWeather, weather.com, ABC7 and NBC News on Christmas-week travel, Dec 20, 2026, via search summaries"]},
 ]}
