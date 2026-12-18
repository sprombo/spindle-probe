# The Funny Pages, Fri Dec 18, 2026. Staff SVG strips (helpers copied from
# the Dec 17 edition) and original jokes.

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



GERTIE = strip([
    person(60, 150) + box(140, 150, 90, 40, "DECK") + bubble(10, 15, 230, ["Engineer: thinner", "deck, lower cost!"], 60, 140),
    person(60, 150, hat=True) + '<g transform="rotate(-15 185 170)">' + box(140, 150, 90, 40, "DECK") + '</g>' + bubble(10, 15, 230, ["Wind: I have a", "small suggestion."], 60, 140),
    person(60, 150, arms="up") + '<g transform="rotate(30 185 170)">' + box(140, 150, 90, 40, "DECK") + '</g>' + bubble(10, 15, 230, ["Textbook, 50 years", "later: resonance!"], 60, 140),
])

EXPERTS = strip([
    robot(120, 150) + bubble(20, 15, 200, ["I have 95 billion", "parameters."], 120, 110),
    robot(120, 150, relaxed=True) + bubble(20, 15, 200, ["Only 7 billion", "are working."], 120, 110),
    person(60, 150) + bubble(10, 15, 230, ["Engineer: so it's", "a normal office."], 60, 140),
])

BLINK = strip([
    person(60, 150) + box(150, 60, 60, 60, "ON") + bubble(10, 15, 230, ["Sunday, 2 p.m.:", "lights blink."], 60, 140),
    person(60, 150) + box(150, 60, 60, 60, "ON?") + bubble(10, 15, 230, ["Blink. Blink.", "(The recloser tries.)"], 60, 140),
    person(60, 150, arms="up") + box(150, 60, 60, 60, "OFF", fill="#555") + bubble(10, 15, 230, ["Good thing I found", "the headlamp Friday."], 60, 140),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: a slender bridge, a lazy model, and Sunday afternoon",
   "condensed": """Three strips about this morning's paper. The Deep Dive, Shop Talk and the Root Cellar can explain them, if you need it.""",
   "art": [(GERTIE, "It was flutter. It was always flutter."), (EXPERTS, "Mixture of experts, as seen from the break room."), (BLINK, "Three blinks and you're out. Charge the battery bank Saturday.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box",
   "condensed": """**Why did Galloping Gertie fail her physics exam?** She kept twisting the question.

**What did the recloser say on its third try?** "I'm out."

**Why don't mixture-of-experts models ever get lonely?** There's always someone in the next layer.

**What did Lady Philosophy tell Fortune's wheel?** "You're going around in circles."

**Why did Piltdown Man get caught?** He couldn't keep his story straight, or his teeth.

**How does a power line apologize after a windstorm?** It says it was just a little out of line.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
