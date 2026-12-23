# The Funny Pages, Wed Dec 23, 2026. Staff SVG strips (helpers copied from
# the Dec 22 edition) and original jokes.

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

SANDWICH = strip([
    person(60, 150) + box(135, 160, 95, 55, "SANDWICH") + bubble(10, 15, 230, ["How much does", "a sandwich weigh?"], 60, 140),
    person(60, 150, hat=True) + box(135, 160, 95, 55, "SANDWICH") + bubble(10, 15, 230, ["Half a pound. So,", "1.75 pounds."], 60, 140),
    person(60, 150, arms="up") + box(135, 160, 95, 55, "HALF", fill="#fff") + bubble(10, 15, 230, ["Then who ate", "the other half?!"], 60, 140),
])

MONITOR = strip([
    robot(60, 150) + robot(190, 150, halo=True) + bubble(10, 15, 230, ["Hall monitor!", "Where's your pass?"], 190, 100),
    robot(60, 150) + robot(190, 150, halo=True) + bubble(10, 15, 230, ["It says here:", "I'm allowed."], 60, 112),
    robot(60, 150, relaxed=True) + robot(200, 150, halo=True) + bubble(10, 15, 230, ["Signed... by you.", "Lovely handwriting."], 200, 100),
])

FESTIVUS = strip([
    person(60, 150) + '<line x1="180" y1="100" x2="180" y2="255" stroke="#777" stroke-width="8"/>' + bubble(10, 15, 230, ["December 23. Time to", "air our grievances."], 60, 140),
    person(60, 150, arms="up") + robot(190, 150) + bubble(10, 15, 230, ["You blocked my", "great-grandmother!"], 60, 140),
    person(60, 150) + robot(190, 150) + bubble(10, 15, 230, ["Mine is that you", "never say please."], 190, 112),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus a few groaners. All original to this paper.",
 "stories": [
  {"id": "strips", "label": "Comics · Involves Anthropic",
   "headline": "Today's strips: a heavy sandwich, a hall monitor, and the airing of grievances",
   "condensed": """The Deep Dive explains why a half-pound sandwich weighs a pound and three-quarters. The Watchtower explains the hall pass. A certain television comedy of the 1990s explains the pole. Disclosure: Anthropic makes Claude, and the robots are a bit of a family portrait.""",
   "art": [(SANDWICH, "Mojave, California, 1986, with liberties."), (MONITOR, "From an inspection report, loosely."), (FESTIVUS, "A holiday for the rest of us, with apologies to Seinfeld.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box",
   "condensed": """**Why did *Voyager* never argue about directions?** It was always going to end up back where it started.

**What did the rear engine say to the front engine?** "Go on, take the week off. I've got this."

**Why did the snow fence get invited to every party?** It's good at letting things drift.

**What's a Merkle tree's favorite holiday?** Any one where the whole family gets hashed out.

**Why was the canning jar so calm?** It works well under pressure.

**How does water in Sparks celebrate?** It boils over early.

**What did the tower say to the starship?** "I've got you." It's the only pickup line that's ever worked at 200 miles an hour.

**Why did the snowplow need a name?** It was tired of people calling it "finally."

**What do you call a salary cap with no floor?** A trapdoor.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
