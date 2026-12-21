# Home Front, Mon Dec 21, 2026. Search summaries of This Is Reno, KOLO,
# Record-Courier, News 4. Quiet Monday after the storm.

def lands_chart(w=800, h=260):
    """Washoe County provisions of H.R. 2317 as reported, on a log scale."""
    import math
    rows = [("Protected (conservation)", 500000), ("Eligible for sale", 15200), ("Pyramid Lake Paiute trust", 11300),
            ("Reno-Sparks Indian Colony trust", 8400), ("To local governments", 3774), ("Washoe Tribe trust", 1000)]
    left = 300
    pw = w - left - 120
    def x(v): return left + pw * math.log10(v / 500.0) / math.log10(1000.0)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, (name, v) in enumerate(rows):
        y = 12 + i * 40
        out.append('<text x="%d" y="%d" font-size="16" text-anchor="end">%s</text>' % (left - 10, y + 20, name))
        out.append('<rect x="%d" y="%d" width="%.1f" height="26" fill="%s" stroke="#000"/>' % (left, y, x(v) - left, "#333" if i == 0 else "#bbb"))
        out.append('<text x="%.1f" y="%d" font-size="15">%s%s acres</text>' % (x(v) + 8, y + 19, "{:,}".format(v), "+" if i == 5 else ""))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Home Front", "writer": "Marigold Sagebrush",
 "intro": "The biggest local story of the week happened in Washington, and it's about dirt: who owns half a million acres around us, and what can be built on the rest.",
 "stories": [
  {"id": "lands", "label": "Confirmed · passed Congress; This Is Reno, News 4, Record-Courier via search summaries",
   "headline": "The Northern Nevada lands bill clears Congress: about 500,000 Washoe acres protected, 15,200 opened for possible sale",
   "condensed": """**What happened:** the **Northern Nevada Economic Development and Conservation Act of 2026** (H.R. 2317) passed the Senate **by unanimous consent** on Friday, December 18, after the House advanced it. It now goes to **President Trump.** I found no word yet on whether he has signed it.

**What it does in Washoe County,** which gets the largest share:
- About **500,000 acres permanently protected** for conservation.
- Over **15,200 acres** become **eligible for sale**, after an affordability screening, for development including housing.
- **3,774 acres** of federal land go to local governments and public bodies, including **Reno, Sparks and Washoe County.**
- Tribal trust lands grow by **8,400 acres** for the **Reno-Sparks Indian Colony**, **11,300** for the **Pyramid Lake Paiute Tribe** and **more than 1,000** for the **Washoe Tribe.**

**What got dropped:** a contested amendment that would have **sped up federal land transfers** was removed before the House vote.

**Supporters** named in the coverage include Gov. **Joe Lombardo**, Reno-Sparks Indian Colony Chairman **Daryl Gardipe**, Carson City Mayor **Lori Bagwell** and Washoe County Commissioner **Alexis Hill.**""",
   "art": [(lands_chart(), "The Washoe County parts of the lands bill as reported. The scale is logarithmic, so each step right is ten times more land; the protected acreage dwarfs the rest. Staff drawing.")],
   "full": [
    ("Why this matters in a valley boxed in by federal land", """Most of Nevada is federal land, and around Reno and Sparks that's the reason housing runs out of room: the cities can only grow onto land someone is allowed to sell. Bills like this one, which take years to negotiate, trade **conservation** in the backcountry for **disposal** near the cities, so both sides get something. This one has been in the works under different names since at least 2024, when an earlier version cleared a Senate committee.

**The trade-off to watch:** 15,200 acres "eligible for sale" isn't 15,200 acres of homes. Land sold at the edge of the valley needs water, roads and sewer, and in our basin, water is the hard limit. The affordability screening is the part to read closely once the details are out; the reports didn't say how it works."""),
   ],
   "watch": "The president's signature; which parcels near Sparks are on the sale list; how the affordability screen works.",
   "sources": ["This Is Reno, 'Nevada lands bill advances to president for signature,' Dec 2026, via search summary", "News 4 (KRNV), 'Northern Nevada lands bill passes Senate, heads to Trump's desk,' via search summary", "Record-Courier, Dec 17-18, 2026, via search summary", "Sen. Rosen's office, Nov 2024 committee release, via search summary"]},

  {"id": "storm-local", "label": "Reported · Hyperlocal Loop, KOLO, 2News via search summaries; thin",
   "headline": "After the wind: a leaning pole on Second Avenue, airport delays, and no big outage count that I could find",
   "condensed": """**What I found:** a power pole **leaning over Second Avenue at Sun Valley Drive** closed eastbound lanes while **NV Energy** crews repaired it, and **Reno-Tahoe International** reported **numerous delays and cancellations** during Sunday's warning. The report on the pole is dated today, so it may be from Sunday or later.

**What I didn't find:** any reliable count of Sunday outages in Reno or Sparks. The Washoe outage numbers I saw in search results were either from December 1 (an equipment failure near Idlewild Park) or had no timestamp, so I'm not printing them.

**If anything's damaged at home:** photograph it before you clean up, for insurance. Fences and roof edges are where wind damage hides.""",
   "full": [],
   "sources": ["Hyperlocal Loop, 'High winds, snow chain controls and power pole incident disrupt Reno travel,' via search summary", "2News outage stories (Dec 1, 2026) via search summary, cited only to explain what was excluded"]},

  {"id": "local-briefs", "label": "Reported · This Is Reno, KOLO via search summaries",
   "headline": "In brief: Horizon Hills delayed again over meeting notices, and a Sun Valley chase with two children in the car",
   "condensed": """**Horizon Hills:** a decision on the **Horizon Hills industrial development** was **delayed again** after **improper meeting notices**, This Is Reno reports. Notice rules sound fussy, but they're how neighbors find out in time to show up; a decision made without proper notice can be overturned.

**Sun Valley:** KOLO reports a driver **rammed an occupied patrol car** and fled at high speed **with two children** in the vehicle before running off on foot. The report I saw didn't say whether the children were hurt or whether the driver was caught.

**Follow-up:** Reno police are still investigating Thursday night's **fatal downtown hit-and-run**; the car turned up in Sparks (covered Saturday).""",
   "full": [],
   "sources": ["This Is Reno, Dec 18-19, 2026, via search summary", "KOLO, Dec 2026, via search summary"]},
 ]}
