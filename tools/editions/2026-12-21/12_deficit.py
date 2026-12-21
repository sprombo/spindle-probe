# The Deficit Desk, Mon Dec 21, 2026: morning daylight. Light levels are
# standard illuminance ranges; health claims kept to well-established findings.

def lux_chart(w=800, h=300):
    """Typical illuminance, log scale. Order-of-magnitude ranges."""
    import math
    rows = [("Living room lamp", 50, 200), ("Bright office", 300, 500), ("Overcast winter day, outside", 1000, 10000),
            ("Bright sun", 50000, 100000)]
    left, right = 280, 30
    def x(v): return left + (w - left - right) * (math.log10(v) - 1) / 4.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for v in (10, 100, 1000, 10000, 100000):
        out.append('<line x1="%.1f" y1="20" x2="%.1f" y2="%d" stroke="#ccc"/>' % (x(v), x(v), h - 40))
        out.append('<text x="%.1f" y="%d" font-size="14" text-anchor="middle">%s</text>' % (x(v), h - 18, "{:,}".format(v)))
    for i, (name, a, b) in enumerate(rows):
        y = 30 + i * 55
        out.append('<text x="%d" y="%d" font-size="16" text-anchor="end">%s</text>' % (left - 10, y + 20, name))
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="28" fill="%s" stroke="#000"/>' % (x(a), y, max(x(b) - x(a), 8), "#333" if i >= 2 else "#bbb"))
    out.append('<text x="%d" y="%d" font-size="14" font-style="italic">lux, log scale</text>' % (w - 140, 16))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Deficit Desk", "writer": "Dr. Fennel Steadfast",
 "intro": "What modern Americans are short on, and how to fix it. Today, on the darkest day: morning light.",
 "stories": [
  {"id": "light", "label": "Explainer · Health; established findings, plain advice. Not medical advice",
   "headline": "Morning light: we spend our days in dusk without knowing it. Twenty minutes outside before 10 is the fix",
   "condensed": """**The shortage:** your body clock is set mainly by **light hitting your eyes**, especially in the morning. Indoors, even a well-lit room is usually a few hundred **lux** (the unit of how much light lands on a surface). Outside, even on an overcast winter day, it's typically **thousands of lux**, and in bright sun tens of thousands. So most of us spend daylight hours in what our eyes register as **dim light**, then sit under screens at night. Our clocks drift late.

**What that does:** a late, weak body clock is linked to trouble falling asleep, grogginess in the morning and, for some people, the winter low mood called **seasonal affective disorder.** Bright light therapy, typically a **10,000-lux** light box used in the morning, is an established treatment for SAD.

**The fix, for most people:**
- **Get outside within an hour or two of waking**, for **10 to 30 minutes.** A walk, coffee on the porch, the long way to the car. Overcast still counts; it's far brighter than indoors.
- Don't wear sunglasses for this part, and never look at the sun.
- **Dim the evening:** lower, warmer lights after dinner, and screens down.
- On short days, a **light box** in the morning helps many people. If you think you have real seasonal depression, see a doctor; light boxes are a treatment, not a toy.""",
   "art": [(lux_chart(), "How much light you're getting, in lux. Each grid line is ten times brighter than the last. An overcast winter morning outside is still ten or more times brighter than a bright office. Typical ranges; real values vary. Staff drawing.")],
   "full": [
    ("Why the morning matters most", """The body clock runs a little longer than 24 hours in most people, so it needs a daily nudge to stay in step. Light in the **morning** nudges it **earlier**; light late in the evening nudges it **later.** That asymmetry is why morning light is the lever: it helps you get sleepy at a sensible hour, and it counters the evening light that modern life adds whether we like it or not.

The receptors that do this aren't the ones you see with. A specialized set of cells in the retina, discovered only around 2000 to 2002, contain a pigment called **melanopsin** and report overall brightness to the brain's master clock. They respond best to bright, bluish light, which is what the sky provides."""),
    ("Why the solstice is the right day to start", """Today Sparks gets its shortest daylight: about nine hours and twenty minutes (the Weather Desk has the chart). If you work indoors from 8 to 5, you could go the whole week without seeing outdoor daylight except through a windshield. Car windows and house windows cut the light substantially, so that commute doesn't count for much.

So, a practical plan for the next six weeks, the darkest stretch: **one outdoor walk before 10 a.m.**, every day you can. In Sparks this time of year, that also means a sky that's often clear and very bright off any snow. You'll probably sleep better by the end of the first week. If not, you've had a walk."""),
   ],
   "sources": ["Typical illuminance values: IES Lighting Handbook ranges, as summarized in standard references", "American Psychiatric Association and NIMH on seasonal affective disorder and bright light therapy (10,000 lux)", "Berson, Dunn and Takao, Science (2002), and Hattar et al., Science (2002), on melanopsin retinal ganglion cells", "Advice is general; see a doctor for depression or sleep disorders"]},
 ]}
