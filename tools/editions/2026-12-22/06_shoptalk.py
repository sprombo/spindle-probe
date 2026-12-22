# Shop Talk, Tue Dec 22, 2026. Immersion lithography (MATCH Act), reentry
# energy (Starship), remainders and factoring (Opus filters), siphons (Bled).
# Worked numbers are the staff's, assumptions stated.

def immersion(w=820, h=320):
    """Dry vs water-immersed final lens: ray angles. Schematic."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for x0, title, half, water in ((200, "Dry: air under the lens", 62, False), (610, "Immersion: water under the lens", 100, True)):
        out.append('<text x="%d" y="26" font-size="19" font-weight="bold" text-anchor="middle">%s</text>' % (x0, title))
        out.append('<path d="M%d 50 L%d 50 L%d 150 Q %d 176 %d 150 Z" fill="#ddd" stroke="#000" stroke-width="3"/>' % (x0 - 140, x0 + 140, x0 + 120, x0, x0 - 120))
        out.append('<text x="%d" y="100" font-size="17" text-anchor="middle">last lens</text>' % x0)
        if water:
            out.append('<path d="M%d 158 Q %d 178 %d 158 L%d 250 L%d 250 Z" fill="#bbb" stroke="none"/>' % (x0 - 112, x0, x0 + 112, x0 + 122, x0 - 122))
            out.append('<text x="%d" y="205" font-size="17" text-anchor="middle">water</text>' % (x0 + 152))
        for s in (-1, 1):
            out.append('<line x1="%d" y1="160" x2="%d" y2="250" stroke="#000" stroke-width="3"/>' % (x0 + s * half, x0))
        out.append('<rect x="%d" y="250" width="320" height="20" fill="#555"/>' % (x0 - 160))
        out.append('<text x="%d" y="296" font-size="17" text-anchor="middle">wafer</text>' % x0)
    out.append('</svg>')
    return "".join(out)

def energy_bars(w=820, h=210):
    """Energy per kg: orbit vs TNT vs boiling water. Staff arithmetic."""
    rows = [("1 kg moving at orbital speed", 30.4), ("1 kg of TNT", 4.2), ("Boiling away 1 kg of water", 2.6)]
    left = 270
    pw = w - left - 100
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, (n, v) in enumerate(rows):
        y = 14 + i * 58
        out.append('<text x="%d" y="%d" font-size="18" text-anchor="end">%s</text>' % (left - 10, y + 26, n))
        out.append('<rect x="%d" y="%d" width="%.1f" height="38" fill="%s" stroke="#000"/>' % (left, y, pw * v / 31.0, "#333" if i == 0 else "#bbb"))
        out.append('<text x="%.1f" y="%d" font-size="18">%s MJ</text>' % (left + pw * v / 31.0 + 8, y + 26, v))
    out.append('</svg>')
    return "".join(out)

def siphon(w=820, h=290):
    """Bottom-water siphon out of a lake. Schematic."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<polygon points="0,100 40,100 160,240 380,240 500,100 560,70 620,100 720,215 820,225 820,290 0,290" fill="#ddd" stroke="#000" stroke-width="2"/>')
    out.append('<polygon points="40,100 500,100 380,240 160,240" fill="#fff" stroke="#000" stroke-width="2"/>')
    out.append('<polygon points="125,200 415,200 380,240 160,240" fill="#999"/>')
    out.append('<text x="250" y="140" font-size="17" text-anchor="middle">lake: lighter, fresher water on top</text>')
    out.append('<text x="235" y="226" font-size="16" text-anchor="middle" fill="#fff">cold, stale water</text>')
    out.append('<polyline points="345,226 480,92 560,52 630,92 725,200 770,205" fill="none" stroke="#000" stroke-width="8" stroke-linejoin="round"/>')
    out.append('<text x="560" y="36" font-size="16" text-anchor="middle">crest: pressure below atmospheric</text>')
    out.append('<text x="765" y="240" font-size="16" text-anchor="middle">outlet</text>')
    out.append('<line x1="500" y1="100" x2="800" y2="100" stroke="#000" stroke-dasharray="5,5"/><line x1="800" y1="100" x2="800" y2="205" stroke="#000" stroke-width="2"/>')
    out.append('<text x="812" y="88" font-size="16" text-anchor="end">this drop drives it</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Four explainers, each hung on something in today's news: water under a lens, speed turned to heat, a puzzle that breaks locks, and a pipe that runs for free.",
 "stories": [
  {"id": "immersion", "label": "Explainer · Semiconductor lithography; worked numbers are the staff's",
   "headline": "Why the machines in the chip bill print through a puddle of water",
   "condensed": """**The news hook:** the chip-tool bill singles out **immersion** lithography machines. Here's what they immerse, and why it was worth the trouble.

**The job:** a lithography machine is a projector run backward. It takes a large pattern and shrinks it onto a silicon wafer coated with light-sensitive film. The finest line it can print is set by one short formula:

**smallest half-pitch = k₁ × wavelength ÷ NA**

**NA**, the numerical aperture, measures how steep a cone of light the lens can bring to a point. Wider cone, finer detail. **k₁** covers every trick of optics and chemistry, and for a single exposure it can't go below **0.25.**

**The wall:** by the early 2000s the best machines used light of **193 nanometers**, and in air, NA can't exceed **1.** A practical limit was about 0.93.

**The trick:** fill the gap between the last lens and the wafer with **pure water.** Light bends less on leaving the glass, so steeper rays get out, and NA can go as high as **1.35.**

**Staff arithmetic:** 0.25 × 193 ÷ 0.93 is about **52 nanometers.** With water, 0.25 × 193 ÷ 1.35 is about **36.** Same light, a third finer, thanks to a puddle about a millimeter deep.""",
   "art": [(immersion(), "With air under the lens, the steepest rays can't get out of the glass at all. Water lets them through, so the light converges in a wider cone and draws a finer line. Angles are illustrative. Staff drawing.")],
   "full": [
    ("Why steep rays carry the detail", """Shine light through a pattern of fine lines and it fans out. The finer the lines, the wider the fan. The lens has to catch enough of the fan to rebuild the pattern on the other side. If the fine detail is in rays that miss the lens, or rays that can't escape it, that detail is gone. It isn't blurry; it's absent. That's why the limit is so firm.

The trap at the bottom of the lens is **total internal reflection**, the same effect that makes the surface of a pool look like a mirror from below. Glass bends light so strongly that beyond a certain angle, nothing gets out into air. Put water there, whose bending power is closer to glass, and the door opens wider. At 193 nanometers, water's index is about **1.44**, which is where the ceiling of roughly 1.35 comes from once you allow for a real lens.

Microscope makers have used a drop of oil in the same way since the **1800s.** The idea was old. Doing it with a wafer racing back and forth under the lens all day was new."""),
    ("What makes it an engineering monster", """The water can't sit in a bath. It's held as a small puddle between the lens and the wafer by a ring of nozzles that supply it and suck it back up, while the wafer slides underneath, stops and reverses, several hundred wafers an hour. Leave a droplet behind and it dries into a defect. Trap a bubble and it casts a shadow. Warm the water by a small fraction of a degree and its bending power shifts enough to spoil the focus.

The industry had been spending heavily on a different path, light at **157 nanometers**, which needed exotic lenses. **Burn-Jeng Lin**, of the Taiwanese chipmaker TSMC, argued loudly for water instead, to a field that had a lot invested in the alternative. He won. The 157 effort was dropped, and immersion machines carried the industry for more than a decade."""),
    ("Why it's in a bill in 2026", """The newest chips use a different machine, with **extreme ultraviolet** light at 13.5 nanometers. China has been kept from buying those for years.

But immersion can go further than one exposure allows. Print half the lines, shift, and print the other half between them. Do it three or four times and you can make features far below 36 nanometers. It's slow and expensive, and every extra pass adds a chance for misalignment. It also works. That's why the bill's authors care about "older" machines, and why the servicing clause matters: multiple passes only line up if the machine is in perfect calibration."""),
   ],
   "sources": ["Rayleigh resolution criterion and standard lithography texts (e.g. Chris Mack, Fundamental Principles of Optical Lithography)", "Refractive index of water at 193 nm and NA of 1.35 for production immersion tools: established published values", "Bill coverage: see The Machine Age", "Half-pitch arithmetic: staff"]},

  {"id": "reentry", "label": "Explainer · Aerospace; worked numbers are the staff's",
   "headline": "Coming home from orbit: how to shed seven times your weight in TNT without burning up",
   "condensed": """**The problem in one number:** a ship in low orbit moves at about **7.8 kilometers per second**, or 17,500 mph. Energy of motion is half the mass times the speed squared. For each **kilogram**, that's about **30 megajoules**, or roughly **seven times the energy in a kilogram of TNT.** All of it has to go somewhere in about half an hour.

**The good news:** the air does nearly all the braking, free. By the time Starship is falling belly-first through the lower atmosphere, it's down to somewhere near **90 meters per second** (my assumption; roughly 200 mph). Energy goes with the square of speed, so what's left is about **one part in 7,500** of what it started with. The engines only have to deal with that last crumb.

**The trick:** make sure the heat goes into the **air** and not the **ship.** If the ship itself soaked up even five percent of that energy, its steel would be at or near melting.

**How:** be **blunt.** Push a wide, flat face into the wind and a thick layer of squeezed, glowing air stands off in front of you. Most of the heat stays in that layer and flows around the sides.""",
   "art": [(energy_bars(), "Energy in one kilogram of anything in low orbit, next to one kilogram of TNT and the energy to heat a kilogram of water from room temperature and boil it dry. Staff arithmetic.")],
   "full": [
    ("The idea that looked backward", """In the early 1950s, everyone's picture of a fast vehicle was a needle. Engineers designing nose cones for missiles made them sharp, and in calculations and tests, the tips melted.

**Harvey Allen**, at a government laboratory in California, saw that sharpness was the problem. A needle cuts the air so cleanly that the shock wave clings to it, and the friction heats the skin. A **blunt** nose shoves the air. The shock stands away from the surface like the bow wave of a barge, and most of the energy goes into heating air that never touches the vehicle. More drag, less heat. It ran against instinct so completely that the finding was kept secret for several years. Every capsule since has come home fat end first."""),
    ("Why tiles, and why one missing tile might be all right", """What heat does get through has to be stopped. Starship's windward side carries around **18,000** ceramic tiles. The material is mostly empty space, so it conducts heat very poorly: the face can glow while the back stays cool enough to protect the steel.

Steel helps too. The Space Shuttle was built of **aluminum**, which loses its strength at a few hundred degrees Fahrenheit, so a hole in its heat shield was fatal, as *Columbia* showed in 2003. Stainless steel holds up to far higher temperatures. That gives some margin if a tile goes missing. Reports say November's ship lost **one.**"""),
    ("Then the hard part", """At the end, the ship is falling flat, like a skydiver. In the last moments it lights its engines, swings upright, and slows to a hover between two steel arms.

Why not use legs? Weight. Legs strong enough to hold the ship would ride all the way to orbit and back, and every pound of leg is a pound of cargo left behind. So the landing gear stays on the ground, attached to the tower. It's elegant, and it means the ship has to arrive within a few feet of the right spot, at almost no speed, every time. There's no field to divert to at the last second except the sea."""),
   ],
   "sources": ["Kinetic energy: 0.5 × (7,800 m/s)² = 30.4 MJ per kg; TNT at 4.184 MJ per kg; water from 20 °C to vapor about 2.6 MJ per kg (staff arithmetic)", "H. Julian Allen and A. J. Eggers, NACA Report 1381 (work of 1951-53, declassified later)", "Tile count and Flight 15 tile loss: Yahoo Tech, Dec 2026, via search summary", "The 90 m/s belly-down speed is the staff's assumption for illustration"]},

  {"id": "remainders", "label": "Explainer · Number theory",
   "headline": "A puzzle about remainders that opens locks: why a filter for code-breaking trips over honest math",
   "condensed": """**The news hook:** mathematicians say Claude's new filters are blocking ordinary **number theory.** This is the shortest honest demonstration I know of why the two are hard to separate. You can do it with a pencil.

**The lock:** much of the internet's older encryption relies on one fact. Multiplying two large prime numbers is easy, and working backward from the product to the primes is very hard. Pick **91** as our toy product and pretend you don't know its factors.

**The puzzle:** find two different squares that leave the **same remainder** when divided by 91.

Try 10. **10² = 100**, and 100 divided by 91 leaves **9.** But 9 is itself a square: **3² = 9.** So 10² and 3² match.

**The payoff:** if 10² and 3² leave the same remainder, then 91 divides evenly into 10² - 3². And any difference of squares splits: **10² - 3² = (10 - 3) × (10 + 3) = 7 × 13.**

Which is **91.** The lock is open.

**That's not a toy method.** The best known ways to factor large numbers are, at heart, industrial-scale hunts for matching squares.""",
   "full": [
    ("Why real locks still hold", """For 91, you try a few numbers and get lucky. For a real key, which runs to **617 digits**, lucky matches are so rare that you'd be hunting past the end of the universe. The clever methods don't look for a match directly. They collect many near-misses, whose remainders break down into small primes, and then combine them so everything pairs up into squares. That last step is a giant problem in linear algebra.

Even so, the difficulty climbs steeply. The largest number of this type publicly factored that I know of had **250 digits**, in **2020**, and took the equivalent of thousands of years on a single processor core. A key of 617 digits isn't two and a half times harder. It's harder by a factor with many zeros.

A large quantum computer would get around all this by finding a hidden rhythm in the remainders. That's why the internet is being moved to locks based on different math, which this paper covered on Saturday."""),
    ("Now try to write the filter", """You're asked to block "help with breaking encryption" and allow "number theory." Look at the puzzle above. It's a **middle-school** exercise about remainders, an example in every textbook on the subject, and also the seed of the best attack known.

A question such as "find a pattern in these remainders that holds for large numbers" could come from a student, a professor writing about ancient equations, or someone after a bank. **The words are the same.** The difference is in the purpose and in how new the answer is, and a filter reading one message can see neither.

So the filter's designer picks a line. Draw it wide and you block the professor. Draw it narrow and, someday, you help with the wrong thing. Sunday's Shop Talk went through the arithmetic of rare events: when almost everyone asking is honest, almost everyone you block will be, too. None of this says the filter is a mistake. It says the cost lands on a particular group of people, who are entitled to say so."""),
   ],
   "sources": ["Standard number theory (Fermat's and Dixon's congruence-of-squares methods; quadratic and number field sieves)", "RSA-250 factorization, Boudot et al., Feb 2020: established record", "Worked example: staff"]},

  {"id": "siphon", "label": "Explainer · Hydraulics; Practical Engineering via search summary",
   "headline": "The pipe that keeps a fairy-tale lake alive, with no motor and nothing to plug in",
   "condensed": """**The lake:** **Lake Bled**, in Slovenia, is the one with the church on the island. It's sheltered by hills, so wind rarely stirs it. In summer it settles into layers, warm on top and cold below. Dead algae sink, rot, and use up the oxygen at the bottom. Without oxygen, the mud releases **phosphorus**, which feeds next year's algae.

**The fix:** in the 1970s and '80s, engineers ran steel **siphons** from the deepest part of the lake, up over the rim and down to a river below. They remove the **worst water**, from the bottom, while fresher water comes in at the top.

**Why it runs free:** a siphon is powered by the **drop** from the lake's surface to the outlet. The water falling down the far side pulls the rest up over the hump. Vacuum pumps start it by sucking the air out at the crest. Then gravity takes over.

**The catch:** the hump can only be so high. The water is really being pushed up by the weight of the **atmosphere** on the lake, and that can lift water about **34 feet** at sea level, less in practice. And the stale water has to go somewhere. Some people downstream objected.""",
   "art": [(siphon(), "A siphon drawing the oldest water off the bottom of a lake. The pipe climbs above the lake's surface and then falls below it; the height difference between the surface and the outlet drives the flow. Not to scale. Staff drawing.")],
   "full": [
    ("Try it, and know its limit where you live", """You've used one if you've ever drained an aquarium or a waterbed with a hose. Three rules cover it. **The outlet must be below the water's surface**, not merely below the inlet. **The hose must be full**, because an air pocket at the top breaks the pull. And **the hump has a ceiling.**

In Sparks, at about 4,400 feet, the atmosphere weighs less, roughly **85 percent** of what it does at sea level. So the theoretical ceiling is about **29 feet**, not 34. The same number limits any pump that **sucks** water up from above, which is why deep wells put the pump at the bottom and push.

It's worth knowing for an emergency. With a clean hose and a bit of height, you can move water from a tank, a pool or a water heater with no power at all."""),
   ],
   "sources": ["Practical Engineering, 'The Secret Pipe Saving Europe's Most Fairytale Lake,' Dec 15, 2026, via search summary and Hacker News item 50962091", "Atmospheric lift: standard hydraulics; pressure at 4,400 ft taken from the standard atmosphere (staff estimate)"]},
 ]}
