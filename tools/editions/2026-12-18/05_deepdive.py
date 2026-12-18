# The Deep Dive, Fri Dec 18, 2026: the Tacoma Narrows Bridge (1940).
# Written from the published record: the Federal Works Agency board report
# (Ammann, von Karman, Woodruff), 1941; the University of Washington model
# studies (Farquharson); Billah and Scanlan, American Journal of Physics, 1991;
# and Washington State DOT histories. No live sources needed.

def deck_compare():
    w, h = 800, 330
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    # left: deep truss (Eldridge's plan); right: shallow plate girder (as built)
    def deck(x0, depth_px, label1, label2, truss):
        top = 60
        out.append('<rect x="%d" y="%d" width="300" height="10" fill="#000"/>' % (x0, top))
        if truss:
            for side in (x0, x0 + 290):
                out.append('<rect x="%d" y="%d" width="10" height="%d" fill="none" stroke="#000" stroke-width="3"/>' % (side, top, depth_px))
            out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="2"/>' % (x0 + 10, top + depth_px, x0 + 290, top + depth_px))
            for i in range(0, 280, 35):
                out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#777" stroke-width="2"/>' % (x0 + 10 + i, top + depth_px, x0 + 45 + i, top + 10))
        else:
            for side in (x0, x0 + 290):
                out.append('<rect x="%d" y="%d" width="10" height="%d" fill="#555"/>' % (side, top, depth_px))
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-dasharray="4 3"/>' % (x0 - 20, top, x0 - 20, top + depth_px))
        out.append('<text x="%d" y="%d" font-size="16" text-anchor="end">%s</text>' % (x0 - 26, top + depth_px / 2 + 5, label2))
        out.append('<text x="%d" y="%d" font-size="18" text-anchor="middle" font-weight="bold">%s</text>' % (x0 + 150, 40, label1))
    deck(90, 200, "Eldridge's plan: open truss", "25 ft", True)
    deck(470, 64, "As built: plate girder", "8 ft", False)
    out.append('<text x="620" y="170" font-size="16" text-anchor="middle">a solid wall, 8 ft tall,</text>')
    out.append('<text x="620" y="192" font-size="16" text-anchor="middle">facing the wind</text>')
    out.append('<text x="240" y="300" font-size="16" text-anchor="middle">wind passes through the web</text>')
    out.append('<text x="400" y="322" font-size="15" text-anchor="middle" font-style="italic">Stiffening depths to the same scale; widths not to scale (staff drawing, simplified)</text>')
    out.append('</svg>')
    return "".join(out)

def twist_mode():
    w, h = 800, 260
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    import math
    # two edges of the deck in side view: one goes up where the other goes down
    pts1, pts2 = [], []
    for i in range(0, 101):
        x = 60 + 6.8 * i
        s = math.sin(math.pi * i / 50.0)
        pts1.append("%.1f,%.1f" % (x, 120 - 55 * s))
        pts2.append("%.1f,%.1f" % (x, 120 + 55 * s))
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="4"/>' % " ".join(pts1))
    out.append('<polyline points="%s" fill="none" stroke="#777" stroke-width="4" stroke-dasharray="10 6"/>' % " ".join(pts2))
    out.append('<line x1="400" y1="30" x2="400" y2="210" stroke="#000" stroke-width="2" stroke-dasharray="3 4"/>')
    out.append('<text x="400" y="230" font-size="16" text-anchor="middle">midspan: the node, where the deck twists but does not rise</text>')
    out.append('<rect x="50" y="40" width="16" height="160" fill="#555"/><rect x="734" y="40" width="16" height="160" fill="#555"/>')
    out.append('<text x="58" y="30" font-size="15" text-anchor="middle">tower</text><text x="742" y="30" font-size="15" text-anchor="middle">tower</text>')
    out.append('<text x="230" y="56" font-size="16" text-anchor="middle">north edge up</text><text x="230" y="196" font-size="16" text-anchor="middle">south edge down</text>')
    out.append('<text x="400" y="252" font-size="15" text-anchor="middle" font-style="italic">The final motion, side view, exaggerated: one twisting wave per half of the main span (staff drawing)</text>')
    out.append('</svg>')
    return "".join(out)

def flutter_loop():
    w, h = 800, 250
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    boxes = [(40, 30, "Deck twists a little"), (440, 30, "Wind hits it at an angle"), (440, 150, "Lift pushes the twist further"), (40, 150, "Deck twists more")]
    for x, y, t in boxes:
        out.append('<rect x="%d" y="%d" width="320" height="60" fill="#fff" stroke="#000" stroke-width="3"/>' % (x, y))
        out.append('<text x="%d" y="%d" font-size="18" text-anchor="middle">%s</text>' % (x + 160, y + 37, t))
    def arr(x1, y1, x2, y2):
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="3"/>' % (x1, y1, x2, y2))
        out.append('<circle cx="%d" cy="%d" r="6" fill="#000"/>' % (x2, y2))
    arr(360, 60, 436, 60); arr(600, 90, 600, 146); arr(440, 180, 364, 180); arr(200, 150, 200, 94)
    out.append('<text x="400" y="240" font-size="15" text-anchor="middle" font-style="italic">Flutter: the motion feeds the force that feeds the motion. No outside rhythm needed (staff drawing)</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "Sunday's wind warning sent me back to the most famous wind failure in engineering, and to the explanation of it you were probably taught in school, which is wrong.",
 "stories": [
  {"id": "tacoma", "label": "History · From the published record",
   "headline": "Galloping Gertie: the elegant bridge that twisted itself apart in a 40-mph wind, and the textbook myth that outlived it",
   "condensed": """On **Nov. 7, 1940**, four months after it opened, the **Tacoma Narrows Bridge** in Washington State twisted itself to pieces in a steady wind of about **40 mph**. It was the third-longest suspension span in the world, **2,800 feet**, and the most slender. It had been nicknamed **"Galloping Gertie"** because its deck rolled up and down in ordinary breezes, and people drove across it for the thrill.

The collapse was filmed from start to finish. The only death was a dog.

The bridge was built slender on purpose. A state engineer, **Clark Eldridge**, had designed it with a **25-foot-deep open truss** stiffening the deck. A famous New York consulting engineer, **Leon Moisseiff**, proposed replacing it with **8-foot solid steel girders**, which was cheaper and, by the leading theory of the day, perfectly safe. The theory was right about the loads it considered. It never considered the wind pushing the deck sideways and twisting it.

The twist: generations of physics textbooks explained the collapse as **resonance**, the wind's rhythm matching the bridge's like a soldier's march. The engineers who investigated it, and the ones who studied it for the next fifty years, said it wasn't. It was **flutter**: a self-feeding motion in which the bridge's own twisting created the force that twisted it further. The difference changed how every long bridge since has been designed.""",
   "art": [(deck_compare(), "The decision that made Gertie gallop. Eldridge's open truss was deep and porous to the wind; Moisseiff's plate girders were shallow and solid. Staff drawing; dimensions are the widely published ones."),
           (twist_mode(), "The motion that destroyed the bridge. After a cable band slipped at midspan, the deck switched from rolling up and down to twisting, one edge rising while the other fell. Staff drawing."),
           (flutter_loop(), "Why 'resonance' is the wrong word. In flutter the wind needn't push in rhythm; the structure's own motion turns a steady wind into a growing push. Staff drawing.")],
   "full": [
    ("A bridge to nowhere much", """In the late 1930s, the Tacoma Narrows was a mile-wide channel of fast tidal water separating the city of Tacoma from the Kitsap Peninsula, home to the Puget Sound Navy Yard at Bremerton. The only ways across were a ferry or a long drive around. People had talked about a bridge for decades. The trouble was money: the traffic across the Narrows was light, and a bridge long enough to clear the channel would be enormous.

The Washington Toll Bridge Authority's engineer, Clark Eldridge, drew up a conventional suspension bridge. Two towers, two main cables, and a deck stiffened by a deep steel truss, a lattice of beams about 25 feet tall running along each side, the sort of thing you see under the roadway of the Golden Gate. It was a sound design. It was also, at an estimated $11 million, more than the federal Public Works Administration was willing to lend for a road that served so few cars.

Enter Leon Moisseiff. If there was a celebrity in American bridge engineering in 1938, it was Moisseiff. He had helped design the Manhattan Bridge, consulted on the Golden Gate and the George Washington Bridge, and was the leading American champion of something called **deflection theory**. He proposed a different stiffening system for Tacoma: instead of deep trusses, solid plate girders only 8 feet deep. It cut the cost dramatically; the bridge was built for about $6.4 million. The federal lenders insisted on Moisseiff's version. Eldridge, overruled, stayed on the project and built it."""),
    ("The theory that made slender bridges possible", """Deflection theory is not a mistake. It's one of the great insights of structural engineering, and it's worth understanding why it seemed to license what Moisseiff did.

The old way of designing a suspension bridge treated the stiffening truss as the thing that carries traffic loads and spreads them out so the cables don't kink under a heavy truck. Deflection theory, worked out in Europe by Josef Melan and developed in America by Moisseiff, pointed out that the cables themselves, hanging heavy under the weight of the deck, resist being deformed. A long, heavy suspension bridge is stiffened mostly by gravity: the dead weight of the deck keeps the main cables taut, and a taut cable is hard to bend. The longer and heavier the bridge, the more of the stiffness comes free, from the cables, and the less you need from the deck.

So bridges got longer and decks got thinner. Moisseiff's theory was used, more or less, on the great spans of the 1930s. The George Washington Bridge opened in 1931 without its planned lower deck and was, for years, astonishingly thin for its length. Engineers began comparing bridges by ratios: Tacoma's deck was 39 feet wide over a 2,800-foot span, about 1 to 72, and its girders were about 1/350th of the span in depth. No major suspension bridge had been anywhere near that slender.

Here's the thing to notice. Deflection theory is about **vertical loads**: the weight of cars and of the bridge itself, pushing down. It said nothing about wind. Wind was handled the way it always had been, as a static sideways pressure, like a heavy hand pressing on the side of the deck. The engineers checked that the deck wouldn't bend too far sideways under that pressure, and it wouldn't. Nobody calculated what the wind might do to a deck that was moving."""),
    ("Gertie gallops", """The deck started moving before the bridge was finished. Construction workers reported it rising and falling in light winds, waves running along the span, and some of them chewed lemons to fight seasickness, according to accounts collected afterward. When the bridge opened on July 1, 1940, the motion had a name. Drivers watched the car ahead disappear into a trough and reappear on a crest. Some came from out of town just for the ride.

The Toll Bridge Authority was worried, and it did what you'd do. It called in Professor Frederick Burt Farquharson of the University of Washington, who built a scale model of the bridge and began testing it in a wind tunnel on campus. Crews installed hold-down cables tying the deck to concrete blocks on shore, and hydraulic buffers at the towers. Some of the cables snapped; the buffers' seals were damaged by sandblasting before painting and didn't work as intended. Farquharson's team was working on fixes, including deflector vanes and holes cut through the girders to let wind pass, when they ran out of time.

It's important to say what the motion was in those four months. It was **vertical**. The deck rose and fell, sometimes by several feet, in up to nine or ten waves along its length. It was alarming. It wasn't destroying the bridge. The two sides of the deck moved together, up and down, and a structure can do that for a long time."""),
    ("The morning of November 7", """The wind that morning was strong but not exceptional, about 40 to 42 miles an hour, steady, out of the southwest. By around 10 a.m. the deck was heaving in large vertical waves, and the bridge was closed to traffic.

Then something small gave way. At midspan, a cable band on the north side, a clamp that held the suspender ropes to the main cable, slipped. That freed the two halves of the main span to move differently. The motion changed character completely. Instead of rolling up and down, the deck began to **twist**: one edge rising while the other fell, with a still line down the middle of the span, a node, where the roadway rotated but didn't rise. The deck rotated as much as roughly 28 degrees each way by commonly cited estimates (some accounts give more), so that on a 39-foot-wide roadway one sidewalk was, at the extremes, well over a story above the other. Streetlamps along the edges whipped through arcs.

On the bridge, Leonard Coatsworth, a news editor at the Tacoma News Tribune, had been driving across with his daughter's cocker spaniel, Tubby. His car stalled as the deck began to tilt. He got out and tried to go back for the dog, was thrown off his feet, and crawled, by his own account, on hands and knees for much of the way to the tower, bloodied, to safety. Farquharson, who'd been on the bridge taking measurements, went out to try to rescue Tubby. The terrified dog bit him. He retreated.

Two local camera shop owners, Barney Elliott and Harbine Monroe, were filming. Their footage is the reason the collapse is the most famous engineering failure in history: a twisting ribbon of concrete and steel that looks almost liquid. Just after 11 a.m., the twisting tore suspenders loose, and a 600-foot section of the main span dropped into the Narrows. More followed. The towers, bent back by the sagging side spans, stood. Tubby went into the water with Coatsworth's car. He was the only death."""),
    ("The report: Ammann, von Kármán and Woodruff", """The federal government convened a board to explain what happened. Its members were about as qualified as three people could be: Othmar Ammann, designer of the George Washington Bridge; Theodore von Kármán, the Caltech aerodynamicist whose name was already attached to the vortex patterns that form behind a blunt object in a flow; and Glenn Woodruff, an engineer with long experience on suspension bridges. Their report came out in March 1941.

It cleared everyone of negligence in the ordinary sense, which was fair: the bridge had been designed to the standards of the day. It also concluded, in effect, that the standards were missing something. The report said the bridge was well designed for static loads, but that its slenderness, its flexibility and its solid, bluff cross-section made it vulnerable to aerodynamic forces nobody had accounted for. It recommended model testing in wind tunnels for future long bridges. That became standard practice.

What the report didn't do was settle the physics. Engineers would argue about exactly what drove the final twisting for decades."""),
    ("The myth", """You may have learned it this way, in a physics class: every structure has a natural frequency. Push a swing at its natural rhythm and small pushes build into big swings. The wind blowing past the bridge shed vortices, little whirlpools, alternately from the top and bottom of the deck, at a regular rhythm. That rhythm matched the bridge's natural frequency. Resonance. Collapse.

It's a lovely story, and it's in a great many textbooks, often with the film. In 1991 two engineers, K. Yusuf Billah and Robert Scanlan, published a paper in the American Journal of Physics with a pointed title: "Resonance, Tacoma Narrows bridge failure, and undergraduate physics textbooks." Their argument was simple. Forced resonance requires the forcing to have a frequency close to the structure's. The vortex-shedding frequency for the Tacoma deck in a 42-mph wind, calculated from von Kármán's own relations, was about 1 cycle per second. The bridge's twisting motion that morning was far slower, about 0.2 cycles per second (roughly 12 twists a minute, per the investigators' observations). They didn't match. Whatever destroyed the bridge, it wasn't the wind pushing in time with it.

Vortex shedding probably did play a role earlier, in Gertie's months of vertical galloping; that's still argued. But the final, fatal motion was something else."""),
    ("Flutter, the real culprit", """Here is the idea that replaced the myth. Imagine the deck twisted slightly, its windward edge tipped up. Now the wind is hitting a tilted surface, and a tilted surface in a wind gets lift, the same way an airplane wing does. If the geometry is wrong (and a flat deck with solid girders on its edges turns out to be exactly wrong), that lift pushes the deck to twist further in the direction it's already going. Then the deck's own stiffness swings it back past center, the other edge comes up, and the wind pushes that way too.

The key word is **self-excited**. In resonance, the outside force has a rhythm and the structure follows it. In flutter, the outside force is steady, a plain 40-mph wind, and the structure's own motion turns that steady push into a rhythmic one, timed perfectly to its own swing, because it is generated by its own swing. Engineers describe it as **negative aerodynamic damping**: instead of the air resisting the motion and calming it, as air usually does, the air feeds energy into it. Once the energy going in exceeds what the steel can dissipate, every cycle is bigger than the last. There's a critical wind speed for this, the flutter speed, and below it nothing much happens. Above it, the motion grows until something breaks.

The deck section mattered enormously. Solid 8-foot girders along each edge, with a flat roadway between them, form what aerodynamicists call an H-section, one of the worst shapes for this. The wind separates at the sharp upstream edge, forms swirls that travel across the deck, and those traveling swirls are what turn twist into lift with the wrong timing. An open truss, like Eldridge's original design, lets the wind pass through, and is much stiffer in torsion besides. Moisseiff's savings bought exactly the cross-section that would flutter at a modest wind speed.

Aircraft engineers already knew about flutter in 1940. Wings had been shaking themselves apart since the First World War. The tragedy of Tacoma, in a sense, is that bridge engineering and aeronautics were separate fields, and the knowledge didn't cross the Narrows in time. Robert Scanlan spent much of his career building the theory that let bridge engineers calculate flutter speeds from wind-tunnel measurements of a deck section; the coefficients engineers measure are still often called Scanlan's flutter derivatives."""),
    ("Afterward", """The replacement bridge opened in 1950 on the old tower foundations. It has a deep, open stiffening truss, 33 feet deep, and slots in the deck to let air through. It was tested in Farquharson's wind tunnel first. It's still in service. A second, parallel bridge, carrying eastbound traffic, opened in 2007, also designed with wind-tunnel testing. The wreck of Gertie lies on the bottom of the Narrows, where it has become an artificial reef for giant Pacific octopuses, and it was listed on the National Register of Historic Places in 1992 so no one can salvage it.

Moisseiff's reputation never recovered. He died in 1943. Engineering historians have mostly been kinder than his contemporaries: he applied the best theory of his day, and the failure revealed the limit of a theory rather than carelessness. Eldridge went on to a career that included building military facilities in the Pacific; he was on Guam when it fell in December 1941 and spent the rest of the war as a prisoner.

There's one more odd footnote, almost too neat to be true but well documented. The state had insured the bridge, and one insurance agent, Hallett French, had pocketed a policy's premium instead of forwarding it, betting that a brand-new bridge would never fall down. It did. He went to prison."""),
    ("What Tacoma teaches, and what it doesn't", """The usual lesson is "test in a wind tunnel," and that's real: every major long-span bridge since has been tested aerodynamically, and decks are now shaped like flattened airfoils or built with open trusses and slots. The Bronx-Whitestone Bridge in New York, a slender plate-girder sister completed in 1939, was stiffened with trusses and later fitted with fairings to tame its own motion, and it stands.

The deeper lesson is about where a theory stops. Deflection theory was a brilliant, correct answer to the question it asked: how stiff does a deck need to be to carry traffic? It became dangerous when people forgot it hadn't asked a second question: what happens when the wind moves the deck? Every engineer has a version of this in their own field: a model so good at what it covers that the things it leaves out become invisible. A margin of safety only protects you against the failure modes you've written down.

And there's the myth itself, which is a lesson about how engineering knowledge travels. A vivid film plus a simple explanation is almost unkillable. Fifty years after the investigators knew better, students were still learning "resonance." Which is a decent reason to keep reading the original reports, and a decent reason, on a windy weekend, to respect a steady wind more than a gusty one. Gertie fell in a breeze she should have ignored."""),
    ('How you test a bridge in a wind tunnel now', 'After Tacoma, wind-tunnel testing went from a research curiosity to a requirement for long spans, and the methods are worth knowing because they\'re a nice example of engineering by scale model.\n\nThe cheapest and most common test is the **section model**. Engineers build a short, rigid slice of the deck, often at somewhere around 1:50 to 1:80 scale, exact in its cross-section (railings, curbs, fairings, even the gaps in the median), and mount it on springs in the tunnel so it can bounce and twist. The spring stiffnesses are chosen so the model\'s ratio of bounce frequency to twist frequency matches the real bridge\'s. Then they turn up the wind and watch. Above some speed the model starts to twist on its own and the motion grows instead of dying out; that speed, scaled back up, is the bridge\'s predicted flutter speed. They also measure the aerodynamic forces on the section as it moves, the "flutter derivatives" Scanlan formalized, which feed into computer models of the full bridge.\n\nFor the biggest or most unusual bridges, there\'s the **full aeroelastic model**: a whole bridge at small scale, with cables, towers and a deck built so its stiffness and mass distribution mimic the real one. These are expensive and fiddly but capture effects a section can\'t, like the way the wind changes along the span and how the towers move.\n\nThere\'s a catch in all of this, which bridge aerodynamicists worry about constantly. A small model in a modest wind doesn\'t have the same **Reynolds number** as the real bridge in a real wind. The Reynolds number compares the air\'s inertia to its viscosity, and it governs where the flow separates from the surface, which matters enormously for sharp-edged shapes and less for rounded ones. Engineers get around it partly by choosing deck shapes with sharp edges, where the flow separates at the same place no matter the scale, so the model behaves like the full-size bridge. It\'s one of those quiet design choices that only make sense once you know the test it has to pass.\n\nToday the wind tunnel shares the work with computational fluid dynamics, simulations of the flow around the deck. For a major bridge, engineers still build the model. Tacoma bought the industry a deep respect for the difference between a calculation and a test.'),
    ('The shapes that came after', "Look at a modern long-span suspension bridge and you'll usually see one of two answers to Gertie. The first is the American answer of the 1950s and 60s: a deep, open stiffening truss, heavy and stiff in torsion, that lets the wind through. The Mackinac Bridge in Michigan, opened in 1957, was designed by David Steinman with an open-grid deck and a deep truss specifically with Tacoma in mind.\n\nThe second is the British answer, first used on the Severn Bridge in 1966: a shallow, closed steel box, shaped in cross-section like a flattened airfoil with pointed edges. It's light, cheap and stiff in torsion because a closed box resists twisting far better than an open section, and its streamlined shape keeps the airflow attached instead of shedding it in swirls. Most of the world's longest suspension spans since then, in Europe and Asia, use some form of streamlined box, sometimes split into two or three boxes with gaps between them to let air pass. The Akashi Kaikyo Bridge in Japan, the long-span record holder for decades, went back to a deep truss, tested exhaustively in one of the largest wind tunnels ever built for a bridge.\n\nBoth answers are descendants of the same lesson: the deck has to be stiff against twisting and kind to the wind, and you prove it with a model before you build it."),
   ],
   "sources": ["Federal Works Agency, 'The Failure of the Tacoma Narrows Bridge' (Ammann, von Kármán, Woodruff), March 1941", "F. B. Farquharson et al., 'Aerodynamic Stability of Suspension Bridges,' University of Washington Engineering Experiment Station Bulletin 116 (1949-1954)", "K. Y. Billah and R. H. Scanlan, 'Resonance, Tacoma Narrows bridge failure, and undergraduate physics textbooks,' American Journal of Physics 59 (1991)", "Washington State Department of Transportation, Tacoma Narrows Bridge history pages", "Richard Scott, 'In the Wake of Tacoma: Suspension Bridges and the Quest for Aerodynamic Stability' (ASCE Press, 2001)", "Figures (span, depths, costs, wind speed, twist angle and frequencies) are the widely published ones; some vary slightly between sources"]},
 ]}
