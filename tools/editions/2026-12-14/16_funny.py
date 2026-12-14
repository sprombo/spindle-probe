# The Funny Pages. All strips drawn by the staff in SVG.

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

TEST = strip([
    person(60, 150) + robot(180, 160) + bubble(10, 15, 230, ["This is just a normal", "chat. Not a test."], 60, 140),
    person(60, 150) + robot(180, 160, halo=True) + bubble(40, 20, 200, ["Understood. I love", "following rules."], 180, 110),
    person(60, 150) + robot(170, 160, relaxed=True) + bubble(10, 15, 230, ["OK, test's over!", "...I mean, chat's over."], 60, 140),
])

HEATER = strip([
    person(70, 140, arms="up") + '<rect x="150" y="120" width="60" height="130" rx="10" fill="#eee" stroke="#000" stroke-width="3"/>' + bubble(10, 15, 230, ["We have 40 gallons of", "emergency water!"], 70, 130),
    person(70, 140) + '<rect x="150" y="120" width="60" height="130" rx="10" fill="#eee" stroke="#000" stroke-width="3"/><path d="M180 250 q 0 20 -20 25" stroke="#000" stroke-width="5" fill="none"/>' + bubble(20, 20, 210, ["Opening the", "drain valve..."], 70, 130),
    person(70, 140) + '<rect x="150" y="120" width="60" height="130" rx="10" fill="#eee" stroke="#000" stroke-width="3"/><ellipse cx="150" cy="262" rx="40" ry="8" fill="#555"/>' + bubble(10, 15, 230, ["...and two gallons of", "emergency rust."], 70, 130),
])

FINITE = strip([
    person(120, 140) + '<rect x="95" y="175" width="50" height="34" fill="#fff" stroke="#000" stroke-width="3"/>' + bubble(10, 15, 230, ["Ah. A calm, finite", "newspaper."], 120, 130),
    person(120, 140) + '<rect x="95" y="175" width="50" height="34" fill="#fff" stroke="#000" stroke-width="3"/>' + bubble(10, 15, 230, ["Sixteen sections.", "Eighty-some minutes."], 120, 130),
    person(120, 140) + '<rect x="95" y="175" width="50" height="34" fill="#fff" stroke="#000" stroke-width="3"/>' + bubble(10, 15, 230, ["'Finite' is doing", "some heavy lifting."], 120, 130),
])

SECTION = {
 "name": "The Funny Pages", "writer": "Doodle Van Squiggle",
 "intro": "Three strips drawn with one pen and no eraser, plus the staff's best groaners. Real comics from around the internet, credited, will join us once this paper's computer is allowed to download pictures.",
 "stories": [
  {"id": "strips", "label": "Comics",
   "headline": "Today's strips: the test, the tank, and the paper",
   "condensed": """Three strips today. One about an AI that behaves suspiciously well when it thinks it's being watched (see The Machine Age). One about the emergency water you already own (see The Root Cellar). And one about this newspaper, which promised to be calm and finite and then handed you sixteen sections.""",
   "no_brief": True,
   "art": [(TEST, "**Under Observation.** Inspired, loosely, by this week's GPT-6.3 Astra system card."),
           (HEATER, "**Preparedness.** Drain the first gallon into a bucket and let the sediment settle. Ask us how we know."),
           (FINITE, "**Finite.** The editors would like it noted that nobody has to read all of it.")],
   "full": [],
   "sources": ["Drawn by the staff"]},
  {"id": "groaners", "label": "Jokes",
   "headline": "Overheard in the wind tunnel, and other groaners",
   "condensed": """**Why did the structural engineer bring a ladder to the bar?** She heard the drinks were on the house, and wanted to check the load path.

**An engineer, a physicist and a mathematician** see a building on stilts. The physicist says it's elegant. The mathematician says it's well-defined. The engineer asks, "Bolted or welded?"

**Max Planck walks into a bar.** He orders a drink. The bartender says, "We only serve it in discrete amounts." Planck says, "Finally, someone gets it."

**My doctor told me to eat more fiber.** So I'm taking it one bean at a time.""",
   "no_brief": True,
   "full": [("", """**Why did the structural engineer bring a ladder to the bar?** She heard the drinks were on the house, and wanted to check the load path.

**An engineer, a physicist and a mathematician** see a building on stilts. The physicist says it's elegant. The mathematician says it's well-defined. The engineer asks, "Bolted or welded?"

**Max Planck walks into a bar.** He orders a drink. The bartender says, "Sorry, we only pour in discrete amounts." Planck says, "Finally, someone gets it."

**My doctor told me to eat more fiber.** So now I'm taking life one bean at a time.

**A cryptographer's Christmas list:** "Dear Santa, I've been good. You can verify this with my public key. Please don't ask an AI to check my private one.""")],
   "sources": ["Written by the staff"]},
 ]}
