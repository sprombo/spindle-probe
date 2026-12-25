# The Deficit Desk, Fri Dec 25, 2026: eating together.

def meals(w=820, h=190):
    """26 percent of people, 2023; and the 2003 level implied by a 53% rise (17%)."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for r, (lab, n) in enumerate((("2003", 17), ("2023", 26))):
        y = 48 + r * 80
        out.append('<text x="60" y="%d" font-size="21" text-anchor="end">%s</text>' % (y + 7, lab))
        for i in range(50):
            out.append('<circle cx="%d" cy="%d" r="5.4" fill="%s" stroke="#000" stroke-width="1.5"/>' % (84 + (i % 25) * 22, y - 9 + (i // 25) * 20, "#000" if i < n / 2.0 else "#fff"))
        out.append('<text x="645" y="%d" font-size="19">about %d in 100</text>' % (y + 7, n))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Deficit Desk", "writer": "Dr. Fennel Steadfast",
 "intro": "What Americans are short on, and what to do about it. Today: company at the table. It's a good day to top up.",
 "stories": [
  {"id": "meals", "label": "Shortage · Shared meals",
   "headline": "One American in four ate every meal alone yesterday",
   "condensed": """**The shortage:** in 2023, about **26 percent** of Americans told a national time survey that they'd eaten **all** of the previous day's meals alone. That's up **53 percent** since 2003. Among people aged 18 to 24 the rise is steeper still, about **90 percent**.

**Why it may matter:** researchers for the 2025 __World Happiness Report__ compared data from **142 countries**. How often people **shared meals** went along with how satisfied they were with their lives about as closely as **income** did, or having a job.

**What that doesn't prove:** that dinner makes you happy. Happy people get asked to dinner. One of the authors said he'd bet it runs **both ways**. So would I.

**The dose:** nobody's worked one out, and I won't make one up. A sensible aim is **one more shared meal a week** than you're having now.

**The rule that does the work:** same people, same day, bad food allowed.""",
   "art": [(meals(), "Every meal alone the day before. Each dot is two people in a hundred, rounded. The 2003 figure is worked back from the reported 53 percent rise. Staff drawing.")],
   "full": [
    ("What a table does that a phone call doesn't", """Consider how a meal's put together. It has a **length**, so nobody has to decide when to leave. It gives your hands something to do. It gives everyone something to look at other than each other. Silences aren't awkward, because somebody's chewing. You couldn't design a better machine for getting two tired people to say what's on their minds, and nobody did design it.

There's also the plain matter of doing the same thing at the same time. People who eat from the same dish have been shown in small experiments to cooperate better afterward. I'd not lean on those studies too hard. But every culture on record that wanted to make peace, marry off a daughter or bury a grandfather has laid a table. That's a large sample."""),
    ("Why it slipped", """The report's authors point to more people **living alone**, odd working hours and working from home. They looked for the smartphone's fingerprints and **didn't find** a clear link in the timing, which surprised me, and I report it for that reason.

What's missing is mostly **default**. A shared meal used to happen unless you prevented it. Now it won't unless you arrange it, and arranging takes the kind of energy people haven't got at six in the evening."""),
    ("How to put it back", """**Fix the day.** "We should have dinner" is a wish. "Soup on Thursdays" is a habit. Nobody has to be invited twice.

**Lower the bar until you'd be embarrassed to tell your mother.** Chili from a can. Frozen pizza. The guest who sees your kitchen in a state feels promoted, not insulted.

**Eat with someone at work once a week,** away from the desk.

**If you live alone,** an outing with regulars counts: the counter at the same diner, the church supper, the bowling league with its terrible nachos. So does eating while on the phone with somebody who's eating, too. It's second best. Second best is a lot better than the sink.

**And if somebody near you is likely eating alone today,** a plate with foil on it is the oldest prescription I know. Stay ten minutes. The plate's the excuse."""),
   ],
   "sources": ["World Happiness Report 2025, chapter on sharing meals, as reported by Axios, UCL, the Harvard Gazette and The Conversation, via search summaries", "The 2003 figure of about 17 percent is staff arithmetic (26 divided by 1.53)", "Food-sharing and cooperation experiments: mentioned from general knowledge, not re-checked today"]},
 ]}
