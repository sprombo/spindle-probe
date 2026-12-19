# Weather Desk, Sat Dec 19, 2026. NWS pages still unreachable from this run;
# sources are search-result summaries of NWS Reno products and local outlets.

def storm_timeline(w=800, h=300):
    """Sunday-Monday storm phases as horizontal bars, by hour."""
    left, right, top = 200, 20, 40
    pw = w - left - right
    t0, t1 = 0, 34  # hours from midnight Sunday to 10 a.m. Monday
    def x(t): return left + pw * (t - t0) / float(t1 - t0)
    rows = [
        ("Wind warning", 4, 28, "#555", "4 a.m. Sun to 4 a.m. Mon"),
        ("Strongest gusts", 12, 21, "#000", "afternoon into evening"),
        ("Valley rain", 16, 22, "#999", "mainly after 4 p.m."),
        ("Valley snow chance", 20, 30, "#bbb", "evening into Mon a.m."),
        ("Tahoe snow warning", 16, 34, "#ddd", "4 p.m. Sun to 10 a.m. Mon"),
        ("Freezing roads", 28, 34, "#777", "Monday commute"),
    ]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for t, lab in [(0, "Sun 12a"), (6, "6a"), (12, "noon"), (18, "6p"), (24, "Mon 12a"), (30, "6a")]:
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#bbb"/>' % (x(t), top - 10, x(t), h - 20))
        out.append('<text x="%.1f" y="%d" font-size="15" text-anchor="middle">%s</text>' % (x(t), top - 16, lab))
    for i, (name, a, b, fill, note) in enumerate(rows):
        y = top + 8 + i * 40
        out.append('<text x="%d" y="%d" font-size="16" text-anchor="end">%s</text>' % (left - 10, y + 19, name))
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="26" fill="%s" stroke="#000"/>' % (x(a), y, x(b) - x(a), fill))
        tx = x(b) + 6 if x(b) < w - 190 else x(a) - 6
        anchor = "start" if x(b) < w - 190 else "end"
        out.append('<text x="%.1f" y="%d" font-size="14" font-style="italic" text-anchor="%s">%s</text>' % (tx, y + 18, anchor, note))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "One calm day left. The High Wind Warning for Sunday still stands, unchanged overnight, and the storm now has a second act: rain turning to snow Sunday night, with a Winter Storm Warning up at Tahoe. Saturday is the day to get ready.",
 "stories": [
  {"id": "wx-sparks", "label": "Warning · NWS Reno via search summaries",
   "headline": "Sparks: today is your calm day. Sunday brings gusts to 65, then rain turning to snow, then ice on Monday's roads",
   "condensed": """**Today (Saturday):** mild and quiet, highs in the **upper 50s**, high clouds thickening through the day. This is the window for outdoor chores.

**Sunday: the High Wind Warning runs 4 a.m. Sunday to 4 a.m. Monday** for the Reno, Carson City and Minden area. **Southwest winds 30 to 40 mph, gusts to 65**, and **70 to 80 mph** along I-580 through Washoe Valley and US 395 near Stead and Cold Springs. The strongest gusts are expected **Sunday afternoon into the evening.** The warning says trees and power lines could come down and **widespread outages are possible**, and that wind could topple trees weakened by this year's fires.

**Sunday night:** the cold front arrives. Rain turns to snow, with **up to an inch possible below 5,000 feet** and **1 to 3 inches in the foothills**, Virginia City included.

**Monday morning:** freezing roads for the commute.

**For you:** tie down or bring in bins, patio furniture and decorations today. Charge phones, battery banks and flashlights tonight. Park away from big trees if you can. Monday, leave early.""",
   "art": [(storm_timeline(), "Sunday and Monday at a glance, from the NWS Reno warnings as summarized in search results. Bars show when each hazard is expected; edges are approximate. Staff drawing.")],
   "table": [
     ["Day", "What to expect", "High", "Notes"],
     ["Sat", "Mild, increasing high clouds", "upper 50s", "Chore day"],
     ["Sun", "HIGH WIND WARNING 4 a.m. Gusts to 65, worst afternoon and evening. Rain late, turning to snow", "upper 50s early, falling", "Outages possible"],
     ["Sun night", "Cold front; snow chance; up to 1 inch below 5,000 ft", "", "1-3 in. foothills"],
     ["Mon", "Cold; freezing roads early", "colder", "Warning ends 4 a.m."],
   ],
   "full": [
    ("Two forecasts, two numbers: which one to believe", """If you look at the Weather Service's point forecast for Sparks, you may see gusts listed only as high as **45 mph**, while the warning says **65**. They come from the same office, so which is right?

The point forecast is a grid value, computed for one small box of land and smoothed so it reads sensibly hour to hour. The warning is a human forecaster's judgment about what the strongest gusts in the zone will be. Gusts are spiky by nature: a two-second burst of wind that a grid average tends to blunt. The warning is the more specific product for a wind event, and it's the one to plan around. If your neighborhood gets 45, good. Prepare for 65."""),
    ("Why the wind comes first and the snow comes last", """A Pacific storm like this one comes in two parts. First comes the warm side: strong southwest flow ahead of the front, pushing over the Sierra. That flow is what brings the downslope wind into the valleys. The air is mild and mostly dry on our side of the mountains, because the Sierra wrings out its moisture on the way over. That's why Sunday starts windy and warm-ish rather than wet.

Then the cold front itself passes, usually late in the day. The wind shifts toward the west and northwest, the temperature drops quickly, and whatever moisture survives the trip over the crest falls as rain, then snow as the air cools. Behind the front, skies can clear overnight, and clear skies plus wet pavement plus a hard freeze is the recipe for Monday's ice.

So the storm hands out its hazards in a sequence: wind in the afternoon, wet roads in the evening, ice by dawn. Plan the day the same way."""),
    ("The fire scars", """The warning has one line worth noticing: wind may knock down **burned trees in areas hit by recent wildfires.** A tree killed by fire can stand for years, but its roots rot and its wood dries and checks. Foresters call these snags, and they fail without warning in wind. If you hike or drive through this year's burn areas, Sunday is not the day. On Friday, Northern Nevada Public Health ended its local emergency for the 2026 fires (see Home Front), but the snags are still there."""),
   ],
   "watch": "Saturday afternoon's update to the warning; NV Energy outage notices; whether a winter weather advisory is issued for the valley Sunday night.",
   "sources": ["NWS Reno High Wind Warning for Greater Reno-Carson City-Minden, 4 a.m. Sun Dec 20 to 4 a.m. Mon Dec 21, 2026, via search summaries (including deeparrival.com and weatherboy.com coverage)", "NWS Sparks point forecast (gusts to 45 mph), via search summary", "AccuWeather and Weather Underground Reno/Sparks forecasts, via search summaries", "Northern Nevada Public Health, wildfire emergency declaration lifted, via Fox Reno"]},

  {"id": "wx-tahoe", "label": "Warning · NWS Reno and Sacramento via search summaries",
   "headline": "The Sierra: a Winter Storm Warning, up to 18 inches high up, and gusts to 60. Cross Donner early or wait",
   "condensed": """The Tahoe watch has been upgraded: a **Winter Storm Warning for the Greater Lake Tahoe Area from 4 p.m. Sunday to 10 a.m. Monday**, with **3 to 8 inches** of snow at lake level and **8 to 18 inches above 7,000 feet**, plus **gusts to 60 mph** and possible whiteouts. On the west slope, NWS Sacramento shows **8 to 18 inches above 5,000 feet** from Sunday morning to Monday afternoon. A Sacramento TV forecast expects **8 to 12 inches at Donner and Echo summits.**

**For anyone crossing:** do it Saturday or early Sunday, or wait until Monday afternoon. Expect chain controls on I-80 and US 50 Sunday evening, and icy roads after the snow tapers off.""",
   "full": [],
   "sources": ["NWS Reno Winter Storm Warning, Greater Lake Tahoe Area, updated Dec 19, 2026, via defconlevel.com alert summary", "NWS Reno Winter Storm Watch, Dec 17, via jqjo.com summary", "NWS Sacramento snowfall graphic and KCRA forecast, via deeparrival.com summary"]},

  {"id": "wx-waterloo", "label": "Forecast · FOX 2 St. Louis, First Alert 4, via search summaries (Dec 17-18)",
   "headline": "Waterloo: a dry, sunny weekend, near 60 on the solstice, then a Christmas-week storm that's mostly rain there",
   "condensed": """**Saturday:** dry and mostly sunny, **around 50.** **Sunday:** mid **50s.** **Monday, the winter solstice:** highs **near 60** (FOX 2's seven-day shows 62).

Then the pattern turns. **Tuesday night into Wednesday**, a storm brings **mainly rain** to the St. Louis area (FOX 2 shows an 80 percent rain chance Wednesday, high near 52), with snow and possible ice to the north and west. **Thursday, Christmas Eve:** much colder, **a high near 33** and possible flurries. The Weather Service notes real uncertainty in the timing of that front.

**For your folks:** three nice days to get errands done. If they're driving north or west for Christmas, Wednesday is the day to avoid.""",
   "full": [],
   "sources": ["FOX 2 St. Louis seven-day forecast, Dec 18, 2026, via search summary", "First Alert 4 (KMOV), 'Cool, cloudy today, warming up this weekend,' Dec 18, via search summary", "St. Louis Weather Update, stl.news, Dec 17, via search summary"]},

  {"id": "wx-north", "label": "Forecast · FOX 32 Chicago and others via search summaries",
   "headline": "McHenry County: 40s this weekend, maybe 55 to 60 on Tuesday, then arctic air for Christmas",
   "condensed": """**Saturday and Sunday:** milder, highs into the **40s**, dry. **Tuesday:** a surge of warm air could push the Chicago area to **55 to 60**, followed by showers and strong west winds.

**Christmas week storm:** forecasters aren't sure of the track. The current lean is **rain for the Chicago area, with heavy snow to the west and northwest.** McHenry County sits on the northwest side of the metro, so it's closer to the snow side of that line than the city is. Behind the storm, **a significant blast of arctic air**: highs likely in the **20s on Christmas Eve and Christmas Day**. The local forecast office puts the chance of a white Christmas at **less than 20 percent.**

**For your brother and sister-in-law:** a good weekend to clear any leftover ice from Thursday's snow while it's mild. Watch the midweek forecast if they're driving.""",
   "full": [],
   "sources": ["FOX 32 Chicago, 'Chilly Friday before temps climb into the 40s this weekend,' Dec 18, 2026, via search summary", "Yahoo/WGN Chicago forecasts on the Christmas-week storm and arctic air, via search summaries", "NWS Chicago white-Christmas odds, as quoted in those forecasts"]},

  {"id": "wx-national", "label": "National · Reported",
   "headline": "Elsewhere: Christmas week's big storm could snarl travel across the middle of the country",
   "condensed": """Forecasters are watching a **potent storm for Christmas week** that could bring **heavy snow to the Upper Midwest** and **heavy rain to the East**, with a sharp cold snap behind it. The details, especially where the rain-snow line sets up, are still uncertain this far out. If you have flights through Chicago, Minneapolis or Denver around Wednesday and Thursday, keep an eye on it.""",
   "full": [],
   "sources": ["Spectrum News holiday travel forecast, Dec 18, 2026, via search summary", "NWS outlook as reported by ecoticias.com, via search summary"]},
 ]}
