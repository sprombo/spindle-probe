# The Deep Dive, Tue Dec 22, 2026: Hubble's mirror, 1981-1993.
# Written from the published record: the Allen board report (NASA, Nov 1990)
# and later histories. What was confirmed by search today vs. given from the
# standard accounts is separated in the sources.

def aberration(w=820, h=360):
    """Good focus vs spherical aberration, schematic and exaggerated."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    def mirror(y0, foci, title):
        out.append('<text x="410" y="%d" font-size="18" font-weight="bold" text-anchor="middle">%s</text>' % (y0 - 64, title))
        out.append('<path d="M690 %d Q 740 %d 690 %d" fill="none" stroke="#000" stroke-width="7"/>' % (y0 - 55, y0, y0 + 55))
        for dy, f in zip((50, 25), foci):
            for s in (-1, 1):
                xm = 715 - dy * 0.42
                y = y0 + s * dy
                out.append('<line x1="60" y1="%d" x2="%.1f" y2="%d" stroke="#999" stroke-width="1.5"/>' % (y, xm, y))
                # reflected ray through focus f, extended a little beyond
                xe = f - 90
                ye = y0 - s * dy * (90.0 / (xm - f))
                out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="2"/>' % (xm, y, xe, ye))
        for f in sorted(set(foci)):
            out.append('<circle cx="%d" cy="%d" r="6" fill="#000"/>' % (f, y0))
    mirror(95, (330, 330), "The mirror as designed: every ray meets at one point")
    mirror(275, (270, 390), "The mirror as made: rays from the edge focus farther away")
    out.append('<text x="270" y="350" font-size="16" text-anchor="middle">edge rays</text>')
    out.append('<text x="390" y="350" font-size="16" text-anchor="middle">inner rays</text>')
    out.append('</svg>')
    return "".join(out)

def rod(w=820, h=340):
    """The metering rod and its cap: where the laser should and did reflect."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for x0, title, good in ((190, "What was meant to happen", True), (600, "What happened", False)):
        out.append('<text x="%d" y="26" font-size="19" font-weight="bold" text-anchor="middle">%s</text>' % (x0, title))
        # rod
        out.append('<rect x="%d" y="150" width="50" height="150" fill="#bbb" stroke="#000" stroke-width="2"/>' % (x0 - 25))
        # cap with hole
        out.append('<rect x="%d" y="112" width="42" height="16" fill="#333"/>' % (x0 - 55))
        out.append('<rect x="%d" y="112" width="42" height="16" fill="#333"/>' % (x0 + 13))
        out.append('<rect x="%d" y="112" width="12" height="120" fill="#333"/>' % (x0 - 55))
        out.append('<rect x="%d" y="112" width="12" height="120" fill="#333"/>' % (x0 + 43))
        bx = x0 if good else x0 + 28
        by = 150 if good else 112
        out.append('<line x1="%d" y1="44" x2="%d" y2="%d" stroke="#000" stroke-width="4" stroke-dasharray="9,5"/>' % (bx, bx, by))
        out.append('<polygon points="%d,%d %d,%d %d,%d" fill="#000"/>' % (bx - 8, by - 14, bx + 8, by - 14, bx, by))
        if not good:
            out.append('<rect x="%d" y="111" width="14" height="7" fill="#fff" stroke="#000"/>' % (bx - 7))
            out.append('<text x="%d" y="94" font-size="16">bare spot on the cap</text>' % (bx + 16))
            out.append('<line x1="505" y1="112" x2="540" y2="112" stroke="#000"/><line x1="505" y1="150" x2="572" y2="150" stroke="#000"/>')
            out.append('<line x1="515" y1="112" x2="515" y2="150" stroke="#000" stroke-width="3"/>')
            out.append('<text x="500" y="137" font-size="18" font-weight="bold" text-anchor="end">1.3 mm</text>')
        else:
            out.append('<text x="%d" y="94" font-size="16">laser</text>' % (bx + 12))
        out.append('<text x="%d" y="250" font-size="16" text-anchor="middle">rod</text>' % x0)
        out.append('<text x="%d" y="205" font-size="16">cap</text>' % (x0 + 62))
    out.append('</svg>')
    return "".join(out)

STORY = {
 "id": "hubble", "label": "Deep Dive · History, from NASA's 1990 failure report and published accounts",
 "headline": "Perfectly wrong: Hubble's mirror, three small washers, and the two instruments nobody believed",
 "condensed": """**The short version:** in 1990, NASA launched the most expensive telescope ever built and found that it couldn't focus. The main mirror had been polished more smoothly than any large mirror before it, to **the wrong shape.** The device used to measure it had been assembled with one lens **1.3 millimeters** out of place. Two other instruments had shown the error years earlier. Both were ruled less trustworthy than the one that was broken.

**The twist:** what made the mistake so terrible also made it fixable. Because the mirror was wrong in such a smooth, exact, well-measured way, engineers could write it a **prescription.** In December 1993, astronauts installed what amounted to eyeglasses, and the pictures you know followed.

**Why read the long version:** it's the clearest case there is of a trap every engineer meets. When two measurements disagree, someone has to decide which instrument is lying. The natural choice is to trust the best one.""",
 "art": [(aberration(), "Spherical aberration, greatly exaggerated. In a good mirror, all the light from a star meets at one point. Hubble's mirror was slightly too flat toward its edge, so light from the rim came to a focus behind light from the middle, and no setting of the focus could satisfy both. Staff drawing."),
         (rod(), "The likeliest story of the error. A laser was supposed to bounce off the end of a measuring rod, through a hole in its cap. A worn spot on the cap bounced it back instead, and the distance came out wrong by the height of the cap. Not to scale. Staff drawing.", 2)],
 "full": [
  ("June 1990", """The **Hubble Space Telescope** reached orbit aboard the shuttle *Discovery* in **April 1990**, years late and at a cost of around **$1.5 billion.** It had been promised as the greatest advance in astronomy since Galileo. Above the air, with no atmosphere to smear the light, it would see about ten times more sharply than telescopes on the ground.

The first image came down on **May 20.** The stars looked good compared with a ground telescope's, and people cheered. A few looked closer and didn't. Each star had a bright point in the middle, as it should. Around it lay a wide, spidery haze.

At first everyone assumed it was focus. A telescope that's just been shaken by a rocket needs adjusting. So controllers moved the secondary mirror in, and then out, a few thousandths of a millimeter at a time. The haze changed shape. It never went away. Whatever setting they tried, some of the light was in focus and the rest wasn't.

There's a name for that, and it's in every optics textbook. **Chris Burrows**, an astronomer working at the telescope's science institute in Baltimore, was among the first to say it out loud: **spherical aberration.** It meant the trouble wasn't an adjustment. It was the shape of a mirror. And the mirror was in orbit, 380 miles up.

The design called for about **70 percent** of a star's light to fall within a tenth of an arcsecond, a very small dot. Hubble was putting roughly **15 percent** there. The rest was fog.

NASA told the public on **June 27.** Within days it was a national joke. Senator **Barbara Mikulski**, whose state was home to the institute, and who had fought for the money, called it a **"techno-turkey."** Comedians put it next to the *Titanic*."""),
  ("The smoothest thing ever made", """To see how it happened, go back to **Danbury, Connecticut**, around 1980, and a company called **Perkin-Elmer.** It had won the contract for the optics, and its reputation was superb. Much of its best work was for spy satellites, and nobody could talk about it.

The mirror was **2.4 meters** across, nearly eight feet, made of a special glass from Corning that hardly expands or shrinks with temperature. The task was to polish it into a **hyperboloid**, a very slightly deeper curve than the parabola in an ordinary reflecting telescope.

Polishing at this level isn't grinding. A computer-controlled pad wandered over the glass, rubbing off a few millionths of a centimeter here and there. Then the mirror was measured, a map of its errors made, and a new path computed. Polish, measure, polish, measure, for months. The measurements were taken in a tall chamber, often at night, when there was less truck traffic to shake the floor.

And it worked. When they finished in **1981**, the surface matched the target to within about **10 nanometers** on average, a few dozen atoms' thickness. It was described, with pride and with reason, as the most precise large mirror ever made.

Some staff arithmetic gives the scale. Enlarge the mirror to the width of the continental United States, about 2,800 miles, and the leftover bumps would be about **three-quarters of an inch** high. The error in its overall shape, the one nobody knew about, would be about **14 feet** at the coasts. In real life it was **2.2 microns** at the edge, about one-fiftieth the width of a human hair.

Fourteen feet against three-quarters of an inch. They had smoothed the lawn beautifully, and it was on the wrong hill."""),
  ("The ruler", """How do you measure a curve to a few nanometers? Not with anything that touches it. You use light.

You shine a laser at the mirror and compare the returning light with a clean reference beam. Where the two are in step you see bright, and where they're out of step, dark. The result is a pattern of stripes called **fringes**, and a trained eye reads them like contour lines.

A curved mirror gives curved, crowded fringes that are hard to read. So opticians put a device in the path that exactly undoes the curve you **want.** It's called a **null corrector.** If the mirror has precisely the right shape, the corrector cancels it and the fringes come out **perfectly straight.** Any wiggle is an error. Your job becomes simple: polish until the lines are straight.

You'll have seen the danger. The null corrector **is** the definition of correct. If it's built wrong, you'll polish the mirror until it exactly matches the mistake, and the lines will be beautifully straight.

Everyone at Perkin-Elmer knew that. So they built an unusually good one: a **reflective null corrector**, using two small mirrors and a lens, in a stiff metal housing about the size of a barrel. It was designed so that it could be certified by measuring the **distances** between its parts rather than by testing it against another optic. Get three spacings right, and the device had to be right.

One of those spacings, between the lens and one of the small mirrors, was set with a **metering rod**: a bar of a metal alloy that barely changes with temperature, cut to a precisely known length. A technician looked down through a microscope with a laser beam and lined it up with the end of the rod.

To keep the beam from bouncing off anything else, the rod's end was covered by a small **cap** with a hole in the middle, coated in dull, non-reflecting black. The laser would pass through the hole and return from the rod.

A bit of that black coating had worn away. The bare metal underneath was shiny."""),
  ("Three washers", """The best reconstruction is this. The beam hit the bare spot on the cap and bounced back clean and bright. It looked like exactly the signal the technician was waiting for. The top of the cap sat **1.3 millimeters** above the end of the rod. So the lens was set 1.3 millimeters off.

(Accounts vary here. A newspaper summary of the investigation describes the rod being put in **upside down.** The version with the worn coating is the one most histories of the report give. All agree on the 1.3 millimeters and on what came next.)

What came next is the detail people remember. With the lens lined up on the false signal, **it wouldn't go where it needed to go.** The adjustment screws ran out of travel. The parts of a precision instrument, designed to fit, didn't fit.

An instrument telling you it can't be assembled as designed is telling you something important. But the schedule was slipping, the project was over budget, and there was a quick way. Somebody put in **three small washers**, ordinary flat ones, to shift the lens mount by the missing amount.

The washers were never reported to a design engineer in a way that made anyone ask why. The procedure for certifying the corrector was to measure its spacings and then **not touch it again.** It was never remeasured after assembly.

If you've ever shimmed something that shouldn't have needed a shim, you know the feeling they must have had. It's a small itch. It means either the part is wrong or your idea of the part is wrong. Three washers are a cheap way to stop the itch."""),
  ("The two that told the truth", """Here's what moves this from bad luck to tragedy. They had other instruments, and the instruments **spoke up.**

**The first** was called the **inverse null corrector.** Its purpose was to check the main one, by imitating the light a perfect mirror would send back. When they looked at it through the main corrector, the fringes should have been straight. **They were curved.** The curve was just what spherical aberration would produce. The explanation adopted at the time was that the small checking device wasn't as accurate as the thing it was checking.

**The second** was an older, simpler device made with ordinary lenses, a **refractive null corrector.** It had been used for the mirror's early, rough shaping, and was brought out at the end to measure one particular dimension of the finished mirror. It also showed a clear error in shape. It was also judged less accurate than the reflective one. Which was true! Its accuracy was lower. But the error it showed was **much larger than its own uncertainty.**

Slow down on that point, because this is where the failure lives. A kitchen scale is less accurate than a laboratory balance. If the lab balance says your bag of flour weighs five pounds and the kitchen scale says nine, you don't say "well, the lab balance is better." The kitchen scale isn't good enough to tell five pounds from five pounds and one ounce. It's plenty good enough to tell five from **nine.** One of them is **broken**, and the quality of the better one doesn't tell you which.

Perkin-Elmer's team had two crude scales saying nine. They went with the balance.

The investigators later found that these results weren't properly passed up to the company's own best optical experts or to NASA, and that NASA didn't have enough people on site who could have caught it. The project was treating cost and schedule as the emergency. The optics were going so well."""),
  ("The mirror in the crate", """There's an extra turn of the knife.

NASA had worried about this mirror. It had paid for a **second one**, a backup, from **Eastman Kodak**, which had bid on the main contract and lost. Kodak polished its mirror with its own equipment and its own tests, as an insurance policy. It was finished, crated and never used.

The Kodak mirror was, as far as anyone has been able to tell, **right.** It's now on display at the Smithsonian's National Air and Space Museum in Washington. You can stand in front of it.

Kodak's losing bid had also proposed that two companies test each other's mirrors. An independent check with separate equipment would probably have caught the error in an afternoon. Nor did anyone run a full test of the finished telescope, end to end, on the ground before launch. That had been considered and dropped as too costly. An exact test would have been expensive. A **crude** one, good enough to catch an error this big, wouldn't have been. Nobody asked for the crude one, because nobody thought there could be a crude mistake."""),
  ("The board", """NASA appointed a board of investigation under **Lew Allen**, a retired Air Force general who ran the Jet Propulsion Laboratory. It had one great piece of luck. The reflective null corrector was **still in Danbury**, sitting where it had been left almost a decade before, untouched.

They measured it. The lens was off by **1.3 millimeters.** They worked out what a mirror polished to match that error would look like, and compared it with the light coming down from orbit. In the words of NASA's report, the displacement accounted "in detail" for the blurring. Case closed, in one summer.

The report came out in **November 1990.** The technical cause takes up few pages. The rest is about people: a company that worked behind a wall of its own confidence, test results that conflicted and were explained away, a culture that treated a discrepancy as a nuisance, and a customer that didn't look over the contractor's shoulder. In **1993**, Perkin-Elmer and the firm that had bought its optics division, **Hughes Danbury**, agreed to a **$25 million** settlement with the government, without admitting liability."""),
  ("The prescription", """Now the good part.

Suppose the mirror had been badly made in an ordinary way, with lumps and ripples scattered at random. Nothing could have saved it. You can't make glasses for a lumpy eye.

But Hubble's mirror was **exquisitely** made. Its error was one smooth, simple, symmetrical curve, known from the null corrector to great precision and confirmed by the star images. In the language of the trade, the mirror's shape is described by one number, the **conic constant.** It should have been about **-1.0023.** It was about **-1.0139.** That's the whole disaster, in the second decimal place.

If you know the error exactly, you can build something with exactly the **opposite** error and put it in the light's path. The telescope had been designed to be serviced by astronauts, with instruments that slid in and out like drawers. A new main camera, **WFPC2**, was already being built at JPL. Its small internal mirrors could simply be reshaped to cancel the flaw.

The other instruments were harder. Each would need its own tiny corrective mirrors, placed precisely in front of it, inside a sealed telescope with no room. The story goes that an engineer named **Jim Crocker** was in Germany for a meeting on the problem, taking a shower in his hotel. The shower head was on a rod, on an arm that slid and folded. He looked at it for a while.

The result was **COSTAR**: a box the size of a phone booth, from Ball Aerospace, that would slide into one instrument's slot and then unfold little arms holding mirrors the size of coins, each into its place in front of its neighbor. It cost the telescope one instrument, a photometer, which was removed to make room."""),
  ("Five nights in December", """On **December 2, 1993**, *Endeavour* launched with seven people and the hardest repair job ever attempted in space. NASA badly needed it. The space station was in political trouble, and the agency had staked its name on this mission.

They did **five spacewalks**, on five consecutive nights, for a total of **35 hours and 28 minutes.** **Story Musgrave** and **Jeffrey Hoffman** alternated with **Kathryn Thornton** and **Tom Akers.** Early on, the doors to one compartment wouldn't close, and Musgrave wrestled them shut with a strap. One of the old solar panels was bent and wouldn't roll up, so Thornton, standing on the end of the robot arm, held it over her head and **let it go.** It drifted off into the dark, flapping like some enormous bird when the shuttle's thrusters caught it.

They slid in the new camera. They slid in COSTAR. Then they let the telescope go and went home, and for a few days nobody knew.

Late on **December 18**, a small group gathered around a screen in Baltimore. A star came up. It was a **point.**

In January, Mikulski held up two pictures for the cameras, before and after, and announced: **"The trouble with Hubble is over."**

It has worked for more than three decades since. In a later servicing mission, COSTAR itself was removed, because by then every instrument on board had been built with the correction inside. The mirror is still wrong. Everything around it has learned to agree."""),
  ("What it teaches, plainly", """**1. Precision isn't accuracy.** The mirror was precise to 10 nanometers and wrong by 2,200. Repeating a measurement with the same instrument, however fine, only tells you that the instrument agrees with itself.

**2. A crude independent check beats a second refined one.** The two tests that caught the error were the worse ones. For anything that matters, budget for one check that's **cheap, rough and shares nothing** with your main method. It isn't there to improve the last digit. It's there to catch the first one.

**3. Compare the disagreement with the uncertainty, not with your opinion of the instrument.** "That gauge is less accurate" is only an answer if the gap is small enough for its inaccuracy to explain.

**4. The shim is a message.** When a part that should fit doesn't, something you believe is false. Before you add the washer, write down what you believed and find out which part of it was wrong.

**5. Make it so it can be repaired.** Hubble was saved by a decision from the 1970s to give it handrails, drawers and bolts that a person in a pressurized glove could turn. Nobody then knew what would go wrong. They only knew something would.

There's a reason this story is in today's paper. An AI that's asked to grade its own work, or a company that grades its own model, is a null corrector checking itself. The lines will come out very straight."""),
 ],
 "watch": "The backup mirror, at the National Air and Space Museum in Washington. Check that its gallery is open before you go.",
 "sources": ["NASA, The Hubble Space Telescope Optical Systems Failure Report (Allen board), Nov 1990, NASA TM-103443; findings on the 1.3 mm displacement and lack of post-assembly checks confirmed via search summaries of NTRS and ADS today", "Baltimore Sun, Nov 28, 1990, for the account of an inverted rod and the washers, via search summary", "UPI, Oct 4, 1993, on the $25 million settlement, via search summary", "Sky at Night and Astronomy magazines on the overruled test and 'techno-turkey,' via search summaries", "STS-61 spacewalk total: via search summary", "From the standard histories, not re-checked this morning: the worn cap coating, the conic constants, the 70 and 15 percent figures, the Crocker shower story, the December 18 first image and the Mikulski quotation. See Robert Zimmerman, The Universe in a Mirror (2008), and Eric Chaisson, The Hubble Wars (1994)", "Continental-scale comparison: staff arithmetic (2.2 microns and 10 nanometers over 2.4 meters, scaled to 4,500 km)"],
}

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "One long story, about the best mirror in the world, the ruler that measured it, and two cheaper rulers that knew better.",
 "stories": [STORY],
}
