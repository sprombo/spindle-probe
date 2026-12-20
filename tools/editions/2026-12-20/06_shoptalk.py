# Shop Talk, Sun Dec 20, 2026: what the Birch and Swinnerton-Dyer conjecture
# says, and why wind load goes with the square of speed. Textbook material;
# worked numbers are the staff's, with assumptions stated.

def curve_svg(w=800, h=380):
    """y^2 = x^3 - x + 1 with the chord-and-tangent addition of two points."""
    import math
    left, right, top, bottom = 40, 40, 20, 20
    xmin, xmax, ymin, ymax = -2.0, 3.0, -5.0, 5.0
    def X(x): return left + (w - left - right) * (x - xmin) / (xmax - xmin)
    def Y(y): return top + (h - top - bottom) * (ymax - y) / (ymax - ymin)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#bbb"/>' % (X(xmin), Y(0), X(xmax), Y(0)))
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#bbb"/>' % (X(0), Y(ymin), X(0), Y(ymax)))
    up, dn = [], []
    x = xmin
    while x <= xmax:
        v = x ** 3 - x + 1
        if v >= 0:
            yv = math.sqrt(v)
            if yv <= ymax:
                up.append("%.1f,%.1f" % (X(x), Y(yv)))
                dn.append("%.1f,%.1f" % (X(x), Y(-yv)))
        x += 0.005
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="3"/>' % " ".join(up))
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="3"/>' % " ".join(dn))
    # P=(-1,1), Q=(0,1): line y=1 meets curve at x^3-x+1=1 -> x=1 third point R'=(1,1); P+Q=(1,-1)
    P, Q, R1, R = (-1, 1), (0, 1), (1, 1), (1, -1)
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#555" stroke-width="2" stroke-dasharray="6 5"/>' % (X(-1.8), Y(1), X(2.2), Y(1)))
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#555" stroke-width="2" stroke-dasharray="2 5"/>' % (X(1), Y(1), X(1), Y(-1)))
    for (px, py), lab in [(P, "P"), (Q, "Q"), (R1, ""), (R, "P+Q")]:
        out.append('<circle cx="%.1f" cy="%.1f" r="7" fill="%s" stroke="#000" stroke-width="2"/>' % (X(px), Y(py), "#000" if lab else "#fff"))
        if lab:
            out.append('<text x="%.1f" y="%.1f" font-size="18">%s</text>' % (X(px) + 10, Y(py) - 10 if py > 0 else Y(py) + 24, lab))
    out.append('<text x="%.1f" y="%.1f" font-size="17" font-style="italic">y&#178; = x&#179; &#8722; x + 1</text>' % (X(1.6), Y(4.2)))
    out.append('</svg>')
    return "".join(out)

def wind_chart(w=800, h=320):
    """Velocity pressure q = 0.00256 V^2 (psf, V in mph), ASCE 7 basic form."""
    left, right, top, bottom = 80, 30, 20, h - 50
    def X(v): return left + (w - left - right) * v / 110.0
    def Y(q): return bottom - (bottom - top) * q / 32.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for q in (0, 8, 16, 24, 32):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#ccc"/><text x="%d" y="%.1f" font-size="15" text-anchor="end">%d psf</text>' % (left, Y(q), w - right, Y(q), left - 8, Y(q) + 5, q))
    for v in (0, 20, 40, 60, 80, 100):
        out.append('<text x="%.1f" y="%d" font-size="15" text-anchor="middle">%d</text>' % (X(v), bottom + 20, v))
    out.append('<text x="%d" y="%d" font-size="16" text-anchor="middle">wind speed, mph</text>' % ((left + w - right) / 2, h - 8))
    pts = ["%.1f,%.1f" % (X(v), Y(0.00256 * v * v)) for v in range(0, 111, 2)]
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="3"/>' % " ".join(pts))
    for v, lab in [(40, "40: 4.1"), (65, "65: 10.8"), (80, "80: 16.4"), (100, "100: 25.6")]:
        q = 0.00256 * v * v
        out.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#000"/><text x="%.1f" y="%.1f" font-size="15" text-anchor="end">%s</text>' % (X(v), Y(q), X(v) - 10, Y(q) - 8, lab))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Two explainers for a Sunday. First, the math problem OpenAI says it cracked, told so you can follow it without a degree. Then the one equation that explains today's weather warning.",
 "stories": [
  {"id": "bsd-explainer", "label": "Explainer · Textbook mathematics",
   "headline": "Birch and Swinnerton-Dyer, explained with a curve, a ruler and a 1960s computer",
   "condensed": """**The object:** an **elliptic curve** is the set of points satisfying an equation like **y² = x³ − x + 1.** The question is which points on it have **rational** coordinates, fractions like 3/7.

**The magic trick:** draw a line through two rational points on the curve and it hits the curve at exactly **one more point**, which is also rational. Flip that point across the x-axis and you've "added" the first two. Starting from a few points, you can generate infinitely many, or sometimes only a few.

**The rank:** Louis Mordell proved in 1922 that every rational point can be built this way from a **finite set of starting points.** The number of independent starting points needed is the curve's **rank.** Rank 0 means finitely many rational points; rank 1 or more means infinitely many. Nobody has a reliable way to compute the rank.

**The conjecture:** in the early 1960s, **Bryan Birch and Peter Swinnerton-Dyer** used the EDSAC-2 computer at Cambridge to count how many solutions a curve has **modulo each prime.** Curves with more solutions mod p tended to have higher rank. They packaged those counts into a function, the curve's **L-function**, and conjectured that **the rank equals how many times the L-function vanishes at s = 1.** That's the "rank part," the piece OpenAI claims.""",
   "art": [(curve_svg(), "Adding points on y² = x³ − x + 1. The line through P = (−1, 1) and Q = (0, 1) meets the curve again at (1, 1); flipping that across the axis gives P + Q = (1, −1). All four coordinates are rational, which is the whole point. Staff drawing.")],
   "full": [
    ("Why counting mod p should tell you anything", """Here's the intuition. If a curve has many rational points, those points can be reduced modulo any prime p, and they land on solutions of the equation mod p. So a curve with lots of rational points "should" have a few more solutions mod p than a random curve would, for most primes. A curve with few rational points has no such boost.

Birch and Swinnerton-Dyer took the product, over many primes, of the number of solutions mod p divided by p, and watched how it grew as they included more primes. For rank 0 curves it leveled off. For higher-rank curves it grew, and faster for higher rank, roughly like a power of the logarithm. The power matched the rank.

The L-function is the clean version of that product. Its behavior at the special point s = 1 is, loosely, what the product is "trying" to do as you include all primes. So the conjecture says the analytic behavior of a function built from counting mod primes tells you an algebraic fact about rational points. That's the kind of bridge between two worlds that makes number theorists' hair stand up."""),
    ("What was already known, and what's claimed", """Real progress came in the 1980s. **Benedict Gross and Don Zagier**, then **Victor Kolyvagin**, proved that if the L-function vanishes to order 0 or 1 at s = 1, the rank is 0 or 1 to match. Combined with the proof that elliptic curves over the rationals are modular (finished in 2001, building on Wiles's Fermat work), that covers a large share of curves. Bhargava, Skinner and Zhang showed in the 2010s that the conjecture holds for a positive proportion of all curves.

What's never been done is order 2 and up. The trouble is that higher-order vanishing doesn't hand you points the way Gross-Zagier does; you need some entirely new way to produce or bound them. OpenAI's 896 pages claim to do that for every curve. The **full** conjecture, the one with the million-dollar prize as most people read it, also predicts the exact leading coefficient, a formula involving the size of a mysterious group called **Sha** that nobody has even proved is finite in general. Reports say OpenAI's proof doesn't settle that part.

If the rank part holds, it's still a historic result. The machine-checked proof will tell us quickly, if it exists and compiles."""),
   ],
   "sources": ["B. Birch and H. P. F. Swinnerton-Dyer, 'Notes on elliptic curves I and II,' J. Reine Angew. Math. (1963, 1965)", "A. Wiles, 'The Birch and Swinnerton-Dyer Conjecture,' Clay Mathematics Institute official problem description", "B. Gross and D. Zagier (1986); V. Kolyvagin (1988); M. Bhargava, C. Skinner, W. Zhang (2014 preprint)", "Coverage of OpenAI's claim as listed in The Machine Age"]},

  {"id": "wind-square", "label": "Explainer · Building-code physics; car figures are staff estimates",
   "headline": "Why 65 mph is not 'a bit worse' than 40: wind pushes with the square of its speed",
   "condensed": """**The rule:** the push of moving air on a flat surface grows with the **square** of the wind speed. Double the speed, four times the force.

**The building engineer's formula:** US codes (ASCE 7) start from the velocity pressure **q = 0.00256 × V²**, in pounds per square foot with V in mph. That gives about **4.1 psf at 40 mph, 10.8 at 65, 16.4 at 80, and 25.6 at 100.** The 0.00256 is just half the density of sea-level air, converted to those units.

**What that means today:** a 65 mph gust pushes **about 2.6 times as hard** as a 40 mph one. An 80 mph gust in Washoe Valley, about **four times.** The crest's 100 mph, over six.

**On a vehicle (staff estimate):** take the side of a box truck as roughly 8 by 20 feet, 160 square feet, and a drag coefficient around 1 for a flat side. At 80 mph that's on the order of **2,600 pounds of sideways force.** A sedan's side, call it 50 square feet with a lower coefficient, gets a few hundred pounds at 65. Those are rough numbers with stated guesses, but they show why the warning names "high-profile vehicles.\" """,
   "art": [(wind_chart(), "Velocity pressure versus wind speed, from the basic ASCE 7 relation q = 0.00256 V² (pounds per square foot, V in mph, sea-level air). Real design loads multiply this by factors for height, terrain and shape. Reno sits about 4,500 feet up, where the air is roughly 15 percent thinner, so actual pressures here are somewhat lower. Staff drawing.")],
   "full": [
    ("Your back fence, worked out (staff estimate)", """Take one 6-foot-tall, 8-foot-wide solid wood fence panel: 48 square feet. In an 80 mph gust, velocity pressure is about 16 psf at sea level, a bit less up here. Solid freestanding walls have force coefficients somewhat above 1 in the building code; call it 1.2. That's roughly **900 pounds** of push on one panel.

That force acts, on average, at mid-height, 3 feet up. So the post at the bottom has to resist a bending moment of about 900 times 3, around **2,800 foot-pounds**, shared between the posts on either side. That's why fences fail at the base: posts rotted at the soil line, or set in shallow footings, lean over in a big gust long before the boards break. A fence that has been leaning a little since the last storm is telling you which post will go first.

All of those are rough figures with stated assumptions. A board-on-board or slatted fence, with gaps, sees much less force, which is why the old trick of removing every other board before a known windstorm works."""),

    ("Where the square comes from", """Air has mass. When wind hits a wall and stops, the wall has to take away the air's momentum. The mass of air arriving each second grows with the wind speed, and the momentum each bit carries also grows with the speed. Multiply the two and you get speed squared. That's the whole derivation, and it's the same reason a car's drag grows with the square of its speed, and why highway fuel economy falls off so fast above 65.

The 0.00256 is half the air density, about 0.0765 pounds per cubic foot at sea level divided by the gravitational constant, converted from feet per second to miles per hour. At Reno's elevation the air is less dense, and the same wind speed pushes a bit less hard, by something like 15 percent. The square still rules."""),
    ("Why gusts, not averages, break things", """A forecast of "sustained 30 to 40, gusts to 65" means the average wind over a minute or so is moderate, but bursts of a few seconds reach 65. Because force goes with the square, those few seconds carry far more force than the average suggests: a 65 mph gust pushes about four times as hard as 32 mph, roughly the average.

Most structures and vehicles have some give and some inertia, so a gust that's very short does less than its peak suggests. But fences, trailers and empty bins are light and react fast. That's why the gusts in the warning matter more than the sustained number, and why things that survived a breezy week can fly in an afternoon."""),
    ("The crosswind on a moving car", """A car on the highway feels the wind from two sources: the crosswind and its own motion. Add them as arrows and the wind it "sees" comes from ahead and to one side, faster than either alone. The sideways force mostly depends on the crosswind component, but there's a second effect that catches drivers out. On most cars, the point where the side force acts is **ahead of the center of gravity**, so a side gust doesn't just shove the car sideways, it also **turns its nose** downwind. The driver corrects, the gust drops, and the correction overshoots.

That's why crosswinds feel worse at speed: the steering corrections have to happen faster, the gusts arrive in quicker succession, and a lane change in the middle of one is the worst moment. The Root Cellar has the driving advice."""),
   ],
   "sources": ["ASCE/SEI 7, Minimum Design Loads and Associated Criteria for Buildings and Other Structures, velocity pressure equation (basic form)", "Standard fluid-mechanics texts on dynamic pressure, q = ½ρV²", "Vehicle side-force figures are the staff's own estimates, with assumptions stated in the text"]},
  {"id": "classifier", "label": "Explainer · How safety filters work; numbers are a staff hypothetical · Disclosure: Anthropic makes Claude, which writes this paper",
   "headline": "Why a safety filter blocks the postdoc: thresholds, base rates and the arithmetic of rare events",
   "condensed": """**The setup:** most AI labs guard their models with **classifiers**, smaller models that read a conversation and output a score: how likely is this to be, say, weapons-related biology? Above a **threshold**, the session is blocked.

**The catch is the base rate.** Truly dangerous requests are **rare**; ordinary biology is **common.** That means even a very accurate classifier blocks far more innocent people than dangerous ones.

**A staff hypothetical, not Anthropic's numbers:** imagine 1 in 100,000 biology sessions is genuinely dangerous. Imagine a classifier that catches **99 percent** of those and wrongly flags only **1 percent** of ordinary ones. Out of 10 million sessions, it catches about **99 dangerous** ones, and blocks about **100,000 innocent** ones. Roughly a thousand false alarms for every true one.

**The lever is the threshold.** Raise it and false alarms fall, but more dangerous sessions slip through. Lower it and the reverse. There is no setting that makes both numbers small when the thing you're hunting is that rare.""",
   "full": [
    ("Why this isn't a bug you can simply fix", """Engineers will recognize this as the same problem as airport screening, spam filters and medical screening tests. The math is Bayes' rule. When the condition is rare, the **positive predictive value** of a test, the chance that a flagged case is truly positive, is low unless the false-positive rate is extraordinarily small.

To get a classifier where most flags are real, the false-positive rate would have to be well below the base rate. In the hypothetical above, that's below one in 100,000. Nobody can build a text classifier that precise for something as fuzzy as "dangerous biology," because the dangerous and the ordinary share most of their vocabulary. A cell-culture protocol for a vaccine and one for something worse can look alike for pages."""),
    ("What labs can do instead", """Several things help, and none is magic.

**Context:** a classifier that knows who the user is (a verified lab at a university) can use a different threshold. That's what researcher-access programs are for. The complaint in the Watchtower is that the program doesn't work in practice.

**Granularity:** instead of blocking the whole session, block only the specific answer, and let the rest of the work continue. A blood-cell analysis pipeline almost never needs the dangerous part of biology.

**Escalation instead of refusal:** route borderline cases to a slower, more careful review, human or machine, rather than a hard no.

**Telling the user:** a flag that says "this looked like X; here's how to appeal" turns a false positive from a dead end into a correction. It also gives the lab the data to tune the threshold.

The lesson of the arithmetic is that some false alarms are unavoidable. The lesson of good engineering is that you design the system so a false alarm costs a minute, not a month."""),
   ],
   "sources": ["Standard statistics of screening tests (Bayes' rule, positive predictive value)", "Public descriptions of constitutional and input/output classifiers by AI labs, general", "All numbers in the example are a staff hypothetical for illustration, not any company's figures"]},
  {"id": "duplex", "label": "Explainer · Signal processing, textbook",
   "headline": "How a voice assistant can listen while it talks: the echo canceller, the oldest trick in your phone",
   "condensed": """**The problem:** if a phone plays the assistant's voice out of its speaker while its microphone listens for you, the microphone hears **the assistant itself**, louder than you, because the speaker is centimeters away. Without help, a full-duplex system would interrupt itself constantly.

**The fix:** an **acoustic echo canceller.** The phone knows exactly what signal it sent to the speaker. It builds a running model of how that sound travels to the microphone (bouncing off your face, the table, the room) and **subtracts** the predicted echo from what the microphone picks up. What's left is, ideally, just you.

**The clever part:** the room changes constantly, every time you move your hand, so the model is an **adaptive filter** that re-learns many times a second. The classic algorithm, the **least mean squares** filter, was published by Bernard Widrow and Ted Hoff in 1960, and versions of it still run in nearly every speakerphone.""",
   "full": [
    ("Double talk, the hard case", """The adaptive filter learns by watching the error: whatever's left after subtracting its echo prediction. If only the speaker is playing, all of that error is the filter's mistake, and it can safely adjust. But when you talk at the same time, which engineers call **double talk**, the error includes your voice, and a naive filter will try to "learn" your voice away, smearing its model and letting echo leak through.

So echo cancellers include a **double-talk detector** that freezes or slows learning when both sides are active. Getting that right is most of the art. Modern systems add a neural network after the classic filter to clean up the residue, and the newest voice models are trained end to end on audio that includes their own echo, so they learn to ignore themselves. But the subtraction trick underneath is the same one that made speakerphones usable in the 1970s."""),
    ("Why your car is the hardest room", """A car is a small, hard-walled box with loud speakers close to the microphones and a lot of road noise, which is why in-car voice calls are often the worst. It's also why automakers put microphone arrays in the headliner: several microphones can steer a "beam" of sensitivity toward the driver's mouth and away from the speakers, and give the echo canceller an easier job."""),
   ],
   "sources": ["B. Widrow and M. E. Hoff, 'Adaptive switching circuits,' IRE WESCON Convention Record (1960)", "Standard texts on adaptive filtering and acoustic echo cancellation (e.g. Haykin, Adaptive Filter Theory)", "ITU-T recommendations on echo cancellers, general"]},
 ]}
