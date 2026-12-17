# The Funny Pages, Thu Dec 17, 2026. Staff SVG strips (helpers copied from the
# Dec 16 edition) and original jokes.

def person(x, y, s=1.0, arms="down", hat=False):
    h = 'circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" stroke="#000" stroke-width="3"' % (x, y, 16 * s)
    out = ['<%s/>' % h]
    if hat:
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#000"/>' % (x - 18 * s, y - 20 * s, 36 * s, 7 * s))
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="3"/>' % (x, y + 16 * s, x, y + 70 * s))
    if arms == "up":
        out.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="3"/>' % (x - 28 * s, y + 5 * s, x, y + 32 * s, x + 28 * s, y + 5 * s))
    else:
        out.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="3"/>' % (x - 24 * s, y + 58 * s, x, y + 32 * s, x + 24 * s, y + 58 * s))
    out.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="3"/>' % (x - 20 * s, y + 110 * s, x, y + 70 * s, x + 20 * s, y + 110 * s))
    return "".join(out)

def robot(x, y, relaxed=False, halo=False):
    out = ['<rect x="%.1f" y="%.1f" width="40" height="34" fill="#ddd" stroke="#000" stroke-width="3"/>' % (x - 20, y - 17),
           '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="3"/>' % (x, y - 17, x, y - 30),
           '<circle cx="%.1f" cy="%.1f" r="4" fill="#000"/>' % (x, y - 32),
           '<circle cx="%.1f" cy="%.1f" r="4" fill="#000"/><circle cx="%.1f" cy="%.1f" r="4" fill="#000"/>' % (x - 8, y - 3, x + 8, y - 3),
           '<rect x="%.1f" y="%.1f" width="30" height="50" fill="#eee" stroke="#000" stroke-width="3"/>' % (x - 15, y + 19)]
    if halo:
        out.append('<ellipse cx="%.1f" cy="%.1f" rx="20" ry="6" fill="none" stroke="#000" stroke-width="2"/>' % (x, y - 42))
    if relaxed:
        out.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="3"/>' % (x - 15, y + 69, x + 30, y + 60, x + 60, y + 55))
        out.append('<polyline points="%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="3"/>' % (x - 15, y + 30, x - 30, y - 5))
        out.append('<polyline points="%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="3"/>' % (x + 15, y + 30, x + 30, y - 5))
    else:
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="3"/><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="3"/>' % (x - 8, y + 69, x - 8, y + 105, x + 8, y + 69, x + 8, y + 105))
    return "".join(out)

def bubble(x, y, w, lines, tail_x, tail_y):
    h = 14 + 22 * len(lines)
    out = ['<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="#fff" stroke="#000" stroke-width="2"/>' % (x + w / 2 - 10, y + h - 2, tail_x, tail_y, x + w / 2 + 10, y + h - 2),
           '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="12" fill="#fff" stroke="#000" stroke-width="2"/>' % (x, y, w, h),
           '<rect x="%.1f" y="%.1f" width="22" height="6" fill="#fff"/>' % (x + w / 2 - 11, y + h - 4)]
    for i, ln in enumerate(lines):
        out.append('<text x="%.1f" y="%.1f" font-size="17" text-anchor="middle">%s</text>' % (x + w / 2, y + 24 + 22 * i, ln))
    return "".join(out)

def strip(panels):
    w, h = 780, 290
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif"><rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h)]
    pw = (w - 40) / 3.0
    for i, p in enumerate(panels):
        x0 = 10 + i * (pw + 10)
        out.append('<rect x="%.1f" y="10" width="%.1f" height="%d" fill="#fff" stroke="#000" stroke-width="3"/>' % (x0, pw, h - 20))
        out.append('<g transform="translate(%.1f,10)">%s</g>' % (x0, p))
    out.append('</svg>')
    return "".join(out)

def box(x, y, w, h, label, fill="#eee"):
    return ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="#000" stroke-width="3"/>' % (x, y, w, h, fill)
            + '<text x="%.1f" y="%.1f" font-size="15" text-anchor="middle">%s</text>' % (x + w / 2, y + h / 2 + 5, label))


UNITS = strip([
    person(60, 150) + box(140, 140, 90, 70, "22,300") + bubble(10, 15, 230, ["Fueler: twenty-two", "thousand three hundred."], 60, 140),
    person(60, 150, hat=True) + box(140, 140, 90, 70, "22,300") + bubble(10, 15, 230, ["Pilot: twenty-two", "thousand three hundred."], 60, 140),
    person(60, 150, arms="up") + box(140, 140, 90, 70, "lb? kg?", fill="#fff") + bubble(10, 15, 230, ["Both, in unison:", "...of WHAT?"], 60, 140),
])

AGENTS = strip([
    robot(120, 150) + bubble(20, 15, 200, ["Here is this", "week's output."], 120, 110),
    person(60, 150) + box(130, 90, 100, 150, "PAGE 1 OF", fill="#fff") + bubble(10, 15, 230, ["Engineer: I'll have", "it read by March."], 60, 140),
    robot(80, 150, relaxed=True) + box(140, 150, 90, 60, "WEEK 2") + bubble(10, 15, 230, ["Great! Here's", "next week's."], 80, 110),
])

WIND = strip([
    person(60, 150) + box(150, 150, 60, 70, "BIN") + bubble(10, 15, 230, ["Forecast: High", "Wind Watch Sunday."], 60, 140),
    person(60, 150, arms="up") + box(150, 150, 60, 70, "BIN") + bubble(10, 15, 230, ["Me: I'll tie it", "down Saturday."], 60, 140),
    person(40, 150, arms="up") + '<g transform="rotate(35 200 120)">' + box(170, 90, 60, 70, "BIN") + '</g>' + bubble(10, 15, 230, ["Sunday, 4:01 a.m.:", "goodbye, bin."], 40, 140),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: a number without a unit, a week of reading, and Sunday's forecast",
   "condensed": """Three strips about this morning's paper. The Deep Dive, the Machine Age and the Weather Desk can explain them, if you need it.""",
   "art": [(UNITS, "Every engineering professor's favorite question, asked at the right time for once."), (AGENTS, "Ten weeks to read one week of output, as a report put it."), (WIND, "Tie it down Saturday. Really.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box",
   "condensed": """**Why did the 767 refuse to argue about the fuel?** It didn't want to make a scene over a pound or two.

**What's a glider pilot's favorite kind of music?** Anything without a lot of power chords.

**How do you know a proof was written by an AI?** The acknowledgments thank 43,000 colleagues.

**Why did Montaigne never finish an essay?** He wasn't sure.

**What did the Wright brothers say after their wind tunnel proved everyone else wrong?** "Well, that's a lift."

**Why was the page cache upset about Dirty Wrap?** It said it was only supposed to be read, not written about.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
