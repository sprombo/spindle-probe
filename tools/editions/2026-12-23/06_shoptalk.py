# Shop Talk, Wed Dec 23, 2026. Breguet range (Voyager), blowing snow
# (Iowa closures), catching a ship (Starship), Merkle trees (HN).
# Worked numbers are the staff's, assumptions stated.

import math as _m

def range_curve(w=820, h=330):
    """Breguet range vs fuel share, staff assumptions."""
    left, top, pw, ph = 90, 20, 690, 240
    k = 375 * (0.8 / 0.4) * 27
    ymax = 30000.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for v in (0, 10000, 20000, 30000):
        y = top + ph * (1 - v / ymax)
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#bbb"/><text x="%d" y="%.1f" font-size="16" text-anchor="end">%s</text>' % (left, y, left + pw, y, left - 8, y + 5, "{:,}".format(v)))
    pts = []
    for i in range(0, 77):
        f = i / 100.0
        pts.append("%.1f,%.1f" % (left + pw * f / 0.8, top + ph * (1 - k * _m.log(1 / (1 - f)) / ymax)))
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="4"/>' % " ".join(pts))
    y25 = top + ph * (1 - 24987 / ymax)
    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#000" stroke-width="2" stroke-dasharray="8,5"/><text x="%d" y="%.1f" font-size="17">around the world</text>' % (left, y25, left + pw, y25, left + 10, y25 - 8))
    f = (7011 - 106) / 9694.5
    xv, yv = left + pw * f / 0.8, top + ph * (1 - k * _m.log(1 / (1 - f)) / ymax)
    out.append('<circle cx="%.1f" cy="%.1f" r="9" fill="#fff" stroke="#000" stroke-width="4"/><text x="%.1f" y="%.1f" font-size="17">Voyager</text>' % (xv, yv, xv + 8, yv + 32))
    for v in (0, 20, 40, 60, 80):
        out.append('<text x="%.1f" y="%d" font-size="16" text-anchor="middle">%d%%</text>' % (left + pw * v / 80.0, top + ph + 24, v))
    out.append('<text x="%d" y="%d" font-size="17" text-anchor="middle">share of takeoff weight burned as fuel (vertical: range in miles)</text>' % (left + pw / 2, h - 12))
    out.append('</svg>')
    return "".join(out)

def merkle(w=820, h=320):
    """Eight pages hashed into a tree; the proof for page 3 highlighted."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    levels = [8, 4, 2, 1]
    ys = [240, 170, 100, 30]
    pos = {}
    for l, n in enumerate(levels):
        for i in range(n):
            pos[(l, i)] = 60 + (i + 0.5) * 700.0 / n
    for l in range(3):
        for i in range(levels[l]):
            out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#000" stroke-width="2"/>' % (pos[(l, i)], ys[l], pos[(l + 1, i // 2)], ys[l + 1] + 34))
    path = {(0, 2), (1, 1), (2, 0), (3, 0)}
    proof = {(0, 3), (1, 0), (2, 1)}
    for (l, i), x in pos.items():
        fill, ink = ("#333", "#fff") if (l, i) in proof else (("#bbb", "#000") if (l, i) in path else ("#fff", "#000"))
        ww = 62 if l < 3 else 110
        out.append('<rect x="%.1f" y="%d" width="%d" height="34" fill="%s" stroke="#000" stroke-width="2"/>' % (x - ww / 2.0, ys[l], ww, fill))
        t = "root" if l == 3 else ("p. %d" % (i + 1) if l == 0 else "")
        if t:
            out.append('<text x="%.1f" y="%d" font-size="16" fill="%s" text-anchor="middle">%s</text>' % (x, ys[l] + 23, ink, t))
    out.append('<text x="410" y="302" font-size="17" text-anchor="middle">To prove page 3: send the three black boxes. The reader computes the gray ones.</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Four explainers hung on today's news: the equation behind the Deep Dive, why a plowed freeway closes, how to stop a falling building in midair, and a family tree for documents.",
 "stories": [
  {"id": "breguet", "label": "Explainer · Aerodynamics; worked numbers are the staff's",
   "headline": "The equation that says how far you can go, and why the last thousand miles cost the most",
   "condensed": """**The hook:** today's Deep Dive is about an airplane that was 72 percent fuel. Here's the formula that made it so.

For a propeller airplane, the **Breguet range equation** reads, in miles:

**range = 375 × (η ÷ c) × (L/D) × ln(start weight ÷ end weight)**

**η** is propeller efficiency. **c** is how many pounds of fuel the engine burns per horsepower per hour. **L/D**, lift over drag, says how many pounds of airplane each pound of thrust holds up. The 375 only fixes the units.

**Put *Voyager* in.** Start weight 9,694.5 pounds, end weight about 2,790. The ratio is 3.47, and its natural log is **1.25.** The commonly quoted L/D is **27.** I'll assume 80 percent propeller efficiency and a burn of 0.40.

**375 × 2 × 27 × 1.25 = about 25,200 miles.** The official distance was **24,987.**

**Don't be too impressed.** I picked reasonable values for two of those numbers, and a different L/D of 21 also appears in print, which would leave it more than 5,000 miles short. What the sum shows is that the trip was just barely possible, on paper as in life.""",
   "art": [(range_curve(), "Range against the share of takeoff weight that's burned, using the staff's assumed efficiency. The curve bends upward: near the right-hand side, each extra point of fuel share buys far more distance than it does on the left. Getting there is what's hard. Staff arithmetic.")],
   "full": [
    ("Where the logarithm comes from", """Think of it one gallon at a time. At any moment, the distance you get from a pound of fuel depends on how heavy you are: a light airplane needs less thrust, so it goes farther. At the start of its trip, *Voyager* weighed three and a half times what it did at the end. So the **last** pound of fuel carried it about **3.5 times as far** as the first.

Add up all those pounds, each worth a bit more than the one before, and the sum is a natural logarithm. The same formula runs rockets, where it's called the rocket equation, for the same reason: the thing you're burning is also the thing you're carrying.

The logarithm works against you in one direction. Suppose you've designed an airplane with a weight ratio of 2 and you'd like to double its range by adding fuel. You don't need a ratio of 4 because it's twice 2. You need it because **2 squared** is 4. To triple the range, you need 8. The structure to hold that much fuel doesn't exist."""),
    ("Three levers, and which one is cheap today", """An engineer with this equation has three knobs, and they **multiply**. Ten percent better on each gives 33 percent more range.

Now swap in a battery. The formula changes in one important way: **a battery doesn't get lighter as it empties.** No logarithm. You carry the full weight to the end. Electric airplanes start with less energy per pound and lose this bonus as well.

It matters much less on the ground. A car doesn't fight gravity to stay up, and at steady speed most of its effort goes into pushing air, which doesn't care what you weigh. That's why batteries suit cars early and airplanes late."""),
   ],
   "sources": ["Breguet range equation for propeller aircraft: standard texts (e.g. J. D. Anderson, Introduction to Flight)", "Voyager weights and L/D: see the Deep Dive; the lower L/D of 21 is from the Museum of Flight's page on its replica, via search summary", "Propeller efficiency of 0.8 and fuel burn of 0.40 lb per hp-hour are the staff's assumptions"]},

  {"id": "blowing", "label": "Explainer · Winter highways; worked numbers are the staff's",
   "headline": "Why they close a freeway that's already been plowed",
   "condensed": """**The hook:** I-35 and long stretches of I-80 are shut in Iowa this morning. The plows work fine. The trouble is that in open country, a blizzard doesn't need any new snow at all.

**What a blizzard is, officially:** sustained winds or frequent gusts of **35 mph** or more, with snow in the air cutting visibility below **a quarter mile**, for at least **three hours.** Notice what's missing: any amount of snowfall.

**How it works:** once the wind near the ground passes some threshold, often around **15 to 25 mph** for dry, loose snow, grains start to hop. Each one lands and knocks loose others. Above that, the amount moved climbs steeply, roughly with the **cube** of wind speed or faster. So a 40 mph wind can move about **eight times** what a 20 mph wind does.

**The road's bad luck:** a freeway is a notch or a bump in a flat plain. Wind slows behind anything, and where it slows, it drops its load. A plowed lane can drift shut within the hour.

**Why you can't just drive slowly:** on ice, if you can see **100 feet**, the speed at which you can still stop in time is about **17 mph**. The truck behind you is doing 40.""",
   "full": [
    ("The sum behind 17 miles an hour", """Stopping takes two distances. First the road you cover while you're reacting, say a second and a half. Then the braking itself, which goes with the **square** of speed and depends on grip. On dry pavement tires can brake at around 0.7 of gravity. On ice, call it **0.15.**

At 45 mph that comes to about **100 feet** to react and **450** to stop: 550 feet, close to two football fields. If you can see a quarter mile, fine. In a whiteout, where you see the hood and a reflector, you're driving into a place you haven't seen yet.

Run it backward from a visibility of 100 feet and you get 17 mph. Everyone would have to do it. That's the actual reason for closing. A closed gate protects you less from the weather than from **the spread of speeds**: one careful driver at 15 and one confident driver at 50 is how a pileup starts, and once it has, ambulances can't get in either."""),
    ("The fence that works by being full of holes", """If you've driven across Wyoming or eastern Nevada, you've seen slatted wooden fences standing in empty fields, well back from the road. They aren't walls. **About half** of each fence is gap.

A solid wall makes a violent eddy and a short, steep drift, then stops working. A fence with holes **slows** the wind gently over a long distance, and the snow settles in a long, low pile behind it. A tall one can store an astonishing amount. The rule of thumb is to set it back about **35 times its height** from the road, so a 12-foot fence stands some 420 feet away. Too close, and you've built a machine for burying the highway.

It's hard to beat the economics. Snow caught by a fence doesn't have to be plowed, and it's been found to cost many times less than pushing it off the road, year after year, with no driver and no diesel."""),
   ],
   "sources": ["NWS blizzard criteria: established definition", "Blowing snow thresholds, wind-speed scaling and fence setback of 35 times height: standard results from R. D. Tabler's snow-control work", "Stopping distances: staff arithmetic with 1.5 s reaction time and friction of 0.15", "Closures: see the Weather Desk"]},

  {"id": "catch", "label": "Explainer · Control; worked numbers are the staff's",
   "headline": "How to stop a falling building in midair: the arithmetic of Tuesday's ship catch",
   "condensed": """**The hook:** Starship's upper stage fell out of the sky on Tuesday, lit its engines, and stopped between two steel arms. How exact does that have to be?

**A made-up but reasonable case:** say the ship is falling at **90 meters per second**, about 200 mph, when the engines light. Suppose they slow it at one g, over and above holding up its weight. It needs **413 meters** and about **9 seconds** to stop.

**Now light the engines a tenth of a second late.** The ship is 9 meters lower than planned. If nothing else changes, it reaches the arms still moving at **13 meters per second**, or **30 mph.** That's a crash.

**But something else does change.** The computer notices. To stop in 404 meters instead of 413, it needs just **2 percent** more braking. A small push of the throttle, early, erases the whole error.

**That's the secret of the catch.** It isn't perfect timing. It's **measuring constantly and correcting early**, while corrections are cheap.""",
   "full": [
    ("Why late corrections are ruinous", """Take the same ship and suppose the computer doesn't notice the 9-meter error until it's **50 meters** up. By then it has far less room than it should, and the engines may already be near full. The correction that cost 2 percent at the top might cost 20 or 30 percent at the bottom, and there may not be 20 percent to give.

Every driver knows this. Look far ahead and a fingertip on the wheel is enough. Look at the bumper in front of you and you'll be sawing from side to side.

It's also a good rule for anyone steering a car by **remote control**. The signal takes time to come and go, so every correction arrives late. Delay in a loop is worse than weakness. A strong motor with a slow signal will overshoot and swing, while a weaker one with a quick signal settles down. When a remote vehicle feels twitchy, look at the **lag** before you touch the gain."""),
    ("The arms help, too", """The tower isn't only a target. The arms can **move**, closing and sliding to meet the ship, so the two share the job of finding each other.

And the last contact is gentle by design. Suppose the ship settles at **1 meter per second** and the arms and their cushions give by **half a meter.** Stopping it then takes only an extra 1 meter per second squared, about **10 percent** on top of its weight. Take the same landing on rigid arms that give by two centimeters, and the extra is **25 meters per second squared**, about two and a half times its weight. Steel would bend, or hooks would shear.

Give is what turns a blow into a load. That's as true of a truck's suspension, a climbing rope and your knees as it is of a rocket tower."""),
   ],
   "sources": ["Stopping distance v²/2a and residual speed: staff arithmetic. The 90 m/s, one-g net braking, 1 m/s contact speed and cushion travel are illustrative assumptions, not SpaceX figures", "Catch as reported: see Nation and World"]},

  {"id": "merkle", "label": "Explainer · Computing; inspired by a series read via Hacker News",
   "headline": "A family tree for documents: how to prove one page out of a million with twenty short numbers",
   "condensed": """**The hook:** a nicely written series on **hash-based signatures** was on the front page of Hacker News this morning. The idea underneath it is one of the most useful in computing, and you can hold it in your head.

**Start with a fingerprint.** A **hash function** takes any file and gives back a short, fixed-size number. Change one comma and the number comes out completely different. Nobody knows how to make two files with the same one.

**Now a stack of pages.** Fingerprint each page. Take the fingerprints in pairs and fingerprint each **pair**. Then pairs of those. Keep going until there's one number left at the top, called the **root**. The structure is a **Merkle tree**, after Ralph Merkle, who described it in **1979**.

**The magic:** publish only the root. Later, to prove that a certain page was in the stack, you don't show the stack. You hand over the page and the **sibling** at each level. The other person redoes the sums on the way up and checks that they land on the root.

**The price:** one number per level. For **a million pages** that's **20 numbers** of 32 bytes each: **640 bytes.** For a billion pages, 30 numbers.""",
   "art": [(merkle(), "Eight pages. To prove page 3, you need only its neighbor and one box from each level above, shown in black. The reader works out the gray boxes and compares the last with the published root. Staff drawing.")],
   "full": [
    ("Where you've already used it", """**Git**, the tool programmers use to track changes, is a close cousin, which is why nobody can quietly edit old history. **Bitcoin** uses one in every block. When your browser visits a secure website, public logs of certificates are kept in Merkle trees, so a certificate authority can't issue a fake in secret. File systems use them to find a rotted disk block, and download tools use them to learn **which piece** arrived damaged instead of starting over."""),
    ("Why it matters for the quantum problem", """The usual digital signature rests on number problems a large quantum computer could crack. A fingerprint function doesn't have that weakness. So there's an old idea, now being standardized, of building signatures from **nothing but hashes.**

The catch: the simplest hash-based key is safe to use only **once**. Use it twice and you've given away enough to forge a third. That's where the tree comes in. Make a million one-time keys, put them at the bottom of a tree, and publish the **root** as your public key. Each signature uses up one leaf and includes the 20 numbers that prove the leaf belongs. **One key on your business card, a million signatures.**

What remains is bookkeeping: you must never use the same leaf twice. It's the same discipline as Jeana Yeager's fuel log. The mathematics is safe as long as somebody keeps honest count. Newer versions avoid even that, by picking from a tree so vast that you'd never land on the same leaf twice."""),
   ],
   "sources": ["Ralph Merkle's 1979 thesis; hash-based signature standards (NIST FIPS 205 and SP 800-208): established", "Hook: 'Merkle Trees: One Key for Many Signatures,' upcoder.com, via Hacker News item 50990518 (title read; explanation here is the staff's own)", "Proof size: staff arithmetic, 20 × 32 bytes"]},
 ]}
