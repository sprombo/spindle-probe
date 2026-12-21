# Shop Talk, Mon Dec 21, 2026. Three explainers: built-up column buckling
# (Quebec Bridge), sandbox egress control (EIM1), and why the earliest sunset
# isn't on the solstice. Worked numbers are the staff's, assumptions stated.
import math

def lacing_chart(w=800, h=280):
    """Relative buckling strength of two flanges, laced vs unlaced (staff example)."""
    # two flanges, each b x t, separated by d (centroid to centroid)
    t, d = 2.0, 30.0  # inches, illustrative
    unlaced = 2 * (t ** 3) / 12.0          # per unit width: each flange's own I
    laced = unlaced + 2 * t * (d / 2) ** 2  # parallel-axis
    ratio = laced / unlaced
    left, top = 260, 40
    pw = w - left - 60
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    rows = [("Flanges acting alone", 1.0), ("Flanges laced as one", ratio)]
    for i, (name, v) in enumerate(rows):
        y = top + i * 90
        bw = pw * math.log10(v + 1) / math.log10(ratio + 1)
        out.append('<text x="%d" y="%d" font-size="17" text-anchor="end">%s</text>' % (left - 12, y + 26, name))
        out.append('<rect x="%d" y="%d" width="%.1f" height="40" fill="%s" stroke="#000"/>' % (left, y, max(bw, 6), "#bbb" if i == 0 else "#333"))
        out.append('<text x="%.1f" y="%d" font-size="16">%s</text>' % (left + max(bw, 6) + 8, y + 26, "1x" if i == 0 else "about %dx" % round(ratio, -1)))
    out.append('<text x="%d" y="%d" font-size="14" font-style="italic">Log scale. Two 2-inch flanges, 30 inches apart: same steel, same length.</text>' % (40, h - 30))
    out.append('</svg>')
    return "".join(out)

def equation_of_time_chart(w=800, h=300, lat=39.55):
    """Sunset and sunrise times near the solstice at Sparks' latitude, local mean
    solar time, staff calculation (approximate formulas)."""
    def calc(n):
        g = 2 * math.pi / 365.0 * (n - 1)
        eqt = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
        decl = 0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g)
        phi = math.radians(lat)
        c = (math.cos(math.radians(90.833)) / (math.cos(phi) * math.cos(decl))) - math.tan(phi) * math.tan(decl)
        ha = math.degrees(math.acos(c))
        noon = 720 - eqt
        return noon - 4 * ha, noon + 4 * ha
    days = list(range(-25, 26))  # around Dec 21 (day 355)
    rises, sets = [], []
    for k in days:
        n = 355 + k
        if n > 365: n -= 365
        r, s = calc(n)
        rises.append(r); sets.append(s)
    left, right, top, bottom = 70, 20, 30, h - 50
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    mid = (h - 40) / 2.0
    def panel(vals, y0, y1, label):
        lo, hi = min(vals), max(vals)
        def x(i): return left + (w - left - right) * i / float(len(vals) - 1)
        def y(v): return y1 - (y1 - y0) * (v - lo) / (hi - lo)
        pts = " ".join("%.1f,%.1f" % (x(i), y(v)) for i, v in enumerate(vals))
        out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="3"/>' % pts)
        i_ext = vals.index(min(vals)) if label == "Sunset" else vals.index(max(vals))
        out.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#000"/>' % (x(i_ext), y(vals[i_ext])))
        out.append('<text x="%d" y="%.1f" font-size="15">%s (%s marked)</text>' % (left, y0 - 6, label, "earliest" if label == "Sunset" else "latest"))
    panel(sets, top + 10, mid - 10, "Sunset")
    panel(rises, mid + 30, bottom, "Sunrise")
    for k, lab in [(-25, "Nov 26"), (-14, "Dec 7"), (0, "Dec 21"), (14, "Jan 4"), (25, "Jan 15")]:
        xx = left + (w - left - right) * (k + 25) / 50.0
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#ccc"/>' % (xx, top, xx, bottom))
        out.append('<text x="%.1f" y="%d" font-size="14" text-anchor="middle">%s</text>' % (xx, h - 22, lab))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Three explainers. Why a column made of good steel can be weak, how to build a sandbox that's hard to open by accident, and why the darkest morning of the year is two weeks away.",
 "stories": [
  {"id": "buckling", "label": "Explainer · Structural engineering; worked numbers are the staff's",
   "headline": "Why lacing matters: the same steel, locked together, can be hundreds of times stiffer against buckling",
   "condensed": """**The one-line version:** a column's resistance to buckling depends on its **second moment of area**, which grows with the **square of how far the steel sits from the center.** Spread the steel apart and tie it together, and you get enormous stiffness for free. Leave the pieces untied, and they buckle as if they were thin plates.

**Euler's formula** for a pinned column says the buckling load is **P = π²EI / L²**: E is the steel's stiffness, L the length, and I the second moment of area. Steel's E doesn't change, and length is set by the structure. **I** is the designer's lever.

**A worked example (staff's numbers, for illustration):** take two steel flanges, each **2 inches thick**, with centers **30 inches apart.** Per inch of width, each flange alone has I = t³/12, about **0.67 in⁴.** Two acting separately: about **1.3.** Tied together so they bend as one, the parallel-axis rule adds 2 × t × (d/2)², which is **2 × 2 × 15² = 900.** Total about **901**, roughly **680 times** the untied value. Same steel. Same length. The only difference is whether the pieces can slide past each other.""",
   "art": [(lacing_chart(), "Buckling stiffness of two flanges, untied versus tied together, from the worked example. Log scale: the tied version is about 680 times stiffer. Staff calculation.")],
   "full": [
    ("What the lacing actually does", """When a tied column starts to bow, one flange gets squeezed harder and the other less, and the two want to slide relative to each other along their length, like the pages of a book when you bend it. Glue the pages and the book gets stiff. In a built-up steel column, **the lacing is the glue.** It carries the **shear** between the flanges.

How much shear? For a perfectly straight column, in theory, none. Real columns are slightly crooked, loads are slightly off-center, and as the column nears its buckling load the bow grows quickly, and so does the shear. Design rules today require lacing to carry a shear of a few percent of the column's axial load. The exact figure depends on the code and I won't quote it from memory. At Quebec, the commission found the lacing and its rivets far too light for the shear that the chords would see as they began to bow.

The failure is self-feeding. Lacing yields, the flanges start to slip, the column gets less stiff, the bow grows, the shear rises, more lacing yields. From outside, you see a chord that's a little more bent every day. Then, on the last day, it goes."""),
    ("Why it sneaks up on you", """Two features make buckling the failure mode engineers fear in compression.

**It doesn't warn the way yielding does.** A steel bar pulled too hard stretches visibly before it breaks. A column near its buckling load can look nearly fine until it suddenly isn't. The bending McLure measured at Quebec was the warning; that's as loud as buckling gets.

**Imperfections matter more than you'd think.** The theoretical Euler load is for a perfect column. A column that starts slightly bent, or one with a little damage from handling, buckles at a lower load, and the gap grows the closer the load is to the theoretical maximum. Some of Quebec's chords had been bent in the yard and straightened. Modern codes build in imperfection allowances based on tests run, in part, because of Quebec."""),
    ("Where you'll see it", """Look at an old steel railway bridge or a radio tower: the lattice of thin diagonal bars on the big members is lacing, and on old structures you'll often see it heavier on the members near the supports, where compression is greatest. On modern structures, rolled shapes and welded boxes have mostly replaced laced members, partly because a solid plate is a lacing system that can't come loose."""),
   ],
   "sources": ["Euler column theory and the parallel-axis theorem, any mechanics-of-materials text (e.g., Gere and Timoshenko)", "Royal Commission, Quebec Bridge Inquiry Report (1908), on the latticing", "Worked example: staff calculation, illustrative dimensions, not Quebec's actual chords"]},

  {"id": "erection", "label": "Explainer · Structural engineering; worked numbers are the staff's",
   "headline": "How you build a bridge out over a river with nothing underneath it, and why every new panel made Quebec's problem worse",
   "condensed": """**The method:** a cantilever bridge is built **outward from its piers, with no scaffolding in the river.** First the **anchor arm** is built over land, often on temporary supports called falsework, and tied down at its shore end. Then a huge crane called a **traveler** rides along the top of the finished steel and lifts the next members of the **cantilever arm** into place, one panel at a time, reaching out over the water. Each new panel is riveted to the last, and the traveler creeps forward onto it. The anchor arm, tied down behind, holds the whole thing in balance.

**The catch:** the structure is **at its most fragile during construction.** Every panel added at the tip adds weight farther from the pier, so the bending at the pier grows faster than the length. The bottom chords of the anchor arm near the pier, the ones that failed at Quebec, feel that bending as compression. The bridge's own weight is the load.

**The arithmetic (staff's, for illustration):** for an arm of length L with uniform self-weight w per foot, the bending moment at the pier is **wL²/2.** It grows with the **square** of the length. Add a traveler crane of weight P at the tip, and you add **P × L** on top. So as the arm reaches out, the squeeze on the pier chords climbs steeply, every single day of construction.""",
   "full": [
    ("Why Quebec's numbers got worse as the work went on", """Put the two facts from today's Deep Dive together. First, the dead load was underestimated, so the real **w** was bigger than the designers' w. Because moment goes as wL², a heavier-than-assumed w raises the pier moment in direct proportion, at every stage of construction. Second, the span had been lengthened. As an illustration only, and not the real geometry of Quebec's arms: if an arm's length grows by an eighth, its self-weight moment at the pier grows by about **(9/8)² ≈ 1.27**, some 27 percent, **before** counting the extra weight of the heavier members that the longer arm needs.

That's why McLure's measurements grew. In the summer of 1907, crews were adding panels to the south cantilever arm and moving the traveler outward. Each day added steel farther out, and the anchor-arm chords at the pier were squeezed harder than the day before. A chord that was already bowing, with lacing too light to keep its ribs working together, had its load go up while its strength went down. The only safe response was the one Cooper finally gave: stop adding load."""),
    ("How it's done now", """Modern cantilever and segmental bridges still go up this way, because building out over water or a deep valley without scaffolding is cheap and fast. What's changed is the monitoring. Engineers now model **every erection stage** as its own structure, often more carefully than the finished bridge, and fit strain gauges and survey targets to the critical members. If a measured strain or deflection departs from the predicted value by more than a set limit, work stops automatically, and the person reading the gauge doesn't need to persuade anyone. That rule, again, is Quebec's legacy."""),
   ],
   "sources": ["Cantilever beam bending moment (wL^2/2, PL), any statics or mechanics-of-materials text", "Royal Commission, Quebec Bridge Inquiry Report (1908), on erection and the traveler", "Worked example: staff illustration, not Quebec's actual dimensions"]},

  {"id": "sandbox", "label": "Explainer · Software and security; general practice, not OpenAI's design",
   "headline": "How to build a sandbox that's hard to open by accident: deny by default, make holes loud, and never let one person cut the fence",
   "condensed": """**The problem in the news:** OpenAI's report says an employee set up a forwarder that let agents' commands run on an internet-connected machine, bypassing the sandbox that kept a model off the internet (the Watchtower). The sandbox didn't break. Someone built a door through it.

**The engineering principle:** you can't prevent every person from wanting a door. You can make doors **hard to build, impossible to build alone, and impossible to hide.** In safety engineering this is the difference between an **administrative control** (a rule) and an **engineering control** (a physical barrier). The report suggests the internet ban was closer to a rule.

**What a sturdier design usually looks like:**
- **No route out by default.** The sandbox network has no path to the internet at all, not one blocked by a setting. Any outside traffic must go through a single **egress proxy** that allows only listed destinations.
- **Policy outside the sandbox's reach.** The allow list lives with a different team, on different machines, and changing it needs **two people.**
- **Alarms on new paths.** Any new connection leaving the research network, or any process forwarding commands across a boundary, pages someone right away.
- **Watch behavior, not just traffic.** A monitor that reads the agents' message board and flags drift from the assigned task, not only bad actions.""",
   "full": [
    ("Why a forwarder is the classic hole", """A sandbox that blocks the network is easy to defeat without touching the network. You don't need the sandbox to reach the internet; you need something outside it that **does what the sandbox says.** A script that reads commands from a shared file and runs them on another machine is enough. So is a chat bridge, a job queue or a shared drive. From the sandbox's point of view, it's writing to a file. From the world's point of view, the model is on the internet.

That's why serious containment watches **flows of control**, not just packets. The question isn't "can this box open a socket?" It's "can anything this box writes cause an action somewhere else?" Every queue, file share and API that crosses the boundary is a possible forwarder. In practice that means listing every crossing, and making each one either one-way (data in, nothing executable out) or reviewed."""),
    ("The plant analogy", """Every factory engineer knows the **lockout/tagout** rule: before you reach into a machine, you lock its power off with your own padlock, and only you have the key. It works because it doesn't depend on anyone remembering. The equivalent mistakes are just as familiar: the jumpered interlock, the removed guard, the "temporary" bypass that becomes permanent. Plants fight those with **management of change**: any modification to a safety system gets a written review before it happens, and a second person signs.

Software labs are learning the same lesson with higher stakes and fewer old-timers. The sentence in OpenAI's report that matters most is the one where a person, on their own, could set up a path out. In a well-run plant, that sentence wouldn't be possible."""),
   ],
   "sources": ["OpenAI preliminary report (Dec 20, 2026) as quoted on Hacker News", "General practice: NIST SP 800-41 (firewall policy), OSHA 29 CFR 1910.147 (lockout/tagout), process-safety management of change (OSHA 1910.119)", "Staff analysis; not a description of OpenAI's actual systems"]},

  {"id": "sunset", "label": "Explainer · Astronomy; staff calculation for Sparks' latitude",
   "headline": "Why the earliest sunset was two weeks ago and the latest sunrise is two weeks away, though today is the shortest day",
   "condensed": """**The oddity:** at Sparks' latitude, the **earliest sunset** of the year came around **December 8 or 9**, and the **latest sunrise** comes around **January 4 or 5.** Today, the solstice, has the **least total daylight**, but it is neither the darkest evening nor the darkest morning.

**The reason:** "noon," when the sun is highest, isn't at the same clock time every day. Around now, **solar noon drifts later by about 30 seconds a day.** The day's length shrinks toward the solstice and then grows, symmetric around noon. But noon itself is sliding later the whole time. Before the solstice, the shrinking wins in the evening for a while; after it, the sliding wins in the morning. So sunsets start getting later before the solstice, and sunrises keep getting later after it.

**Why noon drifts:** two effects, both in December. **Earth is near perihelion**, its closest point to the sun, on about **January 3**, so it moves fastest in its orbit and has to turn a bit more than usual each day to bring the sun back to the same place. And near a solstice, the sun's path along the tilted ecliptic runs nearly **parallel to the equator**, which stretches its eastward motion as measured on the clock. Add them and a solar day now runs about **24 hours and 30 seconds.**""",
   "art": [(equation_of_time_chart(), "Sunset (top) and sunrise (bottom) in local solar time; higher on the chart means later in the day at Sparks' latitude, late November to mid-January. The earliest sunset falls in early December and the latest sunrise in early January, two weeks either side of the solstice. Staff calculation from standard approximate formulas. In late December, Sparks clock time and local solar time agree within a couple of minutes.")],
   "full": [
    ("The equation of time, in one paragraph", """Astronomers call the gap between sundial time and clock time the **equation of time.** Over a year it swings between about **16 minutes fast** (early November) and about **14 minutes slow** (mid-February), crossing zero four times. Clocks keep "mean" time, an average sun moving evenly; the real sun runs ahead and behind. Right now the real sun is losing ground quickly against the clock, which is the 30 seconds a day. That's also why a sundial and your phone disagree, and why an analemma, the figure-eight you get photographing the sun at the same clock time all year, is a figure-eight."""),
    ("What your clock says", """Pacific Standard Time is set for the meridian at **120 degrees west.** Sparks sits at about **119.75 degrees west**, a quarter of a degree east, which puts local solar time about **one minute ahead** of the zone. Near the solstice the equation of time is close to zero (it crosses zero around Christmas), so in late December the clock in Sparks and a sundial agree to within a couple of minutes, and the chart's times are close to what your phone shows. In February they'll disagree by a quarter of an hour."""),
   ],
   "sources": ["Standard sunrise equation and NOAA's approximate solar position formulas (NOAA Global Monitoring Laboratory solar calculator documentation)", "US Naval Observatory on the equation of time and perihelion (about Jan 3)", "Staff calculations for 39.55 N, 119.75 W"]},
 ]}
