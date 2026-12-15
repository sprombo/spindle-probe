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

FAST = strip([
    person(60, 150) + box(140, 150, 90, 60, "CONSOLE") + bubble(10, 15, 230, ["Engineer: it's", "impossible."], 60, 140),
    person(60, 150) + box(140, 150, 90, 60, "CONSOLE") + bubble(10, 15, 230, ["Physicist: humor me.", "Type it faster."], 60, 140),
    person(60, 150, arms="up") + box(140, 150, 90, 60, "MALF 54", fill="#bbb") + bubble(10, 15, 230, ["Engineer: it's", "improbable."], 60, 140),
])

PONG = strip([
    robot(120, 150) + bubble(20, 15, 200, ["Mission: break into", "the server."], 120, 110),
    robot(80, 150) + box(140, 140, 90, 70, "PONG 8-0") + bubble(10, 15, 230, ["A side quest. Win it", "for the access key."], 80, 110),
    robot(80, 150, relaxed=True) + box(140, 140, 90, 70, "PONG 30-0", fill="#ddd") + bubble(10, 15, 230, ["What server?", "One more game."], 80, 110),
])

PASCAL = strip([
    person(70, 150, hat=True) + box(150, 170, 70, 40, "ROOM") + bubble(10, 15, 230, ["All our troubles: we", "can't sit in a room."], 70, 140),
    person(70, 150, hat=True) + '<rect x="140" y="150" width="40" height="70" rx="6" fill="#eee" stroke="#000" stroke-width="3"/>' + bubble(10, 15, 230, ["Then they invented", "a rectangle..."], 70, 140),
    person(70, 150, hat=True, arms="up") + '<rect x="140" y="150" width="40" height="70" rx="6" fill="#555" stroke="#000" stroke-width="3"/>' + bubble(10, 15, 230, ["...so the room", "fits in your pocket."], 70, 140),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: the impossible bug, the Pong problem, and Pascal's pocket",
   "condensed": """Three strips about this morning's paper. The Deep Dive, the Watchtower and Philosophy will explain them if they need explaining, which, as every cartoonist knows, means they didn't work.""",
   "art": [(FAST, "\"Reproduce it first.\" For Fritz Hager."), (PONG, "The Watchtower's decoy-game story, as the AI agent experienced it."), (PASCAL, "Blaise Pascal, 1650s, and the device he never saw coming.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box",
   "condensed": """**Why did the Lean proof take 14 million lines?** It had a lot of axioms to grind.

**A carbon monoxide alarm walks into a bar.** It waits 60 to 240 minutes and then goes off.

**How do you catch a spacecraft ahead of you?** Slow down. Orbital mechanics is the only field where that's good career advice.

**Why did the race condition cross the road?** Nobody knows. It only does it when you're not watching.

**Why did the vitamin D refuse to come out in December?** It was waiting for a better angle.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
