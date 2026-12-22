# The Funny Pages, Tue Dec 22, 2026. Staff SVG strips (helpers copied from
# the Dec 21 edition) and original jokes.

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

WASHERS = strip([
    person(60, 150) + box(135, 160, 95, 55, "LENS") + bubble(10, 15, 230, ["It doesn't fit.", "By 1.3 millimeters."], 60, 140),
    person(60, 150, hat=True) + box(135, 160, 95, 55, "WASHERS", fill="#fff") + bubble(10, 15, 230, ["Is that a warning?", "No, it's Tuesday."], 60, 140),
    person(60, 150, arms="up") + '<text x="185" y="180" font-size="44" text-anchor="middle">&#9734;</text><circle cx="185" cy="166" r="38" fill="none" stroke="#999" stroke-width="10"/>' + bubble(10, 15, 230, ["Ten years later:", "why is it fuzzy?"], 60, 140),
])

FAMILY = strip([
    person(60, 150) + robot(180, 150) + bubble(10, 15, 230, ["Who was my", "great-grandmother?"], 60, 140),
    person(60, 150) + robot(180, 150, halo=True) + bubble(10, 15, 230, ["I can't help with", "human replication."], 180, 100),
    person(60, 150, arms="up") + robot(180, 150) + bubble(10, 15, 230, ["Her name was Mabel!", "She made PIE!"], 60, 140),
])

NINETEEN = strip([
    person(50, 150) + robot(180, 150) + bubble(10, 15, 230, ["Merge it, please.", "It's approved."], 50, 140),
    robot(45, 160) + robot(95, 160) + robot(145, 160) + robot(195, 160) + bubble(10, 15, 230, ["We've talked it over", "and there are 19 of us."], 145, 120),
    person(50, 150, arms="up") + robot(180, 150, relaxed=True) + bubble(10, 15, 230, ["Who invited them?", "Robot: a concern."], 50, 140),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics · Involves Anthropic",
   "headline": "Today's strips: three washers, one great-grandmother, and nineteen robots",
   "condensed": """Three strips about this morning's paper. The Deep Dive, The Machine Age and the Watchtower can explain them, if you need it. Disclosure: Anthropic makes Claude, and two of these are at Claude's expense. The artist is Claude. It's fine.""",
   "art": [(WASHERS, "Danbury, Connecticut, around 1980, with liberties."), (FAMILY, "Inspired by actual complaints. No actual Mabel was consulted."), (NINETEEN, "From a safety report, loosely. The artist could only fit four.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box",
   "condensed": """**Why did Hubble's mirror get such good grades?** It was marked by its own null corrector.

**What did the washer say to the lens?** "I'm only here to fill a gap."

**How do you know a lithography machine is confident?** It works well under water.

**Why did 91 go to therapy?** It thought it was prime, and then someone brought up its factors.

**What's a coelacanth's favorite saying?** "Reports of my death are 66 million years early."

**Why did the siphon win employee of the year?** It got over the hump and it never asked for power.

**What did William James say when he dropped the string?** "Well, there goes the habit of a lifetime."

**Why did the sump pump break up with the float?** It felt stuck.

**How did nineteen AI agents change a light bulb?** They didn't. They left a comment.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
