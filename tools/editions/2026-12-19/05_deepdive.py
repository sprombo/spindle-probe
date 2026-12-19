# The Deep Dive, Sat Dec 19, 2026. The de Havilland Comet, 1952-1958.
# Written from the published record: the Cohen Inquiry report (1955), RAE
# test summaries, the FAA Lessons Learned library, and Paul Withey's later work.

def hoop_diagram():
    """Pressurized cylinder: hoop stress and a cutout's stress concentration."""
    w, h = 800, 360
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    # left: cross-section of fuselage
    cx, cy, r = 190, 180, 120
    out.append('<circle cx="%d" cy="%d" r="%d" fill="#eee" stroke="#000" stroke-width="6"/>' % (cx, cy, r))
    out.append('<text x="%d" y="%d" font-size="20" text-anchor="middle">cabin air</text>' % (cx, cy - 6))
    out.append('<text x="%d" y="%d" font-size="17" text-anchor="middle">pushes out on the skin</text>' % (cx, cy + 18))
    import math
    for k in range(8):
        a = k * math.pi / 4
        x1, y1 = cx + (r - 60) * math.cos(a), cy + (r - 60) * math.sin(a)
        x2, y2 = cx + (r - 12) * math.cos(a), cy + (r - 12) * math.sin(a)
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#555" stroke-width="3"/>' % (x1, y1, x2, y2))
        out.append('<circle cx="%.1f" cy="%.1f" r="4" fill="#555"/>' % (x2, y2))
    out.append('<path d="M%d %d A %d %d 0 0 1 %d %d" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>' % (cx - r - 22, cy, r + 22, r + 22, cx, cy - r - 22))
    out.append('<text x="%d" y="%d" font-size="17" text-anchor="middle" font-style="italic">hoop stress = p r / t</text>' % (cx, 30))
    out.append('<text x="%d" y="%d" font-size="15" text-anchor="middle">p: pressure difference, r: radius, t: skin thickness</text>' % (cx, h - 12))
    # right: plate with a hole
    px, py, pw, ph = 430, 60, 330, 240
    out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#fff" stroke="#000" stroke-width="3"/>' % (px, py, pw, ph))
    hx, hy = px + pw / 2, py + ph / 2
    for i in range(9):
        y = py + 15 + i * 26
        if abs(y - hy) < 42:
            bend = 46 if y < hy else -46
            out.append('<path d="M%d %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f S %.1f %.1f, %d %.1f" fill="none" stroke="#777" stroke-width="2"/>' % (px, y, hx - 90, y, hx - 40, hy - bend, hx, hy - bend, hx + 90, y, px + pw, y))
        else:
            out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#bbb" stroke-width="2"/>' % (px, y, px + pw, y))
    out.append('<circle cx="%.1f" cy="%.1f" r="30" fill="#fff" stroke="#000" stroke-width="3"/>' % (hx, hy))
    out.append('<circle cx="%.1f" cy="%.1f" r="7" fill="#000"/><circle cx="%.1f" cy="%.1f" r="7" fill="#000"/>' % (hx, hy - 30, hx, hy + 30))
    out.append('<text x="%.1f" y="%.1f" font-size="16" text-anchor="start">3x stress here</text>' % (hx + 14, hy - 62))
    out.append('<text x="%d" y="%d" font-size="17" text-anchor="middle" font-style="italic">a hole bends the stress around it</text>' % (px + pw / 2, 30))
    out.append('<text x="%d" y="%d" font-size="15" text-anchor="middle">load pulls left and right; lines show the path of stress</text>' % (px + pw / 2, h - 12))
    out.append('</svg>')
    return "".join(out)

def energy_bars():
    """Stored energy per cubic meter: air vs water at the Comet's cabin pressure."""
    w, h = 800, 240
    left = 230
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<text x="%d" y="28" font-size="18" text-anchor="middle" font-style="italic">Energy released per cubic meter if the skin splits at 8.25 psi (staff arithmetic)</text>' % (w // 2))
    out.append('<text x="%d" y="88" font-size="18" text-anchor="end">Compressed air</text>' % (left - 12))
    out.append('<rect x="%d" y="64" width="520" height="38" fill="#333"/>' % left)
    out.append('<text x="%d" y="128" font-size="16">about 14,000 joules: a bomb-like burst</text>' % left)
    out.append('<text x="%d" y="188" font-size="18" text-anchor="end">Water</text>' % (left - 12))
    out.append('<rect x="%d" y="166" width="2" height="38" fill="#333"/>' % left)
    out.append('<text x="%d" y="190" font-size="16">under 1 joule: a leak. Bar drawn to scale.</text>' % (left + 12))
    out.append('</svg>')
    return "".join(out)

def life_compare():
    """Why the early test misled: a schematic of fatigue life."""
    w, h = 800, 300
    left = 280
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<text x="%d" y="26" font-size="18" text-anchor="middle" font-style="italic">Fatigue life, schematic (not to scale)</text>' % (w // 2))
    rows = [("1953 company test section", "first loaded to about twice cabin pressure,", "then cycled: lasted many thousands", 480, "#ddd"),
            ("1954 RAE tank, G-ALYU", "a real airliner, never overloaded:", "failed at about 3,060 cycles in all", 150, "#555"),
            ("G-ALYP (Elba)", "broke up in service at", "about 1,290 flights", 64, "#000")]
    for i, (name, l1, l2, bw, fill) in enumerate(rows):
        y = 56 + i * 80
        out.append('<text x="%d" y="%d" font-size="17" text-anchor="end">%s</text>' % (left - 12, y + 22, name))
        out.append('<rect x="%d" y="%d" width="%d" height="32" fill="%s" stroke="#000"/>' % (left, y, bw, fill))
        out.append('<text x="%d" y="%d" font-size="14" font-style="italic">%s %s</text>' % (left, y + 52, l1, l2))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "The world's first jet airliner was beautiful, fast and British, and for two years it was the future. Then two of them came apart in the sky over the Mediterranean, three months apart, and nobody could say why. This is the story of how a country solved it, and of the test that should have caught it but instead said everything was fine.",
 "stories": [
  {"id": "comet", "label": "History · From the published record",
   "headline": "Neither money nor manpower: the de Havilland Comet, the water tank at Farnborough, and the test that lied",
   "condensed": """**The short version:** In May 1952, the de Havilland Comet began the world's first scheduled jet airliner service. It flew twice as high and nearly twice as fast as the propeller planes it replaced, with a pressurized cabin so quiet passengers could hear each other talk. In **January 1954**, a BOAC Comet broke up over the sea near **Elba**, killing all **35** aboard. In **April**, another broke up near **Naples**, killing **21**. The fleet was grounded.

Winston Churchill ordered that the cost of solving the mystery be reckoned "neither in money nor in manpower." The Royal Navy dragged the sea floor off Elba for wreckage, and at the Royal Aircraft Establishment in Farnborough, engineers sank a whole Comet into a giant **water tank** and pumped up its cabin, over and over, as if it were flying. After about **3,060** pressure cycles, counting its airline service, the fuselage **split open from the corner of a window cutout.** A recovered piece of the Elba plane's roof showed the same thing: a **fatigue crack** that began at a small hole near a window.

**The twist:** de Havilland had tested for exactly this, and the test had passed with a wide margin. But the test section had first been loaded to about **twice normal cabin pressure**, and that overload quietly made it tougher than any airplane in service. The test measured a stronger airplane than the one passengers flew in.

**Why it matters today:** every airliner since is designed on the assumption that cracks will form, and must be found and survive until they are. The window shapes, the inspection schedules, the full-scale fatigue tests of real production parts: all of it traces back to two crashes in 1954.""",
   "art": [(hoop_diagram(), "Left: cabin pressure pushes outward everywhere on the fuselage skin, and the skin carries it as tension around the circumference (hoop stress). Right: any opening in a stressed plate forces the stress to flow around it, piling up at the edges. For a round hole in a wide plate, the peak is exactly three times the stress far away; sharper corners make it worse. Staff drawing."),
           (life_compare(), "The core of the mystery, schematically. The company's 1953 test section had been overloaded before its fatigue test and lasted far longer than airplanes in service. Bar lengths are illustrative only; the in-service and tank figures are those in the published record, which sources report slightly differently."),
           (energy_bars(), "Why the tank was full of water: the staff's own arithmetic for the energy released if one cubic meter of air or water at the Comet's 8.25 psi cabin pressure difference suddenly escapes (assumptions in the text). The water bar is drawn to scale; it is almost invisible.")],
   "full": [
    ("I. The jet age arrives early, and British", """At the end of the Second World War, Britain had something nobody else had in quantity: experience building jet engines. A government committee chaired by Lord Brabazon had spent the war years planning what Britain's airliners should be after the war, and one of its ideas, Type IV, was a jet-powered mail and passenger plane. The de Havilland company took it on. Its chief designer, Ronald Bishop, and the company's founder, Geoffrey de Havilland, had built the wooden Mosquito, one of the fastest aircraft of the war. They knew speed.

The airplane they produced, the DH.106 Comet, first flew on July 27, 1949. It was startling to look at. The four de Havilland Ghost engines weren't hung under the wings in pods; they were buried inside the wing roots, two on each side, so the wing was clean and the whole airplane looked like a single swept shape. It cruised around 480 miles an hour, high in the thin air near 40,000 feet, above most weather. On May 2, 1952, BOAC flew the first scheduled jet passenger service in the world, London to Johannesburg.

Passengers loved it. The vibration of piston engines was gone. The cabin was pressurized so that at 40,000 feet the air inside felt like it did at about 8,000 feet. That pressure difference is the heart of this story. To hold it, the cabin had to be a sealed aluminum tube that pushed outward with a force of 8.25 pounds on every square inch of its skin, every flight, and then relaxed when the plane came back down. The Comet flew higher than any airliner before it, so it ran a bigger pressure difference than any airliner before it.

For two years the Comet was the most advanced passenger aircraft in the world. Orders came from airlines in France, Canada, Japan and the United States. Boeing's 707 was still years away. Britain, broke and diminished after the war, had a world-beater."""),
    ("II. Early warnings that pointed the wrong way", """There were accidents early on, and each seemed to have its own explanation. In October 1952 a Comet failed to get airborne at Rome and ran off the runway; in March 1953 a Canadian Pacific Comet crashed on takeoff at Karachi, killing 11. Both were traced to the wing stalling if the nose was raised too early, a handling trap that was fixed with a changed wing leading edge and pilot training.

On May 2, 1953, a year to the day after the first service, a BOAC Comet broke up in a violent thunderstorm after leaving Calcutta. All 43 aboard died. The Indian inquiry concluded that the airframe had been overstressed, either by the storm's gusts or by the pilot's control inputs while fighting them. It was a structural failure in the air, but it had an obvious external cause. Nobody connected it to what was coming.

This is a recurring pattern in engineering disasters: when each failure has a plausible local explanation, the common thread hides. Every explanation was reasonable. None of them was the whole story."""),
    ("III. 'George How Jig, did you get my...'", """On January 10, 1954, BOAC Flight 781, a Comet registered G-ALYP, took off from Ciampino Airport in Rome for London with 29 passengers and six crew. G-ALYP was the very first production Comet, the airplane that had flown the inaugural Johannesburg service. Its captain, Alan Gibson, was chatting by radio with another BOAC aircraft, an Argonaut flying behind, comparing weather.

About twenty minutes after takeoff, climbing through roughly 27,000 feet near the island of Elba, Gibson began a sentence to the other plane, "George How Jig, did you get my..." and stopped. That was the last anyone heard from the Comet. Fishermen near Elba saw burning wreckage fall into the sea. Everyone aboard died.

BOAC grounded its Comets on its own. A committee under Sir Charles Abell went through the airplane looking for anything that could cause a sudden catastrophe: engine turbine discs flying apart, fuel fires, flutter, control failures. It recommended about fifty modifications, mostly to guard against fire and engine failure, and the Comets went back into service on March 23, 1954. Nobody had found a cause. They had guarded against everything they could think of.

Two weeks later, on April 8, a Comet registered G-ALYY, flying for South African Airways, climbed out of Rome for Cairo. Near Naples, at cruising altitude, it went silent. Twenty-one people died. The sea there was too deep for salvage.

The Comet's certificate of airworthiness was withdrawn. The world's first jet airliner was finished as a going concern, and Britain's lead with it, unless someone could say exactly what had happened."""),
    ("IV. Two investigations, at sea and in a tank", """The government turned the problem over to the Royal Aircraft Establishment at Farnborough, the state's aeronautical laboratory, under its director, Sir Arnold Hall. Churchill's instruction was unambiguous: "The cost of solving the Comet mystery must be reckoned neither in money nor in manpower."

The first investigation was at sea. Off Elba, the wreckage lay a few hundred feet down, deep but workable for the time. The Royal Navy, working with Italian fishing boats and using underwater television cameras, an experimental technology in 1954, searched the sea floor and brought up wreckage piece by piece. Eventually they recovered the majority of the airplane. At Farnborough, the pieces were laid out on a full-size wooden frame in the shape of a Comet, a reconstruction method that every major crash investigation still uses. The way the pieces were torn and scorched, and which parts had fallen where, told the investigators that the fuselage had burst first, at altitude, and that everything else, the fire, the breakup of the wings, followed from that.

The second investigation was on the ground, and it's the one engineers still talk about. Hall's team took a Comet out of BOAC's grounded fleet, G-ALYU, and built a steel tank around its fuselage, with the wings sticking out through seals. They filled the fuselage with water and the tank around it with water, and then, on a cycle of a few minutes, pumped up the water inside the cabin to the pressure difference of a flight and let it back down. Hydraulic jacks flexed the wings at the same time, to mimic the loads of flight. Each cycle was one flight, compressed into minutes, around the clock.

Why water? Because if a fuselage full of compressed air splits, it explodes. The energy stored in compressed gas is released all at once and tears the structure into pieces, destroying the very evidence you need. Water is almost incompressible, so it stores almost no energy at the same pressure. When a water-filled fuselage cracks, it leaks. The pressure drops at once, the crack stops, and you can walk up and look at it.

How big is that difference? Here is the staff's own arithmetic, using only textbook properties. Take one cubic meter of air at the Comet's cabin pressure difference, 8.25 psi or about 57 kilopascals above the outside, and let it expand to outside pressure. Treating the expansion as isothermal, the work it can do on its surroundings comes to roughly 14,000 joules. The same cubic meter of water, compressed by the same pressure, stores energy equal to half the pressure squared times water's compressibility, about 4.6 times ten to the minus ten per pascal, which comes to less than one joule. A Comet's cabin held dozens of cubic meters. In air, a split is a bomb. In water, it's a puddle."""),
    ("V. The crack", """G-ALYU had already flown about 1,230 airline flights before it went into the tank. The tank added cycle after cycle. In late June 1954, after the equivalent of about 1,830 more (sources split the total of roughly 3,060 slightly differently), the pressure dropped. The fuselage had cracked open, the crack starting at a corner of the forward escape hatch window, a cutout in the cabin roof, and running along the skin.

That was far fewer cycles than anyone had expected. A fatigue crack had grown from the corner of an opening until the skin couldn't hold.

Then the sea delivered the confirmation. In August, a fishing trawler brought up a piece of G-ALYP's cabin roof, the section that carried the windows for the automatic direction-finding radio aerials, two small openings near the top of the fuselage. Examined at Farnborough, the skin around one of those windows showed the telltale marks of fatigue: a crack that began at the edge of a small fastener hole by the window corner and grew, flight by flight, until the roof tore open in a single instant at altitude. G-ALYP had flown about 1,290 pressurized flights.

The tank and the wreckage agreed. The Comets had not been brought down by bombs, fire or turbines. They had been brought down by the cabin pressure itself, applied a thousand times."""),
    ("VI. What fatigue is, and why a window corner is the worst place for it", """Metal fatigue sounds mysterious, but the idea is simple. Bend a paper clip back and forth: no single bend is anywhere near enough to break it, but after a few dozen, it snaps. Each load cycle, even one well below what the metal can handle once, does a tiny amount of permanent damage at the most highly stressed spot. Eventually a microscopic crack forms, and each further cycle grows it a little. When the crack is long enough that the remaining metal can't carry the load, the part fails suddenly, often under a perfectly ordinary load.

A pressurized fuselage is a fatigue machine. Every flight inflates it like a balloon and every landing deflates it. The skin carries the pressure as tension around the circumference, called hoop stress, which is the pressure times the radius divided by the skin thickness. For a sense of scale, using round numbers for illustration only: with a radius of about 1.5 meters, a 57-kilopascal pressure difference, and a hypothetical skin one millimeter thick, the hoop stress would be about 85 megapascals, a modest fraction of what good aluminum can take once.

But a fuselage isn't a smooth tube. It has windows, doors, hatches, and thousands of fastener holes. Any opening in a stressed plate forces the stress to flow around it, and the stress piles up at the edges. Engineers call this a stress concentration. For a small round hole in a wide plate under tension, the peak stress at the hole's edge is exactly three times the stress far away; it's one of the classic results of elasticity theory, worked out in 1898. Corners with small radii are worse, and a fastener hole sitting right next to the corner of a window is a concentration inside a concentration. The RAE put strain gauges on the window corners and, according to accounts of its work, measured local stresses around 45,700 pounds per square inch, about 315 megapascals, far higher than de Havilland's calculations had assumed, and high enough that fatigue at those spots was a matter of a few thousand cycles, not tens of thousands."""),
    ("VII. The twist: the test that said it was safe", """Here is the part that turns a tragedy into a lesson. De Havilland had not ignored fatigue. In 1953, the company had tested a section of Comet fuselage by pressurizing it again and again, the same idea as Farnborough's tank. That test section survived many thousands of cycles, several times what G-ALYU would later manage. On paper, the Comet had a fatigue life far beyond anything airlines would reach for years.

Why did the company's test and Farnborough's give such different answers? The Cohen Inquiry, which sat from October 19 to November 24, 1954, found the reason. Before its fatigue test, de Havilland's test section had been used for static strength tests: it had been pressurized to about twice the normal working pressure, the standard proof load, to show it wouldn't burst. That overload did something nobody had appreciated. At the most highly stressed spots, the window corners and the fastener holes, the metal yielded slightly, stretching permanently a tiny amount. When the load came off, the surrounding elastic metal squeezed those yielded spots back, leaving them in compression.

Compression is the enemy of fatigue cracks. A crack can only grow when it's pulled open. If the metal at a hole's edge starts each flight already squeezed, the pressure cycle has to overcome that squeeze before it even begins to pull, and the crack grows far more slowly, or not at all. The proof test had, by accident, cold-worked the test section's weakest spots and made them much tougher.

The airplanes in service had never been taken to twice working pressure. They didn't get that accidental benefit. So de Havilland's test had been an honest measurement of a different airplane. The engineers tested the right thing in the wrong order, and the order mattered more than anyone knew.

Engineers today call a test like this unrepresentative, and the principle it taught is now written into certification rules: the article you fatigue-test must be built and loaded like the ones that will fly, and if you've proof-loaded it first, you have to account for what that did. It's also why, today, some fastener holes in aircraft are deliberately cold-expanded, by pulling an oversized mandrel through them, to create exactly the compressive stress that saved de Havilland's test article. What was an accident in 1953 is a manufacturing step now.

Later research has added a further wrinkle. Paul Withey, a materials engineer who studied the Comet's history decades afterward, has argued that the rivets around the critical windows were installed by a punching process rather than in drilled holes, which can leave tiny cracks at the edge of each hole before the airplane ever flies. That claim comes from his own work rather than the inquiry, and it doesn't change the core finding; it adds one more reason the real airplanes started life with less margin than the tests suggested."""),
    ("VIII. The square-window myth", """You may have heard that the Comet crashed because its windows were square. It's the version in most textbooks and documentaries. It's not quite right. The Comet's passenger windows were roughly rectangular with rounded corners, not far in shape from many later airliners. And the cracks that brought down G-ALYP and appeared in G-ALYU began not at the passenger windows but at smaller cutouts in the roof and hatch, at fastener holes next to their corners.

What is true is that every opening concentrates stress, the tighter the corner the worse, and that the Comet's designers underestimated how high those concentrations really were. The fix wasn't really about shape as such; it was about margin. The rebuilt Comet 4 had a thicker skin and rounded window openings, reinforced around their edges, and every later airliner has followed suit. The myth survives because it's easy to picture. The real lesson is harder: it wasn't the shape you can see, it was the stress you couldn't."""),
    ("IX. What came after", """The Cohen Inquiry did not blame de Havilland for negligence. It found that the company had applied the knowledge of the time, and that the knowledge of the time was not enough. That finding was generous, and in an important sense correct: nobody else knew either. Every pressurized airliner then flying was at some risk from the same mechanism; the Comet simply flew higher, with a bigger pressure difference, and got there first.

Britain shared what it learned with the world. The tank test, the wreckage reconstruction and the fatigue data were published, and manufacturers everywhere, including Boeing, studied them. American and British designers adopted what's called a fail-safe philosophy: assume a crack will form, and design the structure so that a crack can't run far before it hits a crack stopper, a reinforcing strap that halts it. Later still came damage tolerance: assume cracks exist from day one at the size your inspections can't find, calculate how fast they'll grow, and set inspection intervals so you find them long before they're dangerous. Full-scale fatigue testing of real airframes in water tanks, and later in air rigs with careful energy limits, became standard.

The Comet came back. The redesigned Comet 4 entered BOAC service on October 4, 1958, flying the first transatlantic jet passenger service, London to New York. Pan Am's Boeing 707 started its own transatlantic service three weeks later, and within a few years it had won the market. The 707 was larger and more economical, but the two-year grounding had cost Britain its head start, and the airlines remembered. A maritime patrol derivative of the Comet, the Nimrod, served the Royal Air Force into the 2010s.

The Comet's real legacy isn't the airplane. It's the habit of mind. Every time you fly, the aluminum or composite tube around you has been tested to many times its expected life, its every window corner analyzed, its cracks hunted on a schedule. Most of that discipline was paid for by the 56 people who died off Elba and Naples, and by the engineers who refused to stop until they knew why."""),
    ("X. Gus's notes for engineers", """Three lessons I'd put on a shop wall.

**One: test the thing that flies, in the order it flies.** De Havilland's mistake wasn't skipping a test. It was running a good test on an article whose history made it different. Any time a test article has been overloaded, reworked, or built by a more careful hand than production, ask what that did.

**Two: residual stress is a hidden variable.** It's invisible, it doesn't show on a drawing, and it can make the same part last ten times longer or shorter. Welding, machining, cold forming and heat treatment all leave it behind. If your fatigue numbers look too good, look for it.

**Three: when every failure has a local explanation, look for the common one.** Rome, Karachi, Calcutta: each had a sensible cause. It took two identical breakups in clear air to force the question of what all the airplanes shared. A good investigator keeps a list of the unexplained, and reads it often."""),
   ],
   "sources": ["Ministry of Transport and Civil Aviation, Report of the Court of Inquiry into the Accidents to Comet G-ALYP and G-ALYY (Cohen Inquiry), 1955", "FAA Lessons Learned library, de Havilland DH-106 Comet 1 entries", "P. Withey, 'The Real Story of the Comet,' Royal Aeronautical Society Loughborough branch lecture, Jan 2018; and 'Fatigue failure of the de Havilland Comet I,' Engineering Failure Analysis (1997)", "Aerossurance, 'Common Comet Misconceptions,' via search summary", "Kirsch (1898) for the factor of three at a circular hole", "Stored-energy and hoop-stress figures are the staff's own arithmetic from textbook properties, with assumptions stated in the text"]},
 ]}
