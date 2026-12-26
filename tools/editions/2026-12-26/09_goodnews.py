# Good News, Sat Dec 26, 2026. Search summaries.

def recover(w=820, h=250):
    """61% vs 2% recovery, drawn as rows of birds (dots)."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for y, lab, n in ((50, "Somebody helped (51 species)", 61), (155, "Nobody did (90 species)", 2)):
        out.append('<text x="30" y="%d" font-size="19" font-weight="bold">%s</text>' % (y - 14, lab))
        for i in range(100):
            cx = 38 + (i % 50) * 13.6; cy = y + 8 + (i // 50) * 20
            out.append('<circle cx="%.1f" cy="%d" r="5.5" fill="%s" stroke="#000" stroke-width="1.5"/>' % (cx, cy, "#000" if i < n else "#fff"))
        out.append('<text x="722" y="%d" font-size="26" font-weight="bold">%d%%</text>' % (y + 26, n))
    out.append('<text x="410" y="235" font-size="17" font-style="italic" text-anchor="middle">Black: the share of species that climbed back to 100 animals or more</text></svg>')
    return "".join(out)

SECTION = {
 "name": "Good News", "writer": "Penny Brightside",
 "intro": "It's a heavy front page, so I've brought three solid ones. A flock that came back from 23, a worm that's nearly out of hosts, and six thousand tons that turned around.",
 "stories": [
  {"id": "fifty", "label": "Confirmed · Monash University, Phys.org, Xinhua (November), via search summaries",
   "headline": "Down to the last fifty? It isn't too late. It's only too late if nobody turns up",
   "condensed": """**The old rule of thumb:** once a species falls below **50** animals, you may as well write the obituary. There's too much inbreeding, and too much bad luck waiting.

**The new count:** researchers led by **Donal Smith** at **Monash University**, with the Zoological Society of London, went and looked. They found **141** birds and mammals that had dropped under fifty in the wild since 1950, and whose story had run long enough to judge.

**What happened to them:**

- Of the **51** that people directly helped, **61 percent** climbed back to at least 100.
- Of the **90** that got no direct help, **2 percent** did. **Thirty-seven percent** are gone.

**The poster bird:** the **Lord Howe woodhen**, a brown, flightless, nosy thing on an island off Australia. There were **23** in the late 1970s. There are more than **1,600** now.

**The honest limit:** people may choose to help the species that look **savable**, so some of that gap was there from the start. And this is a small bright corner of a dark picture. The WWF's latest report has the wildlife populations it tracks down by 73 percent on average.""",
   "art": [(recover(), "Each dot is one percent. Figures from the study as reported; staff drawing.")],
   "full": [
    ("How you save a bird that can't fly and won't run", """The woodhen's trouble was simple. It had grown up on an island with no enemies. Then ships brought pigs, cats, rats and hungry sailors. The bird's one response to a stranger was to **walk over and have a look**. By the 1970s the last of them lived on top of a mountain, mainly because pigs couldn't climb the last bit.

What was done was equally simple, and laborious. The pigs were removed. Then a few birds were carried down to pens, bred, and the chicks let go in the lowlands. More recently the island went after the rats as well.

Look at what's missing from that list. There's no marvelous invention in it. Somebody **found the cause** and took it away, and somebody else sat up with the eggs."""),
    ("The argument about fifty", """The number came from genetics. In a tiny group everybody is soon everybody's cousin, and hidden faults in the genes start to pair up. It's a real effect. A flock that's been through a squeeze like that carries less variety forever, and may be easier for a new disease to knock down.

What the study questions is the step from **harmful** to **hopeless**. A rule of thumb like that does a quiet kind of damage. If fifty is the end, a sensible agency spends its money elsewhere, and then the species dies, and there's your proof. Two percent recovered without help. That's what the rule was measuring all along."""),
   ],
   "sources": ["Monash University, Phys.org, Xinhua (Nov 5, 2026), Techno-Science and others on the study in Proceedings of the Royal Society B, via search summaries", "WWF Living Planet Report 2026 figure, via search summary", "Woodhen history: general background (staff). The caution about which species get helped is ours"]},

  {"id": "guinea", "label": "Confirmed · The Carter Center, AP, via search summaries",
   "headline": "Ten people. That's how many caught Guinea worm in all of last year. It used to be millions",
   "condensed": """**The number:** the Carter Center's count for **2025** was **10** human cases, the lowest ever, down from 15 the year before. Four were in **Chad**, four in **Ethiopia** and two in **South Sudan**. That was a provisional figure when it was published in January, and the 2026 total isn't out yet.

**The newer sign:** infections in **animals**, which are the last hiding place, fell **47 percent** in the first five months of 2026 against the same months of 2025.

**What it is:** a parasite you swallow in dirty pond water. A year later a worm up to about a yard long comes out through the skin, over days or weeks. It rarely kills. It just takes away somebody's harvest season.

**What makes this astonishing:** there's **no vaccine and no medicine** for it. It's been beaten back with cloth water filters, clean wells, and volunteers walking from door to door. In the mid-1980s there were an estimated **3.5 million** cases a year.""",
   "full": [
    ("How to beat a parasite with a piece of cloth", """The worm needs a chain with no broken links. Larvae in a pond are eaten by a **water flea** barely big enough to see. A person drinks the flea. The worm grows for a year. When it breaks through the skin it burns, so the person wades into the pond to cool it. The worm lets go hundreds of thousands of larvae into the water, and round it goes.

Break any link and it stops. A fine cloth over the jar **strains out the flea**. A neighbor who keeps a patient out of the pond for a few weeks stops the larvae. That's really all of it. It means asking a thirsty person to do something slightly tiresome, every time, for years, for the sake of somebody downstream.

There's no reservoir of worms waiting in the soil. If one year passes with nobody infected and no dog infected, it's **gone**, everywhere, for good. The only human disease that's ever happened to is smallpox."""),
   ],
   "watch": "The 2026 count, which usually comes out in January.",
   "sources": ["The Carter Center and AP via ABC News, WSLS and the Daily Journal, Jan 30, 2026; Guinea Worm Wrap-Up, June and August 2026; via search summaries", "The 3.5 million figure for 1986 and the worm's life cycle: standard public-health background (staff)"]},

  {"id": "elt", "label": "Reported · Nautilus, ESO, Orbital Radar, via search summaries; HN read directly; sources disagree on the weight",
   "headline": "The world's biggest telescope dome turned halfway round, at the speed of a slow afternoon",
   "condensed": """**What moved:** the dome of the **Extremely Large Telescope**, on a mountaintop in Chile's Atacama Desert. It's **262 feet** tall. This month engineers turned it **180 degrees** on its own electric motors for the first time. An earlier test had only nudged it with hydraulic jacks.

**How fast:** it took about **100 minutes**. When it's in service it should do the same half-turn in about **90 seconds**.

**How heavy:** pick a source. I found figures from 3,500 to about 6,000 tons for the moving part. ESO, the European observatory that's building it, has said about **6,100** when it's finished.

**What rides inside:** a main mirror **39 meters** across, made of 798 pieces that act as one. First light is set for **March 2029**.

**What it's for:** among other things, looking at planets around other stars and reading what's in their air.""",
   "full": [
    ("Why does a telescope's shed have to be so heavy?", """Somebody asked exactly that on Hacker News this week, and got a good answer. The dome has to stay still **in the wind**. If it flexes, it stirs the air inside, and stirred air bends starlight. So it must be stiff, and a stiff thing eighty meters high, on a mountain, in earthquake country, is a heavy thing.

It rolls on **36 trolleys**. If the load's about 6,000 tons, each carries roughly **170**. (Staff arithmetic.) That's about the weight of a big locomotive on every one, and they all have to move together without a shudder. A telescope can't look through a building that's humming.

The bit I like best: the test ran at **0.03 degrees a second**. The sky turns overhead at about 0.004. So on its very first outing, creeping along, it was already some **seven times** faster than the stars it'll be chasing."""),
   ],
   "sources": ["Nautilus, Orbital Radar (Dec 19, 2026), ESO picture of the week (2024), an arXiv overview of the ELT, via search summaries", "Hacker News item 51051998 and comments, read directly", "180 degrees at 0.03 per second is 100 minutes; the sky turns 360 degrees in about 24 hours, or 0.0042 per second (staff arithmetic). Mirror size and segment count: ESO, public record"]},
 ]}
