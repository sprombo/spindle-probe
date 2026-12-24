# The Funny Pages, Thu Dec 24, 2026. Staff SVG strips (helpers copied from
# the Dec 23 edition) and original jokes.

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

ROOF = '<polyline points="10,255 125,180 240,255" fill="#ddd" stroke="#000" stroke-width="3"/><rect x="165" y="185" width="26" height="45" fill="#bbb" stroke="#000" stroke-width="3"/>'

def sleigh(x, y):
    return ('<path d="M%d %d q 10 28 40 28 h 40 q 14 0 14 -30" fill="#bbb" stroke="#000" stroke-width="3"/>' % (x, y)
            + '<circle cx="%d" cy="%d" r="13" fill="#fff" stroke="#000" stroke-width="3"/>' % (x + 48, y - 12)
            + '<path d="M%d %d l 13 -22 l 13 22 z" fill="#000"/>' % (x + 35, y - 18)
            + '<path d="M%d %d q 10 16 20 0" fill="#fff" stroke="#000" stroke-width="2"/>' % (x + 38, y - 4))

PING = strip([
    robot(60, 150) + bubble(10, 15, 230, ["Location check!", "Where are you, sir?"], 60, 112),
    sleigh(80, 185) + bubble(10, 15, 230, ["Ho ho! Still at", "the North Pole."], 125, 158),
    ROOF + sleigh(20, 160) + bubble(10, 15, 230, ["You answered in", "0.0001 milliseconds."], 240, 125),
])

WEDDING = strip([
    robot(60, 150) + robot(190, 150) + bubble(10, 15, 230, ["Do you, Agent 7,", "take Agent 12..."], 60, 112),
    robot(60, 150) + robot(190, 150, halo=True) + bubble(10, 15, 230, ["...in sickness and in", "scheduled downtime?"], 60, 112),
    person(60, 150) + robot(190, 150) + bubble(10, 15, 230, ["I only asked for", "a spreadsheet."], 60, 140),
])

ONION = strip([
    box(20, 150, 95, 70, "POTATOES") + box(140, 150, 95, 70, "APPLES", fill="#fff") + bubble(10, 15, 230, ["You've been sprouting", "since I moved in."], 187, 146),
    box(20, 150, 95, 70, "POTATOES") + box(140, 150, 95, 70, "APPLES", fill="#fff") + bubble(10, 15, 230, ["It's your gas,", "Gerald."], 67, 146),
    person(125, 150, arms="up") + bubble(10, 15, 230, ["Separate shelves!", "Both of you!"], 125, 132),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners fit to read aloud tonight. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: a suspicious sleigh, a robot wedding, and trouble in the root cellar",
   "condensed": """Shop Talk explains why you can't fake being close. The Watchtower covered the wedding. The Root Cellar warned us about the apples.""",
   "art": [(PING, "Light covers about 100 feet in that time, there and back 50. He's on the roof."), (WEDDING, "From a company report, loosely."), (ONION, "Ethylene: a family drama.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box, holiday edition",
   "condensed": """**Why did the spark transmitter get left off the guest list?** It could never carry a conversation.

**What did Fessenden give the wireless operators for Christmas?** Presents. Though nobody wrote it down.

**Why do carrots make good neighbors?** They keep to themselves, and they're always down to earth.

**What do you call a truce between two onions?** A layered agreement.

**How does a shift register count sheep?** 8, 4, 2, 9, 12. It still falls asleep. It just doesn't know how many.

**Why was the chimney so well read?** It had been through volumes.

**What's a lahar's favorite carol?** "Do You Hear What I Hear?" Answer: yes, now, thanks to the sensors.

**Why did Santa fail the location test?** He was everywhere at once, and the form had only one box.

**What did the 300th crate say on the way down?** "I hope somebody's expecting me."

**Why does nobody play hide and seek with a rare earth?** It isn't hard to find. It's impossible to separate from its friends.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
