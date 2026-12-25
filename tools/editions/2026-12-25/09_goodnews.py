# Good News, Fri Dec 25, 2026. Search summaries.

def janus(w=820, h=240):
    """Free bead spins fast (quick blink), loaded bead spins slowly."""
    import math
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for y, lab, per, load in ((70, "bare bead: quick flicker", 46, False), (175, "bead with a passenger: slow flicker", 150, True)):
        out.append('<circle cx="70" cy="%d" r="30" fill="#fff" stroke="#000" stroke-width="3"/><path d="M70 %d A30 30 0 0 1 70 %d Z" fill="#000"/>' % (y, y - 30, y + 30))
        if load:
            out.append('<circle cx="112" cy="%d" r="15" fill="#aaa" stroke="#000" stroke-width="2"/><circle cx="28" cy="%d" r="13" fill="#aaa" stroke="#000" stroke-width="2"/>' % (y - 10, y + 12))
        pts = " ".join("%.1f,%.1f" % (180 + i, y + 5 - 24 * math.sin(2 * math.pi * i / per)) for i in range(0, 601, 2))
        out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="2.5"/>' % pts)
        out.append('<text x="180" y="%d" font-size="18">%s</text>' % (y - 32, lab))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Good News", "writer": "Penny Brightside",
 "intro": "A blood test that watches for blinking, a disease that kills a tenth as many children as it used to, and an otter with excellent timing.",
 "stories": [
  {"id": "janus", "label": "Reported · University of Notre Dame, Futurity, via search summaries; early-stage; HN read directly",
   "headline": "Ten microliters of blood, one hour, and a bead that blinks more slowly if you're ill",
   "condensed": """**The news:** a team at **Notre Dame** led by the chemical engineer **Hsueh-Chia Chang** has built a test that looks for signs of four diseases in a tiny sample of blood, about **10 microliters**: **colorectal cancer**, **pancreatic cancer**, **glioblastoma** (a brain cancer) and **Alzheimer's**. It takes about an **hour**.

**How well it did:** in a blind trial on **87 samples**, it was **90 to 99 percent** accurate at telling whether each disease was there.

**Why those four:** they're mostly found **late**. Pancreatic cancer especially gives almost no warning.

**Now the cold water, because you deserve it.** Eighty-seven samples is a small number. A test that does beautifully on a few dozen vials in a laboratory can stumble when it's turned on a healthy crowd. It isn't approved, and you can't ask for it.

**And no, it isn't Theranos.** Everyone says it. The difference is that this one has a **published method** that other labs can try to repeat.""",
   "art": [(janus(), "The trick in one picture. Weigh a bead down and it tumbles more slowly. Staff drawing.")],
   "full": [
    ("A scale made of blinking", """Your cells are forever shedding tiny bubbles of fat called **exosomes**. Each carries a few proteins from the cell it came from, like a coat with a name sewn in the collar. A tumor's bubbles wear a tumor's coat. The trouble is spotting a few of those among billions of others.

The Notre Dame trick is lovely. They use beads about a thousandth of a millimeter across, glowing dye all over and **metal on one half**. They're called Janus beads, after the Roman god with two faces. Floating in water, a bead that small gets knocked about by the water's own molecules and tumbles constantly. When its bright side faces the camera, you see it. When its metal side does, you don't. So it **blinks**.

Now coat the bead with something that grabs only the coat you're looking for. If a bubble sticks, the bead is bulkier and drags in the water, so it tumbles **more slowly**. Watch for slow blinkers and count them. You haven't measured the bubble at all. You've noticed that somebody's dancing with a partner."""),
    ("Why 95 percent accurate isn't as good as it sounds", """Suppose a test catches 95 of every 100 sick people and wrongly alarms only 5 of every 100 healthy ones. Now give it to **10,000** people, of whom **10** have the disease. It'll find 9 or 10 of them. It'll also frighten about **500** who are fine. (Staff arithmetic with round numbers.) So a positive result would mean you **probably** don't have it.

That's the wall every early-detection test runs into. The way around it is to use it first on people already at high risk, or to have a second, different test waiting behind it. Quick and cheap makes that possible, which is why an hour and ten microliters matter."""),
   ],
   "sources": ["University of Notre Dame via PR Newswire (Nov 24, 2026) and Futurity; Yahoo; Primary; via search summaries. One report ties it to a Nature Biomedical Engineering paper", "Hacker News item 51035653 comments, read directly, for an expert description of the beads", "Screening arithmetic: staff illustration, not this test's figures"]},

  {"id": "measles", "label": "Confirmed · WHO, UN News, Gavi, Nov 27, 2026, via search summaries",
   "headline": "Measles deaths are the lowest ever counted. The vaccine has saved some 60 million lives this century. There's a catch, and it's us",
   "condensed": """**The number:** the World Health Organization estimates that **72,000** people died of measles in 2025. That's down **91 percent** since 2000, and the lowest on record.

**What did it:** the vaccine. The WHO credits it with saving **more than 60 million lives** in those years. For scale, that's roughly the population of Italy.

**The catch:** about **29 million** children are unprotected or only half protected. Around **84 percent** get a first dose and **77 percent** a second. Because measles spreads so easily, it takes about 95 percent to stop it. In November the **United States**, along with Mexico and Bolivia, **lost** its official status as a country that has eliminated the disease.

**So is it good news?** Yes. Seventy-two thousand is a great many, mostly small children. It used to be closer to **800,000** a year. Both numbers are true, and the distance between them was made by people with cold boxes on the backs of motorbikes.""",
   "full": [
    ("Where the 95 percent comes from", """In a town where nobody's immune, one person with measles gives it to something like **12 to 18** others. It hangs in the air of a room for up to two hours after the sick person has left.

For an outbreak to shrink, each case has to cause **less than one** more. Take fifteen. If fourteen of the fifteen people he'd have infected are immune, he infects one, and it limps along. So you need a bit better than fourteen in fifteen, which is about **93 percent**. Allow for the few in whom a shot doesn't take, and you arrive at the famous **95**.

It's a harsh sort of arithmetic. At 95 percent there's almost no measles. At 90 there are outbreaks. The last five people in every hundred do as much work as the first fifty."""),
   ],
   "sources": ["WHO, 'Historic low in measles deaths, but immunization gaps threaten progress,' Nov 27, 2026; UN News; Gavi; via search summaries", "Earlier level: 72,000 is 9 percent of 800,000 (staff arithmetic from the WHO's 91 percent)", "Measles reproduction number of 12 to 18: standard epidemiology"]},

  {"id": "otter", "label": "Reported · Smithsonian, WCS/Bronx Zoo (August), via search summaries",
   "headline": "An otter turned up in the Bronx. The last one anybody recorded there was about a hundred years ago",
   "condensed": """**The visitor:** a North American **river otter**, caught by a trail camera on the **Bronx River** in June and announced by the **Bronx Zoo** in August. It's the first recorded there in about a **century**. It's back in the news because the Wildlife Conservation Society put it on its list of the year's best.

**What it means:** otters eat fish, a great many of them. An otter doesn't stop where there's nothing to catch, and the fish won't live where the water's foul. So one wet, whiskered animal is a sort of **inspection certificate** for a whole river.

**How it got there:** decades of work on water quality and riverbanks, and a statewide effort in the 1990s and 2000s that moved otters into rivers they'd lost.

**What it doesn't mean:** one otter isn't a population. The researchers are careful about that. It may simply have been passing through, and had a look at the neighborhood.""",
   "full": [
    ("The river they gave up on", """A century ago the Bronx River was, for practical purposes, a drain. Mills, then factories, then sewers, then a parkway poured into it. By the 1970s people were pulling cars and refrigerators out of the lower part.

Nobody ever announced a grand restoration. Neighbors dragged out tires on Saturdays. Someone sued over the sewage. Someone put in reeds. A wooden dam got a fish ladder. Each of those looked hopeless by itself, and none would have made a newspaper.

There's a pattern in this that I've seen often enough to trust. **Damage is loud and quick, and repair is slow and dull.** So the news is full of the one and rarely tells you about the other. You notice only when an otter does."""),
   ],
   "sources": ["Smithsonian Magazine, EnviroLink, New York Almanack and News of Bahrain (WCS year-end list, Dec 21, 2026), via search summaries; sources differ on the exact June date", "Bronx River history: general background (staff)"]},
 ]}
