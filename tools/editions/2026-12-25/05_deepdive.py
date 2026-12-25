# The Deep Dive, Fri Dec 25, 2026: Beagle 2, Christmas Day 2003. What was
# confirmed by search today vs. given from the standard accounts is separated
# in the sources.

def petals(w=820, h=330):
    """Lander folded, partly open (antenna covered), fully open."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    def lander(cx, n, title, note):
        cy = 150
        pos = [(-58, 0), (0, -58), (58, 0), (0, 58)]
        # hinge arm and base
        for i, (dx, dy) in enumerate(pos):
            if i < n:
                out.append('<circle cx="%d" cy="%d" r="30" fill="#777" stroke="#000" stroke-width="2"/>' % (cx + dx, cy + dy))
                out.append('<path d="M%d %d h36 M%d %d v36" stroke="#fff" stroke-width="1.5"/>' % (cx + dx - 18, cy + dy, cx + dx, cy + dy - 18))
        out.append('<circle cx="%d" cy="%d" r="32" fill="%s" stroke="#000" stroke-width="3"/>' % (cx, cy, "#fff" if n == 4 else "#777"))
        if n == 4:
            out.append('<path d="M%d %d l8 -16 l8 16 M%d %d v14" fill="none" stroke="#000" stroke-width="3"/>' % (cx - 8, cy + 2, cx, cy - 4))
        else:
            out.append('<path d="M%d %d h38 M%d %d v38" stroke="#fff" stroke-width="1.5"/>' % (cx - 19, cy, cx, cy - 19))
        out.append('<text x="%d" y="30" font-size="19" font-weight="bold" text-anchor="middle">%s</text>' % (cx, title))
        for k, t in enumerate(note):
            out.append('<text x="%d" y="%d" font-size="16" text-anchor="middle">%s</text>' % (cx, 268 + 22 * k, t))
    lander(140, 0, "Just landed", ["Four panels stacked", "over the antenna"])
    lander(410, 3, "What 2015 suggests", ["Three open, one still on", "top. Nothing gets out"])
    lander(680, 4, "As designed", ["All open. The antenna", "can see the sky"])
    out.append('</svg>')
    return "".join(out)

def descent(w=820, h=350):
    """Sequence of arrival."""
    steps = [("Slam into the air", "over 5 km/s"), ("Heat shield", "does nearly all the braking"), ("Small parachute", "pulls the back cover off"),
             ("Big parachute", "heat shield drops away"), ("Gas bags inflate", "a few hundred meters up"), ("Bounce", "parachute cut loose"), ("Bags let go", "lander falls about a meter"), ("Lid opens", "then four panels")]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<path d="M60 26 C120 120 60 220 110 326" fill="none" stroke="#000" stroke-width="3" stroke-dasharray="9,6"/>')
    for i, (a, b) in enumerate(steps):
        y = 28 + i * 42
        out.append('<circle cx="160" cy="%d" r="15" fill="%s" stroke="#000" stroke-width="2"/>' % (y, "#000" if i == 7 else "#fff"))
        out.append('<text x="160" y="%d" font-size="17" text-anchor="middle" fill="%s">%d</text>' % (y + 6, "#fff" if i == 7 else "#000", i + 1))
        out.append('<text x="190" y="%d" font-size="19"><tspan font-weight="bold">%s:</tspan> %s</text>' % (y + 6, a, b))
    out.append('</svg>')
    return "".join(out)

def pixels(w=820, h=260):
    """How big the lander looks at ~0.3 m per pixel."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    import random
    random.seed(2003)
    g = ["#999", "#a5a5a5", "#8d8d8d", "#b0b0b0"]
    bright = {(9, 3): "#eee", (10, 3): "#fff", (9, 4): "#fff", (10, 4): "#fff", (11, 4): "#eee", (10, 5): "#eee", (8, 4): "#ddd", (9, 5): "#ddd", (12, 5): "#555", (11, 6): "#555", (12, 6): "#555", (10, 2): "#ddd"}
    for r in range(8):
        for c in range(20):
            out.append('<rect x="%d" y="%d" width="25" height="25" fill="%s"/>' % (20 + c * 25, 20 + r * 25, bright.get((c, r), random.choice(g))))
    out.append('<rect x="20" y="20" width="500" height="200" fill="none" stroke="#000" stroke-width="2"/>')
    out.append('<line x1="550" y1="60" x2="575" y2="60" stroke="#000" stroke-width="5"/><text x="590" y="66" font-size="18">one pixel, about 30 cm</text>')
    out.append('<text x="550" y="110" font-size="18">The whole spacecraft:</text><text x="550" y="134" font-size="18">six or seven pixels wide</text>')
    out.append('<text x="20" y="246" font-size="16" font-style="italic">An illustration of scale by the staff. This is not the real picture.</text></svg>')
    return "".join(out)

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "Twenty-three years ago this morning a small, underfunded, much-loved machine arrived at Mars and said nothing. Everybody drew the obvious conclusion. The obvious conclusion was wrong.",
 "stories": [
  {"id": "beagle", "label": "Deep Dive · History and engineering",
   "headline": "The dog that didn't bark: Beagle 2, Christmas Day, 2003",
   "condensed": """On Christmas morning 2003 a British lander the size of a **garden barbecue** was due to touch down on Mars and play a tune by the rock band **Blur**. No tune came. After weeks of listening it was declared lost. An inquiry found so many ways it might have been smashed that people stopped asking which.

Its creator, a dairy-farming professor with enormous sideburns named **Colin Pillinger**, spent the rest of his life as the man who crashed on Mars. He died in **May 2014**.

Eight months later a photograph showed the lander sitting on the surface, in one piece, within **five kilometers** of its target. The heat shield had worked, and the parachute, and the airbags everyone had blamed. It had opened its lid and unfolded most of its panels.

It needed all **four**. The antenna was underneath the last one.""",
   "full": [
    ("1. A professor with a rock", """In 1989 a chemist at Britain's Open University weighed the carbon in a meteorite. It was a lump from Antarctica, and gas trapped inside it matched the air of Mars. Somebody had knocked it off the planet with an asteroid, and it had fallen on us.

**Colin Pillinger** had cut his teeth on Moon dust from the Apollo flights. His specialty was heating tiny samples of rock a step at a time and reading what came off. He thought he saw organic material in the Martian stone. You couldn't tell, though, whether it had come from Mars or had seeped in from the Antarctic ice. There was one way to be certain. **Take the oven to the rock.**

He kept cows. He had a broad West Country accent and side-whiskers that belonged on a sea captain. He'd no experience whatever of building a spacecraft. What he had was the quality you need to get one built, which is a complete inability to hear the word "no."

In 1997 the European Space Agency was putting together an orbiter called **Mars Express**, quickly and on the cheap, partly out of instruments left over from a Russian mission that had fallen into the Pacific the year before. There might be a bit of room on the side. Pillinger went to see them. His wife, **Judith**, had suggested a name: after the ship that carried Darwin. That voyage changed what we knew about life. This one might, too."""),
    ("2. Fitting a laboratory into a pocket watch", """Here's the problem he'd given himself. The spare room on Mars Express was tiny. The lander that would sit on the ground, all of it, came to **33.2 kilograms**, or **73 pounds**. I've had heavier dogs.

Of that, about **nine** kilograms were scientific instruments. That's more than a quarter of the machine. A normal lander gets nothing like it, and there's only one place the extra can come from: **everything else**. The structure, the wiring, the batteries, the margins.

What they came up with was beautiful. It looked like a giant **pocket watch**, a shallow round dish with a lid, less than a meter across. Closed, it could survive tumbling. Open, the lid folded back, and out of it slid **four round solar panels**, one after another, like a man fanning a hand of cards.

An arm carried a cluster of tools they called the **PAW**. It had stereo cameras, a microscope, a grinder, and a self-hammering **mole** on a cable, which could crawl under a boulder and bring back soil that sunlight had never touched. The oven inside would do what Pillinger's laboratory did at home. Properly run, it could have settled the question of the meteorite, and perhaps a larger one.

It was a better chemistry set than anything NASA was sending that year. NASA's two rovers, on their way at the same moment, weighed about five times as much **each**, and had nothing on board that could look for life directly."""),
    ("3. The begging bowl", """It had no money. That isn't a figure of speech. At the start, nobody had actually agreed to pay for it.

So Pillinger went out and sold it. He took a model to the House of Commons. He took it to agricultural shows. He persuaded **Blur** to compose the call sign, nine notes that the lander would transmit when it woke. He persuaded the artist **Damien Hirst** to paint a small plate of colored spots, so that the cameras would have something of known color to look at. It was a piece of art, and it was also a perfectly good calibration target. He was on the radio constantly. British schoolchildren knew the name of his spacecraft.

It worked, in that the money came. It came **late**, and in bits. You can build a cheap spacecraft, and you can build a quick one. What you can't do is stop in the middle to wait for a check, because Mars won't wait with you. The window opens every twenty-six months. The rocket would leave in June 2003, with the dog or without it.

Engineers know what gets cut in a year like that. You don't cut the instrument, which is the reason for going. You cut **testing**. You can't see a test. It doesn't have a coat of paint."""),
    ("4. The bags", """The easiest way to land on Mars, if you've no weight to spare for rockets, is to wrap yourself in balloons and bounce. NASA had done it in 1997. Beagle's bags were built in America, since nobody in Europe made such things, and tested there too, when time and money allowed.

They **burst**.

Bags fail at the seams, when a rock below pushes a fold of cloth harder than the thread can hold. The energy to be absorbed goes up with the **square** of the speed. So the cure is to hit more slowly, and to hit more slowly you want a larger parachute.

A word on that parachute. Mars has air, about a **hundredth** as much as ours. The trouble is that it's enough to burn you up and not enough to hold you. Take a 60-kilogram load under a ten-meter canopy. On Earth it'd drift down at about **4 meters a second**, a brisk stair. In Martian air, even with Mars's weaker gravity, it comes in at about **20**. That's **45 miles an hour.** (Staff arithmetic, with assumed but reasonable figures.)

So, late in the program, with the spacecraft nearly finished, they changed the parachute and the way the bags would work. The builders later said that flying the original design would probably have meant failure. It was the right decision. It also meant that the most dangerous few minutes of the flight now depended on hardware with very little practice behind it."""),
    ("5. Letting go", """Mars Express went up from Baikonur on **June 2, 2003**. Six months later, on **December 19**, it aimed itself straight at the planet. A spring pushed the little lander off, spinning it gently like a rifle bullet so that it'd hold its direction. The orbiter took a picture of it going: a small bright smudge on black. Then it turned aside, to save itself from hitting Mars too.

Beagle was alone. It had no engine and no way to steer. It couldn't **talk**, either, as a radio that worked during the fall would have added weight, and the weight wasn't there. For six days it was a thrown stone with a clock inside.

I want you to notice that decision. It was reasonable. The descent happens too fast to help, and it's a hundred million miles away, so why spend precious grams on a running commentary? The answer is that the commentary isn't for that mission. It's for the **next** one. If it all goes wrong, it's the only witness. NASA had lost a lander in silence at the end of 1999 and had learned just that lesson, bitterly. After it, their landers talked all the way down."""),
    ("6. Christmas morning", """It was due on the ground at a little before **three in the morning**, London time, on **December 25**. The team had gathered in a hall in London with the press, the politicians and a lot of coffee. It'd be some hours before a NASA orbiter, **Mars Odyssey**, passed overhead to listen.

Odyssey passed at about half past five. It heard nothing.

That wasn't a surprise. The aim might be off. The clock might be off. The antenna might be pointing into a hill. That evening the great radio dish at **Jodrell Bank** swung round to Mars, able to pick up something as weak as a mobile phone at that distance. Nothing. The next pass brought nothing, nor the one after.

Pillinger came out each day and spoke to the cameras, cheerful, whiskers and all. There was always one more thing to try. Mars Express itself, which had slipped neatly into orbit that same Christmas morning, was the one ship built to talk to Beagle. It'd be in position in early January.

In the meantime, on the third of January by our clock, a NASA rover called **Spirit** came down on the other side of the planet, bounced twenty-odd times, and phoned home within minutes. The British team sent congratulations. Mars Express listened on the seventh. Silence. In **February** they said it aloud. Beagle 2 was lost."""),
    ("7. The verdict", """There was an inquiry. It was run jointly by the European agency and the British government, and it did something odd. It declined to publish. In May 2004 the public got only the **nineteen recommendations**, with a note that the rest was confidential. The full report was kept back until **February 2005**, after journalists had pressed for it.

It said there was **no single** technical failure anyone could point to. There were several "credible" ones. The air might have been thinner than expected, for there'd been a dust storm that month, and the chute might have opened too low or too late. The bags might have burst. The lander might have bounced up into its own parachute. The electronics might have been shaken loose.

Then it said the hard part. Beagle had been treated as an **instrument**, a box bolted to someone else's ship, when it was in truth a complete **spacecraft**. Nobody with the experience and the money had ever been in charge of the whole of it. There was too little funding, too late, and no margin. One headline summed it up: it should never have got off the ground.

Pillinger was furious. He called it wisdom after the event. And in fairness to him, there's a difference between "this was run in a way that made failure likely" and "this is why it failed." The first was proven. The second they didn't know, and they said so. But the public doesn't keep two ledgers. In the public's mind the thing had been cobbled together, and it had crashed."""),
    ("8. A man looking for his dog", """He didn't give up. In 2005 his team studied the best pictures then to be had and announced that they'd **found** it, in a small crater, with marks where the bags had bounced. It made the news. Better pictures came along the next year from a new NASA orbiter, and there was nothing in the crater but crater.

That year he learned that he had **multiple sclerosis**. He got a mobility scooter. He wrote an autobiography. He proposed another Beagle, and another, and nobody paid. A cousin of his little oven was already on its way to a comet, aboard the lander **Philae**. It would touch down six months too late for him to see.

On **May 7, 2014**, he collapsed in his garden and died in the hospital, at the age of seventy. The obituaries were kind. They all had the word **"failed"** in the first paragraph or the second."""),
    ("9. Seven pixels", """The new orbiter carried a camera called **HiRISE**, the sharpest ever sent to another planet. From nearly two hundred miles up, each dot of its picture covers about **30 centimeters** of ground, one foot. It also had a charming custom. **Anyone** could write in and suggest where to point it.

**Michael Croon** had worked on the operations team of Mars Express. He'd been there when it let Beagle go. In retirement he filled in the form, asking for pictures of the landing zone, and he went through them by eye, on his own time.

Consider what he was looking for. Unfolded, the lander is a couple of meters across. That's **six or seven dots**. The zone where it might be was an oval about **50 kilometers by 8**, roughly 120 square miles. At a foot a dot, that's more than **three billion** dots. (Staff arithmetic.) Mars is also covered in rocks, and rocks are bright on one side.

In a picture taken in **2013** he found a speck that looked wrong. It was too bright and too neat. The contrast was poor, and the head of the camera team said it was hard to be sure there was anything special there. So they took another, in **2014**. The speck was still there, and it had **moved**, by a fraction of a dot.

It hadn't moved, of course. The **sun** had. The bright spot was a glint, and at a different hour the glint came from a different part of the thing. Rocks don't do that. Something with several flat, shiny surfaces, set at slightly different angles, does. Near it lay a second speck and a third, just where a cover and a parachute ought to be.

They checked it for months. On **January 16, 2015**, they told the world."""),
    ("10. What it had done", """Work back through what those few dots mean.

It was within **five kilometers** of the middle of the target, after a trip of about 250 million miles and six days as a thrown stone. So the aim was good. The heat shield had held, or it would've been a smear. The small parachute had opened, and the big one. The bags had inflated, and they'd **held**. They'd bounced and let go. The dish had come to rest, sensed that it was down, unlatched its lid and begun to fan out its cards.

Every single thing that the inquiry had listed as a likely killer had **worked**.

Then it stopped, or nearly. The early analysis could make out two or three panels. A careful study in **2017** argued for **three, and perhaps all four**. Why it halted isn't known. A bag might not have drifted clear and been in the way. A hard bounce might have bent a hinge. It might have been one motor, one wire, one connector.

And this is the cruel bit. The radio antenna lay in the base, **under the stack**. It had to be so, to fit. Until the last panel swung away, the machine couldn't be heard. It may have been alive. Its clock may have been running and its cameras may have taken their first pictures. If three panels were out, it'd have had some power. It may have sat there for days or weeks, listening for a call it couldn't answer, playing nine notes by Blur to the underside of a solar panel.

We don't know that. The people who built it have said that they can't rule it out."""),
    ("11. What I take from it", """The easy moral is that they were right all along and the inquiry was wrong. I don't think so. Look at **where** it failed. It wasn't in the terrifying part, the fire and the bouncing, that everybody was frightened of and that had therefore been worked on until people dropped. It failed at the **unfolding**. And the fault that ended it wasn't really the stuck panel. Panels stick. It was that **one** stuck panel could silence the entire ship.

An engineer has a name for that: a **single point of failure**. A stubby spare antenna on the edge of the dish, a few ounces and a bit of wire, and Beagle 2 is a triumph with a limp. Pillinger is on every front page in the world. They'd know what broke, and they'd have three panels' worth of science while they thought about it. I'm confident that somebody on that team knew it, and that there weren't a few ounces to be had. That's what "no margin" means. It isn't that things break. It's that nothing is **allowed** to.

So the inquiry was right about the disease and wrong about the symptom.

The other thing I take from it is about silence. For eleven years "we heard nothing" was treated as though it meant "there was nothing." They aren't the same. A quiet instrument has told you only that it's quiet.

After the pictures came out, Pillinger's family was asked how they felt. They were glad, and they wished it had been a year earlier. So do I. He'd have been unbearable about it. He'd have earned it."""),
   ],
   "art": [(descent(), "The arrival, in eight steps. By the evidence of the 2015 pictures it got most of the way through the last one. Staff drawing from standard descriptions.", 3),
           (pixels(), "Why it took eleven years.", 8),
           (petals(), "The lander from above. Which panel stuck, if only one did, isn't known. Staff drawing, simplified.", 9)],
   "sources": [
    "Checked by search today: landed mass of 33.2 kg with 9 kg of instruments, the Blur call sign and Hirst target, and the 50 by 8 km ellipse (Wikipedia); discovery in HiRISE images of Feb 2013 and June 2014, Michael Croon's role and Alfred McEwen's remarks (JPL, HiRISE, UK government, EurekAlert); within 5 km of target (Physics World); antenna behind the panels (Nature News); two or three panels visible, and possible causes (ScienceDaily/UK Space Agency)",
    "Clemmet and colleagues, 'Beagle 2 on Mars: the discovery assessed' (2017), UCL Discovery, on three and possibly four panels, via search summary",
    "ESA, Spaceflight Now, Universe Today, SpaceNews and Times Higher Education on the inquiry: 19 recommendations in May 2004, no single cause, full report Feb 3, 2005; Aviation Week and the builders' written evidence on airbag tests; via search summaries",
    "From the standard accounts as I remember them, not re-checked today: Pillinger's background and illness, the 1989 meteorite work, the naming, the parachute change, the launch and separation, the listening attempts, the mistaken 2005 crater, the family's reaction and his death on May 7, 2014",
    "Descent-speed arithmetic (staff): 60 kg, 10 m canopy, drag coefficient 0.8; air density 0.017 kg/m3 on Mars and 1.2 on Earth; gravity 3.7 and 9.8 m/s2. Search-area arithmetic: ellipse area 314 km2 at 0.3 m per pixel is about 3.5 billion pixels",
    "Section 11 is the writer's opinion, including the remark about a spare antenna"]},
 ]}
