# Weather Desk, Tue Dec 22, 2026. NWS pages unreachable from this run;
# sources are search-result summaries of NWS products and local outlets.

def travel_windows(w=820, h=330):
    """Which parts of which days look bad, by region. Staff reading of forecasts."""
    days = ["Tue 22", "Wed 23", "Thu 24", "Fri 25", "Sat 26"]
    # region: list of (start day index as float, end, level 1 watch / 2 bad)
    rows = [("Sierra passes", [(2.6, 3.7, 2), (4.0, 5.0, 1)]),
            ("Sparks and Reno", [(2.7, 3.5, 1), (4.2, 5.0, 1)]),
            ("Upper Midwest", [(0.9, 2.0, 2)]),
            ("McHenry County", [(1.4, 1.8, 2), (1.8, 2.5, 1)]),
            ("Waterloo", [(0.85, 1.7, 1)]),
            ("East Coast", [(1.7, 2.8, 2)])]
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
 "intro": "Two calm days in the West, two rough ones in the middle of the country, and then everybody trades places. The theme of the week is timing.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · Weather Underground, AccuWeather and NWS Reno, via search summaries",
   "headline": "Sparks: cold and mostly quiet through Wednesday, with the Sierra window closing Thursday afternoon",
   "condensed": """**Today:** cold. The two forecasts I could read for Reno put the high at **35 to 37**, with a low near **16.** They disagree about the sky: Weather Underground's hourly page has flurries and a few snow showers around, at about a **35 percent chance**, while AccuWeather has some sun. Either way, little or nothing should pile up in town. Gerald the barometer declines to take a side.

**This morning:** anything that melted Monday is ice now. At 16 degrees, salt works slowly, so give yourself room on bridges and shaded side streets.

**The mountains:** Monday was worse up there than I suggested in yesterday's paper. Westbound **I-80 traffic was held at Truckee** for spinouts, and chains were required for cars over Donner Summit after it reopened. By **6:35 p.m. Monday**, 2News said the snow had eased, with chain controls still up on parts of **I-80, Mount Rose Highway, Kingsbury Grade, State Route 89 and US 50.** Check Nevada 511 or Caltrans before you leave.

**The window:** Weather Service meteorologist **Justin Collins** told SFGate that **Tuesday and Wednesday** are the reliable days to cross, and that everyone should be where they need to be by **Thursday afternoon.**

**Then:** a Christmas Eve storm that looks cold enough to snow in the valley, though not necessarily much.""",
   "art": [(travel_windows(), "The week's trouble spots, as I read the forecasts this morning. Black means avoid travel if you can; gray means watch it. The edges are approximate, and Saturday's are a guess. Staff drawing.")],
   "table": [
     ["When", "What to expect", "Temp", "Notes"],
     ["Tue", "Cold; some sun or a few flurries", "high 35-37, low near 16", "Icy start. Good day to cross the Sierra once controls lift"],
     ["Wed", "Dry in the forecasts I could read", "cold", "Second good travel day"],
     ["Thu (Christmas Eve)", "Storm arrives late, heaviest overnight", "falling", "Be off the passes by afternoon"],
     ["Fri (Christmas)", "Snow showers, tapering later in the day", "cold", "NWS had a 15-25% chance of an inch in the valleys"],
     ["Sat-Sun (Dec 26-27)", "Second, warmer storm", "milder", "Snow level about 5,500-6,500 ft; mostly rain in town"],
   ],
   "full": [
    ("Why a cold storm matters more to the valley than a wet one", """The two storms on the calendar are different animals. The number that separates them is the **snow level**, the height above which precipitation falls as snow.

**Christmas Eve's storm is cold.** The Weather Service in Reno, as quoted by South Tahoe Now on Sunday, had the snow level at or below about **5,000 to 5,500 feet**, which it said made the event nearly all snow, even in western Nevada's valleys. Sparks sits near **4,400 feet**, just under that line, so small errors in temperature decide whether we get flakes or cold rain. The catch is moisture. The Sierra wrings out most of it on the way over, and Sunday's odds for a valley inch were only **15 to 25 percent.** Collins expected **8 to 12 inches along the Sierra Crest** and about **4 to 8 inches at lake level.** Palisades Tahoe's own forecaster was higher: **13 to 19 inches** on the upper mountain through Christmas Day.

**The weekend storm is warm and wet.** It taps an atmospheric river, a long plume of moisture off the Pacific, and arrives around **December 26 or 27** with snow levels of **5,500 to 6,500 feet.** That's a mountain-snow, valley-rain pattern, with south winds ahead of it. If any snow is left on low roofs or in gutters from Christmas, rain falls on top of it. Clear the downspouts on Wednesday, while it's dry and you can still feel your fingers."""),
    ("What I got wrong yesterday", """I told you to expect "little more than a dusting in town" and called Monday a day to run errands early. For the valley floor that seems to have held; I found no report of significant snow in Sparks. For the passes it didn't. The snow showers I treated as an afterthought were enough to stop westbound traffic at Truckee. The lesson for a mountain forecast is that a "40 percent chance of light snow" at 4,400 feet can be a closed freeway at 7,200."""),
   ],
   "watch": "This afternoon's NWS Reno update for a winter storm warning in the Tahoe basin and any change in Thursday's arrival time.",
   "sources": ["Weather Underground Reno hourly and AccuWeather Reno, Dec 21-22, 2026, via search summaries", "2News, chain-control update, 6:35 p.m. Dec 21, 2026, via search summary", "SFGate, 'Travel windows to and from Tahoe are narrow as big storms loom,' quoting NWS meteorologist Justin Collins, via search summary (publication date not shown)", "South Tahoe Now, Dec 20, 2026, quoting NWS Reno, via search summary", "Palisades Tahoe weather blog, via search summary"]},

  {"id": "wx-midwest", "label": "Forecast · CBS, ABC7 and FOX Chicago; FOX 2 and ABC17 for Missouri, via search summaries",
   "headline": "McHenry County could hear thunder at 58 degrees Wednesday and be at 23 that night. Waterloo gets the rain",
   "condensed": """**McHenry County and Chicago:** today is mild, near **57.** **Wednesday is the day to plan around.** CBS Chicago forecasts a high of **58**, and the national Storm Prediction Center has most of the Chicago area at **Level 2 of 5** for severe storms, which is rare in late December. The main risk is damaging wind; the tornado risk is low but not zero. Forecasts differ on timing, from **late morning** at the earliest to about **6 or 7 p.m.** at the latest.

**Then the floor drops out:** a low near **23** Wednesday night. Christmas Eve brings highs in the **20s**, wind chills in the **teens** and some snow showers. Accumulation looks minor. Christmas Day should be dry and sunny in the **mid 30s.**

**Waterloo and St. Louis:** dry for most of today, with rain arriving **late tonight** and the most widespread rain **Wednesday morning.** It turns much colder as the rain leaves Wednesday night. ABC17, forecasting for central Missouri to the west, has Thursday only in the **low 30s**, then the **mid 40s** on Christmas Day.

**The practical version:** in McHenry County, charge the phones tonight and know which interior room you'd use. In Waterloo, check the sump pump today; the Root Cellar has a five-minute test.""",
   "full": [
    ("Why thunderstorms in December are a wind story", """Severe storms need warm, moist air near the ground, colder air above it, and winds that change with height. December usually supplies the last two and not the first. This storm drags Gulf air north far enough to put Chicago in the upper 50s, a few hours before a strong cold front.

Winter setups tend to have **weak fuel and strong wind.** There isn't much instability, so storms may struggle to grow tall. But the winds a few thousand feet up are so fast that even a modest line of storms can drag them down to the ground. That's why forecasters describe the threat as "conditional": if storms form in the warm air ahead of the front, they could do damage; if clouds and early rain keep the ground cool, it may just be a wet, blustery day.

One habit is worth having for this kind of day. Winter tornado warnings come with less daylight, storms that move faster, and people who aren't thinking about tornadoes. **Decide where you'd go before noon**: lowest floor, interior room, away from windows."""),
   ],
   "watch": "The Storm Prediction Center's Wednesday morning outlook, and whether Chicago stays at Level 2.",
   "sources": ["CBS News Chicago, ABC7 Chicago, FOX 32 Chicago and Patch, Dec 21-22, 2026, via search summaries", "NWS Chicago forecast discussion, Dec 21, 2026, via search summary", "FOX 2 St. Louis and ABC17 (Columbia, Mo.), Dec 20-21, 2026, via search summaries", "General background on cool-season severe weather: staff explainer"]},

  {"id": "wx-national", "label": "Hazards · ABC News, AAA and regional outlets via search summaries",
   "headline": "The nation: heavy snow from Kansas to Wisconsin tonight and Wednesday, on the first big travel day of the holiday",
   "condensed": """**The snow:** winter storm warnings or watches run from the central Plains through **Iowa, Minnesota and Wisconsin.** Amounts vary a lot by forecast. For **Minneapolis**, I found ranges from **3 to 5 inches** up to **5 to 9**, with the heaviest band likely just east, in western Wisconsin, where **more than a foot** is possible in spots. **Iowa** could see **5 to 10 inches** with gusts to **40 mph.** When models put a narrow band in different places, the honest forecast is a wide one.

**The travel:** AAA projects **121.46 million** Americans will go at least 50 miles from home between **December 23 and January 3.** The Weather Service still expects **Wednesday and Thursday** to be the most disruptive days east of the Rockies. Minneapolis and Chicago are both big connecting airports, so delays there will show up in cities with blue skies.

**The Northwest is still cleaning up.** By Sunday evening more than **469,000** customers in Washington and **115,000** in Oregon were without power. I didn't find a good count for this morning.

**If you're flying Wednesday:** go early, carry on, and know your airline's rebooking page before you need it.""",
   "full": [],
   "sources": ["ABC News, 'Cross-country storm expected to affect holiday travel,' Dec 2026, via search summary", "AAA projection as reported Dec 21-22, 2026, via search summary", "Nacionale, Minnesota's New Country, Ryan Hall Y'all and other regional forecasts citing NWS, via search summaries", "Yahoo/poweroutage.us figures for Sunday evening, Dec 20, 2026, via search summary"]},
 ]}
