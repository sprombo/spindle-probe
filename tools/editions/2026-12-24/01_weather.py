# Weather Desk, Thu Dec 24, 2026. NWS pages unreachable directly from this run;
# sources are search-result summaries of NWS products and local outlets.

def two_storms(w=820, h=250):
    """Timeline of the two Sierra storms, Thursday noon to Sunday noon, hours from Thu 00:00."""
    t0, t1 = 0.0, 84.0
    left, right, top = 120, 20, 50
    pw = w - left - right
    X = lambda t: left + pw * (t - t0) / (t1 - t0)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, d in enumerate(("Thu 24", "Fri 25", "Sat 26", "Sun 27")):
        a, b = 24 * i, min(84, 24 * (i + 1))
        out.append('<text x="%.1f" y="30" font-size="18" text-anchor="middle">%s</text>' % ((X(a) + X(b)) / 2, d))
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="190" stroke="#777" stroke-dasharray="4,4"/>' % (X(a), 38, X(a)))
    rows = [("Tahoe", [(16, 34, "#333", "Advisory"), (47, 71, "#888", "Storm watch")]),
            ("Sparks", [(22, 34, "#bbb", "light snow"), (47, 71, "#eee", "stay tuned")])]
    for r, (n, bars) in enumerate(rows):
        y = top + r * 70
        out.append('<text x="%d" y="%d" font-size="19" text-anchor="end">%s</text>' % (left - 12, y + 32, n))
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/>' % (left, y + 50, w - right, y + 50))
        for a, b, f, lab in bars:
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="46" fill="%s" stroke="#000"/>' % (X(a), y + 4, X(b) - X(a), f))
            out.append('<text x="%.1f" y="%d" font-size="16" text-anchor="middle" fill="%s">%s</text>' % ((X(a) + X(b)) / 2, y + 33, "#fff" if f in ("#333", "#888") else "#000", lab))
    out.append('<text x="%d" y="225" font-size="17" font-style="italic">The gap between them, Friday midday to Friday night, is the travel window.</text>' % left)
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Weather Desk", "writer": "Cirrus McAllister",
 "intro": "One storm tonight, another right behind it, and a gap in the middle about the size of Christmas dinner.",
 "stories": [
  {"id": "wx-sparks", "label": "Forecast · NWS Reno (Dec 23), KOLO, South Tahoe Now, via search summaries",
   "headline": "Sparks: wind this afternoon, light snow after bedtime, and a second storm lining up for Saturday",
   "condensed": """**Today:** cold, mostly dry and increasingly **windy**. The Weather Service expects gusts of **30 to 40 mph** along US 395 and I-580. Be done with the ladder by lunchtime.

**Tonight:** the first storm reaches the Sierra late this afternoon and Sparks around bedtime. The Sparks forecast has snow likely overnight and **before about 10 a.m.** Christmas morning, then a chance of rain or snow. New snow: **less than half an inch.** The Weather Service calls the chance of snow sticking on the valley floors low.

**The mountains got a smaller number and a second storm.** Yesterday I gave you a storm watch with 10 to 16 inches up high. That's been traded for a **Winter Weather Advisory, 4 p.m. today to 10 a.m. Friday**: **3 to 7 inches** around the lake and **6 to 10** above 7,000 feet, with ridge gusts up to **90 mph**.

**Then storm two.** A new **Winter Storm Watch** covers Tahoe from **late Friday night to late Saturday night**: **4 to 9 inches**, and **8 to 16** above 7,000 feet.

**If you must cross:** go before mid-afternoon today, or wait for the gap between about **midday and dark on Friday.** Expect chain controls tonight. Late Wednesday afternoon Caltrans showed none on I-80, and that will not last.""",
   "art": [(two_storms(), "The two storms as the Weather Service had them on Wednesday. One local report starts the second storm late on Christmas Day itself, so treat the left edge of that bar as soft. Staff drawing.")],
   "table": [
     ["When", "Sparks", "Tahoe and the passes"],
     ["Thu (Christmas Eve)", "Dry by day, gusts 30-40 mph; snow likely late", "Advisory from 4 p.m.; go early or not at all"],
     ["Fri (Christmas)", "Snow likely before 10 a.m., then a chance of rain or snow; mid 40s", "Advisory ends 10 a.m.; a lull into the evening"],
     ["Sat", "Unsettled; amounts not clear yet", "Storm watch: 4-9 in., 8-16 in. above 7,000 ft"],
     ["Sun to New Year's Eve", "More storms possible, per Tuesday's NWS outlook", "No numbers I'd stand behind"],
   ],
   "full": [
    ("Why the forecast shrank without being wrong", """It's tempting to say that the forecasters blew it: 10 to 16 inches on Tuesday, 6 to 10 on Wednesday. But a **watch** and an **advisory** are different kinds of statement.

A watch says: conditions __may__ reach the dangerous threshold, so think ahead. It goes out one to three days early, when the computer models still disagree with each other. A **warning** says it's about to happen. An **advisory** says something lesser is about to happen, and it'll be a nuisance that can hurt you if you're careless. When the models converge on the low side, the watch gets traded for an advisory. That's the system working as designed.

The practical risk hasn't shrunk as much as the number has. Six inches with 55 mph gusts and Christmas traffic closes a pass as well as sixteen inches on a quiet Tuesday."""),
    ("What 90 mph on a ridge does to your afternoon in town", """The strongest wind in this storm arrives **ahead** of the snow. That's typical of a cold front. The front is a wedge of heavy air sliding in from the northwest, and the air in front of it is being squeezed and hurried toward low pressure. The mountains make it faster, as a thumb over a hose does.

On our side that wind can come down the slope in a wave. The air is lifted over the crest, sinks, overshoots, and bounces, and wherever the wave touches bottom you get a gust. It's why one side of town can lose a trash can while the other side wonders what the fuss is about. If you see a smooth, lens-shaped cloud parked over the foothills around midday, that's the crest of the wave, made visible.

Tomorrow's fact worth knowing at the table: snow falling into a dry valley often evaporates on the way down. That streaky curtain under a cloud that never reaches the ground is called **virga**. It's a common way for a storm to be real on radar and imaginary on your driveway."""),
   ],
   "watch": "Whether Saturday's watch becomes a warning, likely decided on Friday. If you're driving home over the hill this weekend, that's the one to follow.",
   "sources": ["NWS Reno forecast discussion of Dec 22 and hazard messages of Dec 23, 2026, via search summaries; the point forecasts for Sparks and Reno were about a day old", "KOLO, 'Thursday Web Weather,' Dec 24, 2026, via search summary", "South Tahoe Now, 'Two storms in the South Lake Tahoe forecast as storm door opens,' Dec 23, 2026, via search summary", "deeparrival.com on Caltrans status at 5:03 p.m. Wednesday, via search summary", "Some pages this morning still showed Tuesday's watch and other times; I've used the Dec 23 NWS wording", "Mountain wave and virga: general meteorology (staff)"]},

  {"id": "wx-midwest", "label": "Forecast · FOX 32, First Alert 4, KSDK, NWS, via search summaries",
   "headline": "McHenry County: 20s, wind and snow showers today, then a kinder Christmas. Waterloo: raw today, sunshine tomorrow",
   "condensed": """**McHenry County, today:** the bill for Wednesday's warmth has arrived. Temperatures are in the **20s** with a steady **20 to 25 mph** wind, and scattered **snow showers** could cut visibility suddenly. Up to **half an inch** may fall. Wet pavement from yesterday had all night to freeze, so mind the front steps.

**Christmas Day:** much better, with some sun and highs in the **mid to upper 30s.**

**About yesterday's storms:** I found **no report of damage or a tornado** in McHenry County from Wednesday afternoon. I also found no official survey, so call that "none that I can see." The Weather Service had said a day with little severe weather was plausible, and it seems that's the day they got.

**Waterloo and St. Louis, today:** cloudy, windy and cold, around **32 to 35**, with clearing by evening. **Christmas Day** looks lovely: mostly sunny and in the **40s**. The Weather Service's own number for St. Louis is higher, near **50**.""",
   "full": [
    ("What the wind chill number means", """With an air temperature of 25 and a wind of 20 mph, the standard chart gives a wind chill of about **11**. (Staff arithmetic with the Weather Service's formula.) That number doesn't mean anything is 11 degrees. A pipe, a car or a thermometer in that wind will cool to **25** and no further.

What the wind changes is **how fast** heat leaves something warm. Your skin keeps a thin layer of heated air around itself, a sort of invisible sweater. Wind strips it off. So wind chill answers one question: how cold would a calm day have to be to take heat from your face at this rate? For people and dogs that's the useful number. For the antifreeze, use the other one."""),
   ],
   "sources": ["FOX 32 Chicago, 'Cold, gusty winds arrive Christmas Eve, with snow possible' and later update, Dec 23-24, 2026, via search summaries", "First Alert 4 (KMOV) and KSDK, Dec 23, 2026, and NWS point forecast for St. Louis, via search summaries", "Shaw Local and Block Club Chicago previews of Dec 23; no post-storm report found", "Wind chill: NWS 2001 formula, staff arithmetic (25 F, 20 mph gives about 11 F)"]},

  {"id": "wx-national", "label": "Reported · Iowa DOT, KCCI, WHO, KPRC, KFDM, via search summaries",
   "headline": "I-80 is open again across Iowa. I-35 to Minnesota was still shut overnight, and the Texas tornado was an EF3",
   "condensed": """**Iowa:** the state reopened all of **I-80** and I-880 at about **8 p.m. Wednesday.** **I-35** stayed closed overnight from **Ames to the Minnesota line**, with plows working on it and a fresh look promised this morning. I couldn't confirm a reopening. Blowing snow is supposed to ease as the storm pulls out today.

**Texas:** the Weather Service rated Tuesday's tornado in **Jasper County** a preliminary **EF3**, with peak winds of **140 mph.** It was on the ground for about **17 miles** in **23 minutes**, up to half a mile wide. The person who died was a woman working in the **guard shack of the Evadale paper mill**. **Seven** were injured, two critically. It's the first EF3 in that office's area since December 28, 2024.

**The homes:** the federal survey says about **50** were damaged. Local officials said 100 to 200 on the first night. Early counts made in the dark are usually rough.

**Flying today:** I found no national count of cancellations. Des Moines had only **16** flights delayed or canceled on Wednesday, fewer than the headlines suggested. If you connect through the upper Midwest, check before you leave.""",
   "full": [
    ("How you measure a wind nobody measured", """There was almost certainly no instrument in the path of that tornado. So where does "140 mph" come from? From wreckage.

Surveyors walk the track with a catalog of **28 kinds of thing** a tornado might hit: a mobile home, a brick school, a hardwood tree, a power pole. For each one there's a list of stages of damage, and for each stage an expected wind speed with a high and low bound. A house that lost some shingles gets one number. A house swept off its foundation gets a much higher one. The best-supported high number in the whole track sets the rating.

That's the **Enhanced Fujita scale**, in use since 2007. EF3 covers **136 to 165 mph**. It has an honest weakness: a violent tornado that crosses only pasture may be rated weak, because grass doesn't keep good records. It measures what the wind **did**, and works backward.

The forward speed is simpler. Seventeen miles in 23 minutes is about **44 mph**. Few country roads would let you outrun that, and it's one reason the advice is to go down and in, and not to drive."""),
   ],
   "sources": ["Iowa DOT, 'Reopening I-80 at 8PM Following Blizzard; I-35 To Remain Closed Overnight,' Dec 23, 2026; KCCI and WHO Radio, via search summaries", "KPRC Houston, KFDM and FOX 4 Beaumont, KOGT and the NWS Lake Charles survey, Dec 23, 2026, via search summaries", "Enhanced Fujita scale: established reference; forward speed is staff arithmetic"]},
 ]}
