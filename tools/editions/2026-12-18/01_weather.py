# Weather Desk, Fri Dec 18, 2026. NWS pages still unreachable from this run;
# sources are search-result summaries of the NWS Reno warning text and outlets.

def wind_chart(w=800, h=320):
    """Bar chart of the warning's wind numbers, mph."""
    bars = [("Sustained", 30, 40), ("Gusts, Reno-Sparks", 0, 65), ("Gusts, Washoe Valley / US 395", 70, 80)]
    left, right, top, bot = 70, 20, 20, 60
    pw, ph = w - left - right, h - top - bot
    vmax = 90.0
    def y(v): return top + ph * (1 - v / vmax)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for v in range(0, 91, 15):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#bbb"/>' % (left, y(v), w - right, y(v)))
        out.append('<text x="%d" y="%.1f" font-size="16" text-anchor="end">%d</text>' % (left - 8, y(v) + 5, v))
    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>' % (left, y(58), w - right, y(58)))
    out.append('<text x="%d" y="%.1f" font-size="15" font-style="italic">58 mph: national gust threshold for a High Wind Warning</text>' % (left + 6, y(58) - 6))
    step = pw / 3.0
    for i, (name, lo, hi) in enumerate(bars):
        cx = left + step * (i + 0.5)
        if lo:
            out.append('<rect x="%.1f" y="%.1f" width="90" height="%.1f" fill="#555"/>' % (cx - 45, y(hi), y(lo) - y(hi)))
            out.append('<rect x="%.1f" y="%.1f" width="90" height="%.1f" fill="#ddd"/>' % (cx - 45, y(lo), y(0) - y(lo)))
            lab = "%d-%d" % (lo, hi)
        else:
            out.append('<rect x="%.1f" y="%.1f" width="90" height="%.1f" fill="#555"/>' % (cx - 45, y(hi), y(0) - y(hi)))
            lab = "to %d" % hi
        out.append('<text x="%.1f" y="%.1f" font-size="18" text-anchor="middle" font-weight="bold">%s</text>' % (cx, y(hi) - 8, lab))
        out.append('<text x="%.1f" y="%d" font-size="16" text-anchor="middle">%s</text>' % (cx, h - 30, name))
    out.append('<text x="%d" y="%d" font-size="15" text-anchor="middle" font-style="italic">miles per hour, Sunday 4 a.m. to Monday 4 a.m.</text>' % (w // 2, h - 8))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "The watch became a warning overnight. At 1:35 this morning the Weather Service in Reno issued a High Wind Warning for Sunday, and the numbers in it are the biggest this desk has printed. Everything else this weekend is a footnote to that.",
 "stories": [
  {"id": "wx-sparks", "label": "Warning · NWS Reno via search summaries, issued 1:35 a.m. Dec 18",
   "headline": "Sparks: High Wind Warning for Sunday, gusts to 65 in town and 70 to 80 in Washoe Valley. Two calm days first",
   "condensed": """**The warning:** The Weather Service's Reno office upgraded Wednesday's watch to a **High Wind Warning, in effect from 4 a.m. Sunday to 4 a.m. Monday** for the greater Reno, Carson City and Minden area. It calls for **southwest winds of 30 to 40 mph with gusts to 65 mph**, and **70 to 80 mph in the wind-prone spots**: I-580 through Washoe Valley and US 395 near Stead and Cold Springs. The warning says damaging winds **could blow down trees and power lines, and widespread power outages are possible**.

**Before that: Friday and Saturday stay quiet.** The forecasts I could find disagree by a few degrees, but they all put both days in the **50s**, Saturday the warmer, with high clouds starting to stream in.

**Sunday:** windy from the start, with **rain arriving mainly after 4 p.m.** and a chance of snow in the evening as the cold front comes through. **Monday morning:** temperatures fall **below freezing**, and a local forecast warns that wet roads and puddles freeze for the commute. Snow chances rise Sunday night into Monday morning.

**For you:** Saturday is your chore day. Bring in or tie down the trash bins, patio furniture, cushions and decorations. Charge phones, a battery bank and flashlights Saturday night. If you have an electric garage door, know where the manual release cord is. Monday, leave early and assume the shady spots are ice.""",
   "art": [(wind_chart(), "The numbers in this morning's High Wind Warning (NWS Reno via search summaries). Dark bars are the stated ranges; the dashed line is the national gust criterion for a warning. Wind-prone areas named in the warning: I-580 through Washoe Valley, US 395 near Stead and Cold Springs.")],
   "table": [
     ["Day", "What to expect", "High", "Notes"],
     ["Fri", "Mostly sunny, calm", "50s", "Sources range 49 to 57"],
     ["Sat", "Increasing high clouds, mild", "upper 50s", "Do outdoor chores today"],
     ["Sun", "HIGH WIND WARNING from 4 a.m. Gusts to 65; rain after 4 p.m.; chance of snow evening", "near 59", "Power outages possible"],
     ["Mon", "Cold; freezing roads early; chance of snow", "cooler", "Warning ends 4 a.m."],
   ],
   "full": [
    ("What changed overnight, and what the words mean", """On Wednesday, the Weather Service said damaging wind was possible. This morning it says it's expected. That's the difference between a **watch** (conditions are possible, usually a day or two out) and a **warning** (they're expected or happening). Nationally, a High Wind Warning means sustained winds of at least 40 mph for an hour, or gusts of 58 mph or more. This warning's gust numbers, 65 in the metro and 70 to 80 in the wind-prone corridors, are comfortably over that line.

One caution: I'm reading the warning through search summaries, not the Weather Service page itself, because this morning's computer still can't open weather.gov. The numbers above appear in two independent summaries of the same NWS text, so I trust them, but check the warning yourself Saturday night if you can."""),
    ("Why 65 in Sparks but 80 in Washoe Valley", """Wind doesn't blow evenly across a valley. It follows the terrain. Strong southwest flow crossing the Sierra crest can, when the air above is stable, break into waves that drive fast air from aloft down to the ground on the lee side, the same way water speeds up as it pours over a weir. Where that descending air hits depends on the shape of the mountains upwind.

Washoe Valley sits right under the steep east face of the Carson Range, with Slide Mountain and Mount Rose upwind. The air comes down that slope fast and then gets squeezed through a narrow valley, which is why the stretch of I-580 between Carson City and Reno is one of the windiest highways in the country and why NDOT routinely bans high-profile vehicles there. US 395 near Stead and Cold Springs gets a different version of the same thing: wind funneled through the gaps north of town.

Sparks, farther east and lower, usually gets the wind after it has spread out. Usually. Sixty-five miles an hour is still enough to break limbs off the big old trees in established neighborhoods, and to push a loose trash can a long way."""),
    ("Thinking about Sunday like an engineer", """The force of the wind on a fence, a tree or a trampoline goes with the square of the wind speed. So a 65 mph gust pushes about 1.7 times as hard as a 50 mph gust (65 squared over 50 squared), and an 80 mph gust in Washoe Valley about 2.6 times as hard. That's the staff's arithmetic, not a forecast, but it's why a fence that's been fine all fall can go over on one day.

Two practical notes follow. Things with a big flat face and little weight (bins, sheets of plywood, a patio umbrella, a trampoline) are the ones that fly. And trees are most likely to fail where the ground is wet and the canopy is full; this storm brings the wind first and the rain later, which is a small mercy."""),
    ("If the power goes out", """See the Root Cellar today for the longer version. The short version: keep the fridge and freezer closed (a full freezer stays frozen roughly two days, a fridge about four hours, per federal food-safety guidance); never run a generator, grill or camp stove indoors or in the garage; and report downed lines to NV Energy and stay well away from them. NV Energy's outage map is the place to check restoration times, from someone else's phone if yours is dead."""),
   ],
   "watch": "Saturday evening's update to the warning; any Winter Storm Watch for the valley; chain controls on I-80 and US 50 Monday.",
   "sources": ["NWS Reno High Wind Warning, issued Dec 18, 2026, 1:35 a.m. PST, via search summaries (govonestop.com and NWS point-forecast summaries)", "AccuWeather Reno 10-day forecast (Sunday high 59), via search summary", "MyNews4 and 2 News Reno forecast coverage, via search summaries", "Temperatures.com, Weather Underground and AccuWeather Reno forecasts for Friday-Saturday highs, via search summaries (they disagree; ranges shown)", "USDA FSIS power-outage food guidance (general reference)"]},

  {"id": "wx-waterloo", "label": "Forecast · Regional outlets via search summaries; no fresh St. Louis forecast found",
   "headline": "Waterloo: a cool Friday, then a warm weekend in the 50s",
   "condensed": """I couldn't find a fresh St. Louis forecast this morning, so this is the regional picture. A Missouri station's Thursday forecast says temperatures run **well above normal this weekend, about 15 degrees above by Sunday**, and stay mild into Monday and Tuesday. A St. Louis outlook that may be older shows **a gray Friday around 40, warming to the mid 50s and sunshine by Sunday**.

**For your folks:** a good weekend for a walk or yard work. The cold, the storm and the travel trouble are likely around Christmas, not before.""",
   "full": [
    ("Same storm, other side", """The trough bringing Sparks its wind on Sunday is what pumps warm air into the middle of the country this weekend. A deep dip in the jet stream in the West means a bulge north in the middle, with southerly winds carrying Gulf air up the Mississippi Valley. When the trough comes east next week, the warm air gets shoved out, and that's the setup Chicago forecasters are watching for a possible Christmas storm."""),
   ],
   "sources": ["Ozarks First, Dec 17, 2026, regional Missouri forecast, via search summary", "Timeanddate St. Louis 14-day outlook, via search summary (page age uncertain)"]},

  {"id": "wx-north", "label": "Forecast · FOX 32 Chicago, Dec 17, via search summary",
   "headline": "McHenry County: the first snow made a mess of Thursday. A dry, cold weekend, then 50s, then a possible Christmas storm",
   "condensed": """Thursday's snow was the **first of the season** for the area, and it showed: **dozens of crashes across Lake and McHenry counties**, including rollovers and **at least three involving school buses**. The McHenry County Sheriff's Office activated its **Emergency Snow Plan** Thursday morning (more in Up North).

The weekend is quieter. FOX 32's Thursday forecast: **dry, with highs in the upper 30s Saturday and mid 40s Sunday**, lows in the 20s. Then **50s early next week**, followed by a **possible Christmas storm** that could disrupt travel east of Chicago, with colder air behind it.

**For your brother and sister-in-law:** anything left in the driveway refreezes Friday night. If they're traveling for Christmas, the middle of next week is the part to watch.""",
   "full": [],
   "sources": ["FOX 32 Chicago, 'Temperatures climb into 50s before Christmas cooldown,' Dec 17, 2026, via search summary", "Timeanddate Chicago 14-day outlook, updated Dec 16, via search summary", "Northwest Herald, Dec 17, 2026, via search summary"]},

  {"id": "wx-national", "label": "National · Reported",
   "headline": "Elsewhere: a wind warning that stretches across western Nevada, and a Christmas storm to watch in the Midwest",
   "condensed": """The Reno warning is part of a broader set of High Wind Warnings across western Nevada's basins, including the Pyramid Lake area and Mineral and southern Lyon counties, all tied to Sunday's Pacific storm. Heavy snow is likely in the Sierra Sunday night and Monday. In the middle of the country it's an unusually warm weekend before the pattern flips around Christmas.""",
   "full": [],
   "sources": ["NWS alert summaries for western Nevada, Dec 18, 2026, via search summaries (defconlevel.com, jqjo.com)"]},
 ]}
