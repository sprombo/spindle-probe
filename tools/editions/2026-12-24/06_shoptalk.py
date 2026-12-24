# Shop Talk, Thu Dec 24, 2026.
import math

def rings(w=820, h=400):
    """Three landmarks and the circles their ping times allow."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    chip = (290.0, 215.0)
    for (x, y), extra, n in (((205.0, 170.0), 18, "A"), ((370.0, 155.0), 20, "B"), ((300.0, 300.0), 15, "C")):
        r = math.hypot(x - chip[0], y - chip[1]) + extra
        out.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#000" fill-opacity="0.10" stroke="#000" stroke-width="2"/>' % (x, y, r))
        out.append('<rect x="%.1f" y="%.1f" width="16" height="16" fill="#000"/>' % (x - 8, y - 8))
        out.append('<text x="%.1f" y="%.1f" font-size="21" font-weight="bold">%s</text>' % (x + 14, y + 6, n))
    out.append('<circle cx="%.1f" cy="%.1f" r="8" fill="#fff" stroke="#000" stroke-width="3"/>' % chip)
    for i, t in enumerate(("Black squares: trusted servers.", "White dot: the chip.", "Each circle: the farthest it", "could be, given how fast", "it answered.", "It must lie where all", "three overlap.")):
        out.append('<text x="575" y="%d" font-size="19">%s</text>' % (110 + i * 30, t))
    out.append('</svg>')
    return "".join(out)

def beats(w=820, h=330):
    """Two close tones and their sum."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    f1, f2 = 40 / 780.0, 36 / 780.0
    for y0, fn, a, t in ((60, lambda x: math.sin(2 * math.pi * f1 * x), 24, "The signal from far away"),
                         (145, lambda x: math.sin(2 * math.pi * f2 * x), 24, "A note made locally, slightly different"),
                         (260, lambda x: math.sin(2 * math.pi * f1 * x) + math.sin(2 * math.pi * f2 * x), 24, "Together: a slow swell at the difference")):
        out.append('<text x="20" y="%d" font-size="18" font-weight="bold">%s</text>' % (y0 - (34 if y0 < 200 else 56), t))
        out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="1.6"/>' % " ".join("%.1f,%.1f" % (20 + i / 2.0, y0 - a * fn(i / 2.0)) for i in range(1561)))
        if y0 > 200:
            for s in (1, -1):
                out.append('<polyline points="%s" fill="none" stroke="#777" stroke-width="2.5" stroke-dasharray="7,5"/>' % " ".join("%.1f,%.1f" % (20 + i * 2, y0 - s * 2 * a * abs(math.cos(math.pi * (f1 - f2) * i * 2))) for i in range(391)))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Three small machines. One proves where it is, one turns a sound you can't hear into one you can, and one plays 'Jingle Bells' by counting in the wrong order.",
 "stories": [
  {"id": "ping", "label": "Explainer · tied to the chip bill",
   "headline": "How a chip can prove where it is with nothing but a stopwatch: the speed of light doesn't take bribes",
   "condensed": """**The problem:** the chip bill on the president's desk would require exported AI chips to **verify their location**. How? A chip could carry GPS, but GPS can be faked with a small transmitter, and it doesn't work well inside a steel building. A chip could simply report where it is, but so could a liar.

**The answer is a stopwatch.** A trusted server sends the chip a question it couldn't have predicted. The chip signs the answer with a secret key that's built into it, and sends it back. The server times the round trip.

**Nothing outruns light.** In one **millisecond**, light covers 186 miles. That's there and back, so a reply within a millisecond means that the chip is **no more than 93 miles away.** That's the figure lawmakers have been using.

**The beautiful part is which way you can cheat.** A chip can pretend to be **farther** than it is, by dawdling. It can never pretend to be **nearer.** So a fast answer is proof. A slow answer proves nothing, except that somebody ought to ask why.""",
   "art": [(rings(), "Three servers, three stopwatches. Each reply time draws a circle, and the chip must be where they overlap. The circles always come out larger than the true distance, since real networks add delay. Staff drawing.")],
   "full": [
    ("What 93 miles becomes in a real cable", """The 93 is for light in a vacuum. Signals in **glass fiber** travel about a third slower, since glass has a refractive index near 1.5. So a millisecond there and back in fiber reaches only about **62 miles**, and that's if the cable runs straight, which it never does. Add the time routers take to pass things along, and the time the chip takes to compute a signature.

All of those errors push in the **same direction.** They make the chip look farther away. So the test may fail to clear an honest chip, but it doesn't clear a dishonest one. In a security test that's the way round you want it.

The cost is that you need **a lot of servers**. To say "this chip is in Nevada and not merely somewhere in the West," you want one within a hundred miles or so. With several, you can overlap the circles and get a decent fix. It's what your phone does with satellites, except that here nobody has to trust the chip's own clock."""),
    ("How I'd try to beat it", """Think like the smuggler. There are three ways in.

**Steal the key.** If I can dig the secret out of the chip, I can leave an impostor in the honest country to answer for it while the real one works elsewhere. So the key must be in the silicon and very hard to extract. That's an old problem, and the answer is "expensive, not impossible."

**Relay.** Put a box beside the server that forwards the question to my chip overseas. It fails, and this is the lovely bit. The box can forward it, but not faster than light. From Singapore the round trip is tens of milliseconds at the very least.

**Just don't answer.** Unplug the chip from the test and carry on computing. That's the real hole. Location checks tell you where a chip **was the last time it bothered to reply**. To give them teeth, the chip has to stop working if it hasn't checked in, and now you've built a remote off switch, with everything that follows if someone else gets hold of it. That's an argument about politics and trust, and physics has nothing to say on it.

So: a good tool, cheap, already tried on a commercial Nvidia chip by researchers. It answers "is it there?" very well. It doesn't answer "what's it doing?" at all."""),
   ],
   "sources": ["Seoul Economic Daily, Inc., Transformer and GovConWire on the one-millisecond proposal, Dec 2026, via search summaries; arXiv 2609.07637 on near-term verification, via search summary", "One report says the bill itself doesn't fix a one-millisecond threshold", "Distance: 186,282 miles per second x 0.001 s / 2 = 93 miles; fiber at about two-thirds of that. Staff arithmetic", "The attacks are the writer's summary of a well-studied field called distance bounding"]},

  {"id": "heterodyne", "label": "Explainer · companion to the Deep Dive",
   "headline": "Fessenden's other idea: how to hear a sound that's a thousand times too high, by humming nearly the same note",
   "condensed": """**The puzzle:** Fessenden's smooth radio wave vibrated perhaps 75,000 times a second. Your ear stops at about **20,000**. If a distant station sends that steady wave as Morse code, on, off, on, there's nothing to hear. The headphones sit there in silence.

**His trick, patented in 1902:** make **another** wave at the receiver, very nearly the same, say 76,000. Let the two run together. They drift in and out of step, reinforcing and then canceling, exactly **1,000 times a second**. That's a clear, musical whistle.

You've heard it. When two guitar strings are a hair out of tune, there's a slow **wah-wah-wah**. Tune them closer and it slows. When it stops, they match. Fessenden did it with radio. He named it from the Greek for "other" and "force": **heterodyne**.

**Why it matters today:** nearly every radio receiver, including the ones in your phone, your car and the radar at the airport, works by shifting a signal it can't easily handle down to one it can.""",
   "art": [(beats(), "Forty wiggles above, thirty-six below, so the sum swells four times. The faint dashes trace the beat. Staff drawing.")],
   "full": [
    ("Adding isn't quite enough", """Here's the subtle point, and it catches out good students. If you only **add** two waves, you get the swelling pattern in the drawing, but there's no actual 1,000-cycle tone in it. The swelling is only a change in the height of a very fast wiggle. The headphone cone tries to go up and down 75,000 times a second, can't, and stays put.

To get a real tone you need something **lopsided**: a device that passes current more easily one way than the other, or whose response bends. Chop off the bottom half of the wave and what's left has an average that rises and falls a thousand times a second. The cone follows that average.

In mathematics the lopsided device **multiplies** the two waves, and there's a schoolbook identity saying that the product of two sines contains exactly two new notes: the **sum** of the frequencies and the **difference**. You keep the difference.

That lopsided part was Fessenden's difficulty, along with something else. He had no good way to make the second wave. The local note has to be **steady**, and in 1902 the only source was another roomful of machinery. The idea waited ten years for the vacuum tube, which could do it with a thing the size of a pear."""),
    ("Armstrong's twist, and the box on your shelf", """In 1918 an American Army officer in Paris, **Edwin Armstrong**, turned the idea inside out. Why shift the signal down to something you can **hear**? Shift it to some fixed, convenient, middle frequency, and do all the hard work there.

It's hard to build a sharp filter that can be tuned. It's easy to build one that never moves. So leave the filter alone and move the **signal** to it. When you turn the knob on an old radio you aren't tuning the radio at all, not mainly. You're changing the pitch of the little local hum, so that the station you want lands on the one spot where the set is listening.

That's the **superheterodyne**. In an ordinary FM radio the spot is **10.7 megahertz**. To hear a station at 98.1, the set hums at 108.8, and the difference is 10.7. Every station on the dial takes its turn at the same window.

This has a side effect you can use. Your radio **transmits**, very faintly, at its own hum. It's one reason you're asked to switch some gadgets off on an airplane. During the war it gave away the positions of ships whose crews thought they were only listening."""),
   ],
   "sources": ["Fessenden's heterodyne patent of 1902 and Armstrong's superheterodyne of 1918: established history; not checked line by line today", "Trigonometry: sin a sin b = half of cos(a-b) minus half of cos(a+b)", "10.7 MHz is the standard FM intermediate frequency"]},

  {"id": "xmas-chip", "label": "Explainer · from a Hacker News favorite; article not readable from here",
   "headline": "The musical Christmas card has a counter in it that counts 8, 4, 2, 9, 12. That's cleverer than it looks",
   "condensed": """**Overnight on Hacker News** (198 points) a 2021 piece by the chip archaeologist **Ken Shirriff** came around again: he dissolved the packaging off a tiny **1980s chip that plays Christmas tunes**, photographed the silicon, and worked out how it does it.

I can't open the article from here, but the readers dwell on one detail I can explain. To make a musical note, a chip has to **divide** a fast clock by some number. The obvious way is to count: 1, 2, 3, up to the number, flip the speaker, start over. This chip doesn't count that way. It uses a **shift register that feeds on itself**, a circuit that runs through the numbers in a scrambled but fixed order.

**Why scramble?** Because counting in order is surprisingly expensive. When 0111 goes to 1000, every digit changes and a **carry** has to ripple through them all. The scrambled counter has no carries. Each step is: shift everything over by one, and fill the empty place with a simple yes-or-no comparison of two bits. Fewer transistors, smaller chip, cheaper card.

**You don't care about the order.** You care only about how long it takes to come round again.""",
   "table": [
     ["Step", "Register", "As a number", "What happened"],
     ["0", "1000", "8", "start"],
     ["1", "0100", "4", "last two bits were 0,0: same, so put 0 in front"],
     ["2", "0010", "2", "0,0 again: put 0"],
     ["3", "1001", "9", "last two were 1,0: different, so put 1"],
     ["4", "1100", "12", "last two were 0,1: different, put 1"],
     ["5", "0110", "6", "0,0: put 0"],
     ["...", "...", "...", "after 15 steps, back to 1000"],
   ],
   "full": [
    ("Try it with four pennies", """You can be the chip. Lay out four coins in a row: **heads, tails, tails, tails**. Now repeat this rule. Look at the **two coins on the right**. If they're different, the new coin is heads. If they're the same, it's tails. Slide the row one place to the right, drop the last coin off the end, and put the new one in at the left.

You'll visit **fifteen** different patterns before you see the first one again. That's every pattern there is, except all tails, which is a trap: tails, tails gives tails, forever. Real chips have a little extra circuit to climb out of it.

With four bits you get 15 steps. With eight you can get 255, and with sixteen, 65,535. To divide by some other number, you watch for the pattern that comes up after that many steps, and reset when you see it."""),
    ("The same trick, in serious clothes", """Because the order looks random and isn't, this little circuit has had a remarkable career. The **GPS satellites** use a pair of ten-bit ones to make their identifying codes, each 1,023 steps long. It scrambles the data in many digital links, so that a long run of zeros doesn't put the receiver to sleep. It made the **hiss** in old video games: the explosions are a shift register with the speaker attached.

It's been used for secrecy as well, and there it's a **bad idea by itself**. Anyone who sees a short run of the output can solve for the wiring with high-school algebra. Looking random and being unpredictable are different things. That confusion has cost people a lot of money."""),
   ],
   "sources": ["Hacker News item 51028154 and comments, read directly; the article, 'Reverse-engineering a tiny 1980s chip that plays Christmas tunes' (righto.com, 2021), was not reachable", "Shift-register sequence: checked by the staff with a short program; the 4-bit register here is our example and not the chip's own", "GPS C/A code length: established reference"]},
 ]}
