# The Deficit Desk, Sat Dec 26, 2026: reading for pleasure.

def readers(w=820, h=230):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for y, lab, n in ((50, "2004", 28), (140, "2023", 16)):
        out.append('<text x="30" y="%d" font-size="24" font-weight="bold">%s</text>' % (y + 34, lab))
        for i in range(50):
            cx = 120 + (i % 25) * 22; cy = y + 12 + (i // 25) * 28
            on = i < n / 2
            out.append('<rect x="%.1f" y="%.1f" width="15" height="21" fill="%s" stroke="#000" stroke-width="2"/>' % (cx, cy - 10, "#000" if on else "#fff"))
        out.append('<text x="690" y="%d" font-size="28" font-weight="bold">%d%%</text>' % (y + 36, n))
    out.append('<text x="410" y="222" font-size="17" font-style="italic" text-anchor="middle">Out of fifty Americans, the number who read for fun on an ordinary day</text></svg>')
    return "".join(out)

SECTION = {
 "name": "The Deficit Desk", "writer": "Dr. Fennel Steadfast",
 "intro": "Not a real doctor. Today's prescription is available at the library, and nobody will ask for your insurance.",
 "stories": [
  {"id": "reading", "label": "Reported · iScience, August 2025, UCL and University of Florida, via search summaries; advice by staff",
   "headline": "America's short on reading for fun. You're doing it right now, so this is mostly about the next book",
   "condensed": """**The number:** on an ordinary day in **2004**, about **28 percent** of Americans read something for pleasure. In **2023** it was **16 percent**. That's a fall of some 40 percent in twenty years, or around **3 percent a year**, steadily.

**How they know:** it comes from the American Time Use Survey, in which more than **236,000** people wrote down what they did all day. The work was done at University College London and the University of Florida.

**It isn't about paper.** They counted magazines, e-readers and **audiobooks** too.

**Who's lost the most:** Black Americans, people with less money or schooling, and people in the country far from a city. Only about **2 percent** of adults read with a child on a given day.

**What the study can't say:** why. Phones are the obvious suspect, and nobody's caught them in the act. Longer hours and shorter money are suspects as well.

**The cure, in brief:** a book you actually **like**, twenty minutes at the same time each day, and permission to **quit** the ones you don't.""",
   "art": [(readers(), "Each book is one person in fifty. Staff drawing from the study's figures.")],
   "full": [
    ("What's different about a book", """I could tell you that readers live longer, and there are studies that say something of the kind. I don't trust them much. People who have the time and health to read are different in a hundred ways to begin with.

So I'll stay with what you can check for yourself. A feed is a room where somebody new comes in every eight seconds and starts talking. A book is **one person**, who has thought about it for two years, talking to you in order. You have to hold on to what was said on page ten in order to enjoy page two hundred. Holding on is a skill. Like a squat, it gets easier if you do it and goes away if you don't.

People often tell me that they've "lost" the ability to read a long book. Mostly they haven't lost it. They're **out of condition**. Nobody who's been on the couch for ten years is surprised that the stairs are hard."""),
    ("A training plan, since that's how I think", """**Weeks one and two: easy and short.** Pick something you'd be slightly embarrassed to be seen with. A thriller, a western, a book about talking crabs. The aim's to remember that this is a **pleasure**. Ten minutes will do.

**Put it where the phone was.** If the phone sleeps in the kitchen and the book sleeps on the nightstand, you'll read. If it's the other way round, you won't. That isn't weakness. It's furniture.

**Weeks three and four: twenty minutes,** at the same hour. At an ordinary pace, 230 words a minute, twenty minutes is about 4,600 words. That's roughly **fifteen pages**. Every day for a year, it comes to about **eighteen** good-sized books. (Staff arithmetic, at 300 pages apiece.)

**The fifty-page rule.** Give a book fifty pages. If you're not glad to pick it up, put it down for good, with no guilt. The surest way to stop reading is to be stuck in the middle of something **improving**.

**Keep two going.** Have one for when you're sharp and one for when you're not."""),
    ("If your eyes or hands are busy", """An audiobook counts. The survey thinks so and so do I. There's a small difference in how well people hold on to **difficult** material when they can't stop and look back, so I'd take the philosophy on paper. For a story, a good narrator's a joy, and he'll do the dishes with you.

**Reading aloud** is the most neglected of the lot. Fifteen minutes to a child is worth more than any gadget in the wrapping paper. It works on grown people as well. Try a chapter after dinner. The first two minutes are awkward. Then somebody says "go on," and you're away."""),
    ("Where to find the next one", """The Pulse has a list today from seven hundred people who were only too pleased to be asked. That's the trick, really. Ask someone what they **loved**, and not what's good. And go to the library and wander. The whole place is set up so that you'll run into the thing you weren't looking for, and there isn't a soul in it trying to keep you there past closing."""),
   ],
   "sources": ["Study in iScience, August 2025: UCL News, University of Florida News, PubMed Central, ABC News, via search summaries. The 2 percent figure is from a news report", "Reading-pace arithmetic: staff, assuming about 300 words a page", "The training plan is Dr. Steadfast's opinion"]},
 ]}
