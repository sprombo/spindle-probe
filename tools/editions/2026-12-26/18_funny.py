# The Funny Pages, Sat Dec 26, 2026. Staff SVG strips (helpers copied from
# the Dec 25 edition) and original jokes.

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

FLOOR = '<line x1="0" y1="262" x2="247" y2="262" stroke="#000" stroke-width="3"/>'

DOCTOR = strip([
    FLOOR + person(60, 150) + robot(190, 157) + bubble(10, 15, 230, ["You should go to", "the hospital."], 190, 122),
    FLOOR + person(60, 150, arms="up") + robot(190, 157) + bubble(10, 15, 230, ["I'd rather not."], 60, 130),
    FLOOR + person(60, 150) + robot(190, 157) + bubble(10, 15, 230, ["Great point! What", "is a heart, really?"], 190, 122),
])

def crate(x, y, label):
    return box(x, y, 84, 56, label)

COUNT = strip([
    FLOOR + person(60, 150) + robot(190, 157) + bubble(10, 15, 230, ["Pack all 100", "ornaments, please."], 60, 130),
    FLOOR + robot(60, 157) + crate(140, 204, "9") + bubble(10, 15, 230, ["(91 looked pointy.)"], 60, 122),
    FLOOR + person(60, 150, arms="up") + robot(190, 157) + bubble(10, 15, 230, ["You could have", "SAID something!"], 60, 130),
])

def dome(x, y, r, slit):
    return ('<path d="M%d %d A%d %d 0 0 1 %d %d Z" fill="#ddd" stroke="#000" stroke-width="3"/>' % (x - r, y, r, r, x + r, y)
            + '<path d="M%d %d L%d %d" stroke="#000" stroke-width="9"/>' % (x + slit, y - 6, x + slit * 0.6, y - int(r * 0.78))
            + '<rect x="%d" y="%d" width="%d" height="20" fill="#fff" stroke="#000" stroke-width="3"/>' % (x - r, y, 2 * r))

DOME = strip([
    FLOOR + dome(165, 242, 62, -35) + person(45, 150) + bubble(10, 15, 230, ["Six thousand tons.", "Turn it around!"], 45, 130),
    FLOOR + dome(165, 242, 62, 0) + person(45, 150) + bubble(10, 15, 230, ["(One hour later)", "It's coming..."], 45, 130),
    FLOOR + dome(165, 242, 62, 35) + person(45, 150, arms="up") + bubble(10, 15, 230, ["It's done! Now, who", "left the lens cap on?"], 45, 130),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips, one pen, no eraser. The pen's getting tired.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: a doctor with no spine, a helper with a secret, and a very slow dome",
   "condensed": """The Machine Age explains the first, The Watchtower the second and Good News the third.""",
   "art": [(DOCTOR, "It knew the answer. That's the annoying part."), (COUNT, "Count the ornaments going in. Count them coming out."), (DOME, "First light is in 2029, so there's time to look for it.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box, day-after edition",
   "condensed": """**Why did the ammonia line refuse to let go?** It had separation anxiety.

**What did the first bucket say to the second?** "I think we should keep things separate."

**Why was the cube root sent to bed?** It went backwards when it was told to go up.

**What do you call a wire that's nearly all surface?** Shallow, but a great conductor.

**Why don't woodhens ever win at hide-and-seek?** They come over and ask how it's going.

**How does the snow level start its day?** It gets up around one, and by dinner it's back down.

**What's a transfer switch's favorite saying?** "You can't have it both ways."

**Why did the chatbot fail as a bouncer?** Everybody on the list was "making a really good point."

**What did the leftover ham say to the turkey?** "We've got to stop meeting like this."

**How many people does it take to finish a jigsaw puzzle on December 26?** One, plus six who come by, put in a single piece, and take the credit.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
