# The Funny Pages, Sat Dec 19, 2026. Staff SVG strips (helpers copied from
# the Dec 18 edition) and original jokes.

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

TANK = strip([
    person(60, 150) + box(140, 120, 100, 70, "TANK") + bubble(10, 15, 230, ["It's leaking!", ""], 60, 140),
    person(60, 150, hat=True) + box(140, 120, 100, 70, "TANK", fill="#777") + bubble(10, 15, 230, ["Fixed it.", "Painted it brown."], 60, 140),
    person(60, 150, arms="up") + box(140, 120, 100, 70, "...", fill="#555") + bubble(10, 15, 230, ["Engineer: did you", "test it with WATER?"], 60, 140),
])

BIN = strip([
    person(60, 150) + box(150, 150, 60, 60, "BIN") + bubble(10, 15, 230, ["Gusts to 65?", "The bin's fine."], 60, 140),
    person(60, 150, arms="up") + box(190, 60, 60, 60, "BIN") + bubble(10, 15, 170, ["Hey!"], 60, 140),
    person(60, 150) + bubble(10, 15, 230, ["Shop Talk says:", "v squared. Noted."], 60, 140),
])

REFUSE = strip([
    person(60, 150) + bubble(10, 15, 230, ["Help me count", "blood cells?"], 60, 140),
    robot(120, 150) + bubble(20, 15, 200, ["[bio]"], 120, 110),
    person(60, 150, arms="up") + robot(190, 150, halo=True) + bubble(10, 15, 230, ["Can you say why?", "Robot: [bio]"], 60, 140),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: a brown tank, a flying bin, and a very cautious robot",
   "condensed": """Three strips about this morning's paper. The Deep Dive, Shop Talk and the Watchtower can explain them, if you need it.""",
   "art": [(TANK, "Boston, 1915, approximately."), (BIN, "Sparks, this afternoon, probably."), (REFUSE, "The robot is drawn by the staff, who is also the robot. Disclosure: Anthropic makes Claude.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box",
   "condensed": """**Why was the 1919 tank so hard to sue?** Everyone said the case was a sticky one.

**What did the molasses say to the rescuers?** "I'm not going anywhere. Neither are you."

**Why did the elliptic curve break up with the straight line?** Every time they met, there was a third point.

**How does the wind apologize?** It blows it off.

**Why did Epicurus skip the buffet?** He had a little pot of cheese at home, and that was plenty.

**What did the potato say to the potassium?** "You complete me. Also, you're in me."

**Why did the reactor team write on the wall in chalk?** They wanted their names to have a half-life.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
