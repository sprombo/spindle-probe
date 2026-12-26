# Shop Talk, Sat Dec 26, 2026: Kyiv's water, the ISS pump, NbP wires.

def head(w=820, h=350):
    """Water plant, pump, tower block: pressure falls with height."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="20" y1="300" x2="800" y2="300" stroke="#000" stroke-width="3"/>')
    out.append('<rect x="40" y="240" width="120" height="60" fill="#eee" stroke="#000" stroke-width="3"/><text x="100" y="277" font-size="18" text-anchor="middle">pumps</text>')
    out.append('<path d="M160 314 H470" fill="none" stroke="#000" stroke-width="10"/><text x="310" y="342" font-size="17" text-anchor="middle">water main</text>')
    out.append('<rect x="440" y="40" width="130" height="260" fill="#fff" stroke="#000" stroke-width="3"/>')
    for i in range(1, 8):
        out.append('<line x1="440" y1="%.1f" x2="570" y2="%.1f" stroke="#777" stroke-width="1.5"/>' % (40 + i * 32.5, 40 + i * 32.5))
    out.append('<line x1="470" y1="314" x2="470" y2="50" stroke="#000" stroke-width="6"/>')
    for y, a, b in ((66, "16th floor:", "about 70 psi just to arrive"), (180, "8th floor:", "about 35"), (268, "ground floor:", "any trickle will do")):
        out.append('<text x="582" y="%d" font-size="17" font-weight="bold">%s</text><text x="582" y="%d" font-size="17">%s</text>' % (y, a, y + 21, b))
    out.append('</svg>')
    return "".join(out)

def loops(w=820, h=300):
    """ISS: water loop inside, ammonia loop outside, radiator."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="20" y="50" width="290" height="190" rx="40" fill="#eee" stroke="#000" stroke-width="4"/><text x="165" y="38" font-size="18" text-anchor="middle">inside: people</text>')
    out.append('<rect x="70" y="95" width="200" height="100" rx="20" fill="none" stroke="#000" stroke-width="4"/><text x="165" y="150" font-size="18" text-anchor="middle">water</text>')
    out.append('<rect x="262" y="105" width="100" height="80" fill="#fff" stroke="#000" stroke-width="4"/><text x="312" y="140" font-size="16" text-anchor="middle">heat</text><text x="312" y="160" font-size="16" text-anchor="middle">exchanger</text>')
    out.append('<path d="M362 120 H470 M530 120 H640 M640 170 H362" fill="none" stroke="#000" stroke-width="4"/>')
    out.append('<circle cx="500" cy="120" r="30" fill="#fff" stroke="#000" stroke-width="4"/><text x="500" y="126" font-size="16" text-anchor="middle">pump</text>')
    out.append('<text x="500" y="200" font-size="18" text-anchor="middle">ammonia</text><text x="500" y="72" font-size="18" text-anchor="middle">outside: nobody</text>')
    out.append('<rect x="640" y="60" width="60" height="170" fill="#bbb" stroke="#000" stroke-width="4"/><text x="670" y="256" font-size="17" text-anchor="middle">radiator</text>')
    for y in (80, 115, 150, 185, 215):
        out.append('<path d="M706 %d q10 -10 20 0 t20 0 t20 0" fill="none" stroke="#000" stroke-width="2.5"/>' % y)
    out.append('<text x="410" y="288" font-size="17" font-style="italic" text-anchor="middle">Two loops that trade heat and never touch. The pump on the outside one is what failed.</text></svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Three jobs on the bench: a city's water, a space station's plumbing, and a wire that gets better as it gets thinner, which wires aren't supposed to do.",
 "stories": [
  {"id": "taps", "label": "Explainer · Tied to Kyiv in Nation and World; engineering and arithmetic by staff",
   "headline": "Why a missile on a power plant empties the taps, and why turning them back on is the hard part",
   "condensed": """**The short version:** city water is held up by **pressure**, and pressure is held up by pumps. Every floor of a building costs you a bit more than **four pounds per square inch**. A sixteen-story block needs about **70 psi** at the sidewalk just for a drop to reach the top.

**So it fails from the top down.** Lose half the pressure, and the eighth floor's fine while the sixteenth is dry.

**Here's what surprised me when I did the sum.** Lifting the water doesn't take much power. Suppose a million people each use **200 liters** a day and all of it has to go up **60 meters**. That works out to around **two megawatts**, allowing for pump losses. It's a couple of large diesel generators. A big city could keep its water moving on a sliver of its electricity.

**So why does it stop?** Because the two megawatts have to be **right there**, at the right voltage, at pump houses all over town, through switchgear that may have just been blown up. It isn't an energy problem. It's a **wiring** problem.

**The hard part is the restart.** Fill an empty main too fast and the water arrives like a truck.""",
   "art": [(head(), "Pressure is just height, waiting. Staff drawing with an ordinary story height of three meters.")],
   "full": [
    ("The sum, for anyone who'd like to check it", """A million people at 200 liters is 200,000 tonnes of water a day. Raising it 60 meters takes mass times gravity times height: 200 million kilograms, times 9.8, times 60. That's about 118 billion joules, or **33,000 kilowatt-hours**.

Spread over 24 hours it's 1.4 megawatts. Real pumps and motors waste perhaps a third, so call it two. And 33,000 kilowatt-hours is what it takes to charge several hundred electric cars.

These are **my** numbers, chosen to be round. I don't know what Kyiv uses or how its hills lie. Friction in old pipes adds to it, treating the water adds more, and so does pushing the sewage back. But even five times as much would be a small fraction of a big city's load. If you're defending a city, that's worth knowing. A pump house with its own engine, some fuel and a way to unplug from the grid is one of the cheapest pieces of resilience there is."""),
    ("Why you can't just open the valve", """When the pressure goes, the pipes don't stay full. The high spots drain down and air comes in behind.

Now somebody restores the power and opens a valve. Water rushes along the empty pipe with nothing in front of it but air. It reaches the end, or a bend, or a closed valve, and **stops dead**. A mile of water has a good deal of momentum. It turns into a spike of pressure that goes banging back up the pipe at about the speed of sound.

The size of the spike is easy: density, times that speed, times how fast the water was going. If it stops from just **one meter a second**, a walking pace, the jump is about 12 atmospheres, roughly **170 psi**, on top of whatever was there. Old iron pipe doesn't care for that. This is **water hammer**, the same knock you hear in the wall when the washing machine snaps its valve shut.

So crews fill the system **slowly**, from the low end, with the hydrants cracked open at the top to let the air out, one district after another. It's dull, careful work, and it can't be hurried by anybody shouting."""),
    ("And why the water isn't safe the moment it's back", """A pipe under pressure **leaks out**. Every city's mains do, all the time. It's wasteful, and it's also what keeps them clean. Nothing can get in against the flow.

Take away the pressure and each of those leaks turns into a **way in**. Whatever is in the wet soil around the pipe can be drawn through the cracks. Quite often that includes the neighboring sewer.

That's why a pressure loss brings a **boil notice**, here as well as there, even when the plant is turning out perfect water. If your own taps ever go dry and come back, run the cold until it's clear, and then follow the notice. Bring it to a rolling boil for **one minute**, or **three** if you're above about 6,500 feet. The water's gone through a stretch of unknown pipe."""),
    ("The winter problem on top", """A lot of the apartment blocks in cities like Kyiv have no boiler of their own. A plant miles away makes electricity and sends its **leftover heat** round town as hot water, through pipes under the streets and up through every radiator.

It's a very efficient system and I admire it. It has a cruel weak point. If the water stops moving in hard cold, it starts to freeze, and ice takes up about **nine percent** more room than the water did. That bursts radiators from the inside, in a thousand flats at once, and then the building can't be heated even when the plant's mended.

So the engineers have an ugly choice and a few hours to make it. They can wait, and hope the power returns. Or they can **drain** the whole building on purpose, and save the pipes by giving up the heat. I hope nobody in Kyiv had to choose this morning."""),
   ],
   "sources": ["The attack and outages: NPR, UNN, Interfax-Ukraine, Dec 26, 2026, via search summaries, as in Nation and World", "Pressure: 3 m per story is 0.29 bar, or 4.3 psi. Pumping energy, water hammer (1,000 kg/m3 x 1,200 m/s x 1 m/s) and all example figures: staff arithmetic, not Kyiv's actual data", "Boiling times: standard CDC and EPA advice"]},

  {"id": "pump", "label": "Reported and explainer · Space.com, Phys.org, NASASpaceNews, via search summaries; engineering by staff",
   "headline": "Christmas Eve on the outside of the space station, with a wrench and a line that wouldn't let go",
   "condensed": """**What broke:** on **December 21** one of the International Space Station's two outdoor cooling loops, **Loop B**, shut down, and its pump wouldn't restart. The crew's safe. The other loop is carrying the load, and ground controllers have switched off equipment that can wait.

**The repair:** on Christmas Eve, NASA's **Anil Menon** and Canada's **Joshua Kutryk** went out for **six hours and twenty minutes** to begin swapping the pump. They freed **two of its four** ammonia lines. A third wouldn't come loose.

**What's next:** a second spacewalk had been planned for **today**. NASA now says the dates are being looked at again.

**Why it matters:** the station isn't in danger of getting cold. It's in danger of getting **hot**. Space is a superb insulator, and everything on board that uses power makes heat that has to be got rid of.

This has been done before, in 2010 and in 2013. In 2010 it took **three** spacewalks, and the trouble then was a stuck line as well.""",
   "art": [(loops(), "The poison stays outdoors. Staff drawing, much simplified.")],
   "full": [
    ("How do you cool something with no air?", """On Earth, heat leaves mostly by touching things. Air drifts past, warms up and carries it off. In orbit nothing's touching you. The only way out is to **glow**.

Every warm object gives off infrared light, and the station's radiators are big white panels that do nothing else. The amount depends on temperature to the **fourth power**. At a couple of degrees above freezing, a good radiator sheds about **290 watts** from every square meter of each face. (Staff arithmetic.) A room heater puts out 1,500. So to lose the 70 kilowatts or so that the outdoor system's designed for, you need something like **120 square meters** of panel, glowing from both sides, and turned edge-on to the Sun so that it isn't soaking up more than it sheds.

That's why the station looks the way it does in pictures. The gold wings gather power. The white ones throw it away."""),
    ("Why ammonia, of all things?", """You need a liquid to carry the heat from the cabins to the panels. Inside, they use **water**, because it's harmless. You can't send water outside. When the panels face deep space they'd freeze it, and it would split the pipes.

Ammonia doesn't freeze until about **108 degrees below zero** Fahrenheit. It carries heat nearly as well as water does and it's thin enough to pump cheaply. It's also **poisonous**. A leak into the cabin is among the few emergencies the crew drills for with masks on.

So there are two circuits, one inside the other. Water does the rounds indoors. It passes its heat to the ammonia through a metal wall, and the two never touch. And after a spacewalk like Thursday's, astronauts may have to wait in the airlock and check their suits for frost, so as not to bring any in."""),
    ("Why the hose sticks", """The lines end in **quick disconnects**, the space version of the fitting on a garden hose, or on an air line in a shop. Pull a collar and two valves snap shut, one on each side, and the line comes off without spilling.

That's the idea. This fitting has been sitting outdoors for years, going from fierce sun to deep shade **sixteen times a day**. The seals take a set. Metals that slide nicely in air can stick in vacuum, as there's no thin film of oxygen and damp to keep them apart. And there's **pressure** behind it, pushing the parts against each other and making them bind.

Then think about the mechanic. His gloves are stiff as a boxing glove. If he leans on the wrench, he's the one who moves. A technician on the ground would fetch a longer bar. One reader on Hacker News put it well: we think of astronauts as superhumans, and in the end one of their most important skills is **knowing how to fix stuff**.

I've had a flare nut beat me on a warm floor with a radio playing. I've nothing but respect."""),
   ],
   "watch": "The new date. With one loop left they'll want this done, but they have room to do it carefully.",
   "sources": ["Space.com, Phys.org, Washington Post, NASASpaceNews and others, Dec 21-26, 2026, via search summaries; whether the snag was the line or its clamp is described differently", "Hacker News item 51052363 comments, read directly", "Radiator estimate: emissivity 0.9, 275 K, 292 W/m2 per face; the 70 kW design figure and earlier repairs are from the public record (staff)"]},

  {"id": "nbp", "label": "Explainer · Khan and others, Science, January 2025, via search summaries; HN read directly",
   "headline": "A wire that conducts better when it's thinner. It's real, and the headline version is wrong",
   "condensed": """**What's going round:** thin wires of **niobium phosphide** beat copper in computer chips. It was on the front page of Hacker News yesterday. The work itself is from **Stanford**, by **Asir Intisar Khan** in Eric Pop's group, and it came out in __Science__ in January 2025.

**The problem it's aimed at:** copper is a wonderful conductor until you make it very thin. Then it gets steadily worse. The finest wires in a chip are now thin enough that this wastes real power and time.

**The finding:** a film of niobium phosphide only **1.5 nanometers** thick, a few atoms, had a resistivity of about **34** (in units of microohm-centimeters). Copper and its cousins at a similar thickness are typically around **100**. So it's roughly **three times** better.

**The wrong version:** you'll read that it has one-sixth the resistance of copper. The factor of six compares the thin film with **thick niobium phosphide**. That's the strange part, though. Its own resistance fell six-fold as it got **thinner**.

**And thick copper is still about 1.7.** Nobody's rewiring your house.""",
   "full": [
    ("Why does copper get worse?", """An electron going along a copper wire at room temperature travels about **40 nanometers**, on average, before it bumps into something and loses its way. In a wire a millimeter thick, that's nothing. The walls are far off and it hardly ever meets one.

Shrink the wire to ten nanometers and the walls are closer than its natural stride. Now it's forever running into the **sides**. Each time it hits a rough patch it's knocked off course. The grain boundaries, where one little crystal meets the next, get closer together too. Picture a long-legged man trying to run in a broom closet.

There's one more insult. Copper atoms wander off into silicon and ruin it, so each wire has to wear a jacket of some other metal. The jacket can't shrink much. In the finest wires it takes up a growing share of the space, and it's a poor conductor."""),
    ("And why does this stuff get better?", """Niobium phosphide belongs to an odd class called **topological semimetals**. In the middle it's only a middling conductor. But the rules that govern its electrons require there to be good paths along its **surface**. They aren't a coating. They come with the material, like the edge of a sheet of paper.

A thick slab is mostly middle, so you measure the middle. Shave it down, and the surface makes up more and more of what's left. At a few atoms there's hardly any middle at all, and you're measuring a wire that's **nearly all surface**. The thing that ruins copper is what this one's good at.

The second piece of luck is a practical one. The films needn't be perfect crystals. They were laid down at about **400 degrees Celsius**, which a half-finished chip can stand. A great many miracle materials are miracles only at 900 degrees on a special crystal, and those stay in the laboratory."""),
    ("What stands between this and a chip", """A **film** isn't a wire. You'd have to cut it into lines narrower than a virus, and then find out whether the cut edges behave as nicely as the top.

A reader asked the right question in five words: what about **electromigration**? At these sizes the current is so dense that the electrons shove the atoms along, like a stream moving gravel, until the wire has a gap in it. Any new material has to survive that for ten years at the temperature of hot coffee. I didn't find an answer in what I read.

So I'd file it under **promising**. It isn't a product. It's a proof that the wall copper's running into is copper's wall, and not nature's."""),
   ],
   "sources": ["Khan and others, 'Surface conduction and reduced electrical resistivity in ultrathin noncrystalline NbP semimetal,' Science, January 2025 (doi 10.1126/science.adq7096); Physics World; Stanford; via search summaries. IEEE Spectrum's and TechRadar's one-sixth-of-copper figure differs from the paper's", "Hacker News item 51055742 and comments, read directly", "Copper's mean free path (about 39 nm) and bulk resistivity: standard values (staff)"]},
 ]}
