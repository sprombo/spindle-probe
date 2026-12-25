# The Funny Pages, Fri Dec 25, 2026. Staff SVG strips (helpers copied from
# the Dec 24 edition) and original jokes.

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

def lander(x, y, n=3):
    out = []
    for dx, dy in ((-34, 0), (0, -30), (34, 0), (0, 30))[:n]:
        out.append('<circle cx="%d" cy="%d" r="17" fill="#777" stroke="#000" stroke-width="2"/>' % (x + dx, y + dy))
    out.append('<circle cx="%d" cy="%d" r="19" fill="#bbb" stroke="#000" stroke-width="3"/>' % (x, y))
    return "".join(out)

GROUND = '<path d="M0 235 Q60 222 125 233 T247 230" fill="none" stroke="#000" stroke-width="3"/>'

DOG = strip([
    GROUND + lander(125, 185) + bubble(10, 15, 230, ["Hello, Earth!", "I made it!"], 125, 140),
    GROUND + lander(125, 185) + bubble(10, 15, 230, ["Hello? Is this", "thing on?"], 125, 140),
    GROUND + lander(90, 185) + robot(205, 125) + bubble(10, 10, 175, ["Sir, you're on", "mute."], 192, 92),
])

RIVER = strip([
    person(125, 150, hat=True) + bubble(10, 15, 230, ["Men! Tonight we", "cross the Delaware!"], 125, 128),
    person(60, 150) + person(190, 150, hat=True) + bubble(10, 15, 230, ["Flow's 2.5 times the", "permitted limit, sir."], 60, 132),
    person(60, 150, arms="up") + person(190, 150, hat=True) + bubble(10, 15, 230, ["Fine. Tell the Hessians", "it's a rain date."], 190, 128),
])

BEANS = strip([
    person(60, 150) + box(140, 165, 90, 60, "BLANKETS") + bubble(10, 15, 230, ["Are the beans", "done yet?"], 60, 132),
    person(60, 150) + box(140, 165, 90, 60, "BLANKETS") + bubble(10, 15, 230, ["(They were resting.)", ""], 185, 162),
    person(60, 150, arms="up") + box(140, 165, 90, 60, "BLANKETS") + bubble(10, 15, 230, ["Now they're not.", "Shut the lid, Dave."], 185, 162),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips, one pen, no eraser. Also a set of groaners suitable for reading aloud to people who can't leave the table.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: a dog on mute, a rain date, and beans that want to be left alone",
   "condensed": """The Deep Dive explains the first, Shop Talk the second, and The Root Cellar the third. None of them will help.""",
   "art": [(DOG, "Eleven years, by the way."), (RIVER, "History turns on small things, and so do permits."), (BEANS, "Every time you look, it costs you twenty minutes. So they say.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "jokes", "label": "Jokes",
   "headline": "The groaner box, Christmas Day",
   "condensed": """**Why was the lander so quiet at dinner?** It had one too many plates on its lap.

**What did the river say to General Washington?** "You again?"

**Why did the concrete wall go to a therapist?** It couldn't stand on its own, and everybody kept telling it that it looked finished.

**What's a haybox's favorite carol?** "Let Nothing You Dismay." Second choice: "Silent Night," with the lid on.

**Why did the snowflake change its mind at 5,100 feet?** It had a meltdown.

**What did the otter say when it got to the Bronx?** "You should've seen the last hundred years of traffic."

**How do you know a bead has met someone special?** It stops spinning so fast.

**Why don't comets come to Christmas dinner?** They do. You just have to hold the seat for seventy-six years.

**What's the difference between a salary floor and a kitchen floor?** By this evening, nobody'll be able to find the kitchen floor.

**What did the first website say to the second website?** Nothing for a while. It was the only one.""",
   "full": [],
   "sources": ["Written by the staff"]},
 ]}
