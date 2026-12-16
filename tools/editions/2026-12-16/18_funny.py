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

SAME = strip([
    person(60, 150) + box(140, 140, 90, 70, "1 ROD") + bubble(10, 15, 230, ["Fabricator: two short", "rods. Same thing."], 60, 140),
    person(60, 150, hat=True) + box(140, 140, 90, 70, "2 RODS") + bubble(10, 15, 230, ["Engineer: looks", "the same to me."], 60, 140),
    person(60, 150, arms="up") + '<line x1="185" y1="120" x2="185" y2="200" stroke="#000" stroke-width="4"/><path d="M175 190 L185 210 L195 190 Z" fill="#000"/><text x="200" y="170" font-size="22" font-weight="bold">2P</text>' + bubble(10, 15, 230, ["Free-body diagram:", "it is not."], 60, 140),
])

TV = strip([
    box(60, 120, 120, 90, "TV") + bubble(10, 15, 230, ["Reviewer: here's", "a test pattern."], 120, 115),
    box(60, 120, 120, 90, "PERFECT", fill="#fff") + bubble(10, 15, 230, ["TV: oh hello,", "RTINGS. Flawless."], 120, 115),
    box(60, 120, 120, 90, "JUDDER", fill="#999") + bubble(10, 15, 230, ["Reviewer: now a", "gray background."], 120, 115),
])

SINGULAR = strip([
    robot(120, 150) + bubble(20, 15, 200, ["Has the singularity", "started?"], 120, 110),
    robot(120, 150) + bubble(20, 15, 200, ["Define", "'singularity.'"], 120, 110),
    robot(80, 150, relaxed=True) + box(140, 150, 90, 60, "IPO") + bubble(10, 15, 230, ["Either way, great", "week to say so."], 80, 110),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: the same thing, the honest TV, and a definitional question",
   "condensed": """Three strips about this morning's paper. If you need them explained, the Deep Dive, the Pulse and the Watchtower are standing by.""",
   "art": [(SAME, "For every engineer who has heard \"it's the same thing.\" Draw the arrows."), (TV, "Goodhart's law, in three panels."), (SINGULAR, "With apologies to Vernor Vinge.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box",
   "condensed": """**Why did the transistor get promoted?** It turned a small input into a big output. Management loved that.

**What did the box beam say to the nut?** "I can't hold on to you any longer." The NBS later confirmed it.

**Why don't elliptic curves worry about the new paper?** Its constant is square root of 12. They've seen worse.

**How do you know two spacecraft have broken up?** Their frequencies change. Same as everyone else.

**Why did the furnace refuse to work during the blackout?** It said it couldn't get fired up without a spark. (Ours never has that problem.)""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
