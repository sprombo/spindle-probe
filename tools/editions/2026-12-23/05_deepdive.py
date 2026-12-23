# The Deep Dive, Wed Dec 23, 2026: the Rutan Voyager, landed Dec 23, 1986.
# What was confirmed by search today vs. given from the standard accounts is
# separated in the sources. Worked numbers are the staff's.

def ledger(w=820, h=250):
    """Voyager's weight at takeoff, as a single bar."""
    parts = [("Fuel", 7011, "#333", "#fff"), ("Airframe", 939, "#fff", "#000"), ("Engines, crew, all else", 1744.5, "#bbb", "#000")]
    tot = 9694.5
    left, pw = 20, w - 40
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<text x="20" y="28" font-size="19" font-weight="bold">Voyager at takeoff: 9,694.5 pounds</text>')
    x = left
    for n, v, fill, ink in parts:
        bw = pw * v / tot
        out.append('<rect x="%.1f" y="44" width="%.1f" height="70" fill="%s" stroke="#000" stroke-width="2"/>' % (x, bw, fill))
        if n == "Fuel":
            out.append('<text x="%.1f" y="86" font-size="20" fill="%s" text-anchor="middle">Fuel: 7,011 lb (72 percent)</text>' % (x + bw / 2, ink))
        x += bw
    xa = left + pw * (7011 + 939 / 2.0) / tot
    xb = left + pw * (7950 + 1744.5 / 2.0) / tot
    out.append('<line x1="%.1f" y1="114" x2="%.1f" y2="138" stroke="#000"/><text x="%.1f" y="156" font-size="17" text-anchor="end">Airframe: 939 lb</text>' % (xa, xa, xa + 20))
    out.append('<line x1="%.1f" y1="114" x2="%.1f" y2="170" stroke="#000"/><text x="800" y="188" font-size="17" text-anchor="end">Engines, two people, everything else: about 1,744 lb</text>' % (xb, xb))
    fw = pw * 106 / tot
    out.append('<rect x="20" y="206" width="%.1f" height="24" fill="#333" stroke="#000"/><text x="%.1f" y="224" font-size="17">Fuel left at landing: 106 lb</text>' % (fw, 30 + fw))
    out.append('</svg>')
    return "".join(out)

def planform(w=820, h=360):
    """Top view of Voyager, simplified: long wing, canard, two booms, engine at each end."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    cx = 410
    # wing
    out.append('<polygon points="20,206 %d,176 800,206 800,214 %d,208 20,214" fill="#ddd" stroke="#000" stroke-width="2"/>' % (cx, cx))
    # canard
    out.append('<polygon points="270,82 %d,74 550,82 550,91 %d,92 270,91" fill="#ddd" stroke="#000" stroke-width="2"/>' % (cx, cx))
    # booms
    for x in (cx - 100, cx + 100):
        out.append('<path d="M%d 62 Q %d 74 %d 100 L%d 250 Q %d 282 %d 300 Q %d 282 %d 250 L%d 100 Q %d 74 %d 62 Z" fill="#bbb" stroke="#000" stroke-width="2"/>' % (x, x + 9, x + 10, x + 9, x + 5, x, x - 5, x - 9, x - 10, x - 9, x))
        out.append('<rect x="%d" y="270" width="6" height="34" fill="#333"/>' % (x - 3))
    # fuselage
    out.append('<path d="M%d 52 Q %d 60 %d 100 L%d 220 Q %d 246 %d 252 Q %d 246 %d 220 L%d 100 Q %d 60 %d 52 Z" fill="#fff" stroke="#000" stroke-width="3"/>' % (cx, cx + 18, cx + 19, cx + 17, cx + 12, cx, cx - 12, cx - 17, cx - 19, cx - 18, cx))
    for y in (48, 256):
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="5"/>' % (cx - 34, y, cx + 34, y))
    out.append('<text x="%d" y="30" font-size="16" text-anchor="middle">front engine: takeoff and climb, then shut off</text>' % cx)
    out.append('<text x="%d" y="284" font-size="16" text-anchor="middle">rear engine:</text><text x="%d" y="302" font-size="16" text-anchor="middle">ran the trip</text>' % (cx, cx))
    out.append('<text x="565" y="80" font-size="16">canard (small front wing)</text>')
    out.append('<text x="620" y="245" font-size="16">boom, full of fuel</text><line x1="616" y1="240" x2="522" y2="230" stroke="#000"/>')
    out.append('<text x="90" y="180" font-size="16">wing, full of fuel</text>')
    out.append('<line x1="20" y1="330" x2="800" y2="330" stroke="#000" stroke-width="2"/><line x1="20" y1="322" x2="20" y2="338" stroke="#000" stroke-width="2"/><line x1="800" y1="322" x2="800" y2="338" stroke="#000" stroke-width="2"/>')
    out.append('<text x="410" y="352" font-size="17" text-anchor="middle">about 111 feet, tip to tip</text>')
    out.append('</svg>')
    return "".join(out)

STORY = {
 "id": "voyager86", "label": "Deep Dive · History, 40 years ago today",
 "headline": "A hundred and six pounds: how two people flew around the world without stopping, in a plane that was nearly three-quarters gasoline",
 "condensed": """**The short version:** at **8:05 on the morning of December 23, 1986**, forty years ago today, a white airplane with wings like a dragonfly's touched down on a dry lake in the California desert. It had taken off from the same place nine days before. In between, it had gone **all the way around the world without landing and without taking on fuel.** Nobody had ever done that. It had started with **7,011 pounds** of gasoline. It had **106** left.

**The twist:** the hard part wasn't flying it. It was **weighing** it. *Voyager* was built by a handful of people in Mojave with almost no money, and every ounce was fought over, because an ounce of airplane had to be paid for with several ounces of fuel. The machine that came out was so light it could barely survive its own takeoff. It scraped off its wingtips before it left the ground.

**Why read the long version:** it's the purest engineering trade-off ever flown. One equation from the 1920s told them it was possible, and that there'd be nearly nothing to spare. Both turned out to be true.""",
 "art": [(planform(), "Voyager from above, simplified and not to exact scale. The long thin wing and the two booms carried most of the fuel. The crew lived in the narrow pod in the middle, with an engine at each end. Staff drawing."),
         (ledger(), "The whole problem in one bar. The structure of the airplane itself, 939 pounds, had to lift more than seven times its own weight in fuel. Figures as published; the 'everything else' block is what remains by subtraction. Staff drawing.", 3)],
 "full": [
  ("The last one", """By 1980 there weren't many firsts left in aviation. People had crossed the oceans, gone faster than sound and walked on the Moon. But one simple-sounding thing had never been done. Nobody had taken off, flown around the planet and come back **on one load of fuel.**

It had been done with help. An Air Force bomber, *Lucky Lady II*, went around nonstop in **1949**, refueled in the air by tankers. The longest flight anyone had made **without** refueling belonged to another bomber: a B-52 flew from Okinawa to Spain in **1962**, about **12,500 miles**. The trip around is roughly twice that. The most capable long-range aircraft in the world, with eight jet engines, could get halfway.

The story goes that three people sat down to lunch in Mojave, California, in **1981**. **Burt Rutan** designed odd-looking, extremely efficient airplanes that people built in their garages out of foam and fiberglass. His older brother **Dick** had flown hundreds of combat missions in Vietnam and now flew test flights for him. **Jeana Yeager** (no relation to Chuck) was a pilot, a draftsman and a holder of speed and distance records. Burt mentioned that the new carbon-fiber materials might make it possible. Then he sketched something on a **napkin.**

It wasn't a normal airplane with a big tank. It was a big tank that happened to fly."""),
  ("The equation in the way", """There's a formula that decides how far an airplane can go. It's named for **Louis Breguet**, a French aviation pioneer, and Shop Talk takes it apart today. In words: your range depends on **three things multiplied together.**

First, how efficiently your engine turns fuel into push. Second, how cleanly the airplane slips through the air, measured by the ratio of **lift to drag**. And third, how much of your takeoff weight is **fuel**.

The third one hides a cruelty. Fuel has to be **carried**. The gasoline you'll burn on the ninth day must be hauled through the first eight, and carrying it burns gasoline. So doubling your fuel doesn't double your distance. The returns shrink, and shrink again.

Ordinary light airplanes are perhaps a fifth or a quarter fuel at takeoff. To go around the world with the best engines and the cleanest shape he could imagine, Burt Rutan needed something over **seventy percent**. Everything that wasn't fuel would have to fit in what was left: the wings, the engines, the wheels, the radios, two people and their food.

Turn it around and you see what weight cost them. By the staff's arithmetic from the published figures, *Voyager* took off weighing about **3.5 times** what it weighed when it landed. So **every pound that stayed aboard to the end added about 3.5 pounds at takeoff**: itself, and two and a half pounds of gasoline to carry it around the planet. A wrench. A sandwich nobody ate. A coat of paint.

Burt's rule in the shop, people remember, was to toss a part in the air before putting it on. **If it comes down, it's too heavy.**"""),
  ("Building the tank", """They had no government money and no major sponsor. Companies gave materials. Volunteers gave weekends. People mailed in small checks, and the names of the donors went into a book. Dick Rutan and Jeana Yeager, who were a couple when it began, gave it more than five years. They did a great deal of the building with their own hands in a hangar at Mojave Airport.

The structure was a **sandwich**: two very thin skins of carbon fiber with a core of paper-like honeycomb between. It's the same trick as corrugated cardboard. The skins take the load, and the light core only has to hold them apart. The finished airframe weighed **939 pounds**. That's for an airplane with a wingspan of **about 111 feet**, wider than that of many airliners of the day.

They cooked the pieces in a homemade oven. The wing spars were so long that nobody had made anything quite like them.

Because the fuel was the cargo, it went everywhere: **17 tanks**, in the wings, in the two long booms on either side, in the small front wing called a **canard**. Spreading it out had a point. If you put seven thousand pounds of fuel in the middle and hang light wings on each side, the wings must be strong enough to hold up the middle, and strong means heavy. Put the fuel **in** the wings, where the lift is, and each stretch of wing mostly carries itself. The structure could be frighteningly thin.

It had two engines, one at each end of a narrow pod. Both would run for takeoff and the heavy early hours. Then the front one would be **shut off** and the rear one, a small liquid-cooled engine of **110 horsepower**, would push the whole thing around the world. Many motorcycles make more.

Between the engines was the place for the people. Published figures put the space at about **seven and a half feet long and two feet wide**. One would fly. The other would lie alongside, and try to sleep, a foot or so from a running engine. They'd do that for nine days."""),
  ("It flapped", """*Voyager* first flew on **June 22, 1984.** It flew, and it was awful.

An airplane so light and so long isn't stiff. The wings bent up and down in flight by feet. Worse, when it was heavy with fuel, the bending wings and the pitching body could feed each other. The nose would rise, the wings would flex, the nose would drop, a little more each time. Pilots call it **porpoising.** If you didn't catch it at once, it would grow until the airplane came apart. Dick Rutan could damp it by hand if he gave it complete attention. Nobody can give anything complete attention for nine days. The answer was an **autopilot**, tuned to catch each swing before it grew.

That meant that if the autopilot failed while they were heavy, they might have only minutes. They carried a spare. That was a few pounds, and nobody argued.

In July 1986, they flew up and down the California coast for **four and a half days**, over 11,000 miles, setting a distance record almost as a rehearsal. They came back deaf from the noise and worn out. They now knew it could be done and how bad it would be.

Then, on **September 29**, on a test flight, a **propeller blade came off.** An engine with half a propeller shakes like a washing machine with a brick in it, and it can tear itself off the airplane in seconds. They got it shut down and landed. The light propellers they'd been using were finished as an idea. The new ones would have to be **metal**, which meant heavier, and there was a season to catch.

A propeller company, **Hartzell**, took on the job as an emergency. **John Roncz**, a self-taught aerodynamicist who had shaped *Voyager*'s wings, drew the blades. The new propellers flew on **November 15.** That's under seven weeks from accident to flight. The heavier blades turned out to be more **efficient** too, and helped pay for their own weight."""),
  ("Fourteen thousand feet of runway", """**Sunday, December 14, 1986**, Edwards Air Force Base. It was one of the longest runways in the world: **15,000 feet**, nearly three miles.

They'd filled the tanks through the night. The airplane had never been this heavy. In testing they'd stopped well short of a full load, because every heavy takeoff was a gamble and there was no sense in taking it twice. So this morning was both the flight and the first test of whether it was possible. It weighed **9,694.5 pounds.**

At **8:01** it began to roll, about as fast as a bicycle.

The wings were heavy with fuel and hanging low. In a normal takeoff they'd have begun to lift as the speed built. But the wings of this airplane bent, and the way they bent, twisted slightly nose-down, made the air push them **down.** The tips touched the runway. From the ground, people could see them **dragging**, grinding away, at the ends of two wings full of gasoline.

In the cockpit, Dick Rutan didn't know. He could see the airspeed, and that it was behind the plan. He could see the runway going by. On the radio, Burt was asking him to ease back on the stick to raise the wings. He held on, waiting for the speed. If he'd pulled up early, he'd have had more drag and less chance. If he'd waited too long, there was a fence.

They used **14,200 feet.** At last the wings came up, and went on up, bowing into a great arc, and the airplane was hanging beneath them. It had been rolling for **two minutes and six seconds.** It had **less than 800 feet** left.

Then someone in the chase plane looked at the wingtips. The little upright fins on the ends, the **winglets**, were ground through and hanging by threads. Foam and torn skin were showing. If a loose piece tore back into the wing, it could open a fuel tank.

There was no way to go out and fix it. So Dick Rutan **skidded** the airplane sideways, to let the wind get hold of the broken pieces. First one winglet tore free, and later the other. Burt, flying alongside, did the sums on how much the damage would cost in drag. It was a few percent. They had, he thought, a few percent.

They turned west, toward Hawaii."""),
  ("The bookkeeper", """Now the work changed from courage to accounting.

Seventeen tanks fed one engine, and they had to be emptied in the right order. Take too much from the left and the airplane rolls right. Take too much from the front and it won't hold its nose up. All day and night, one of them was moving fuel from here to there with small pumps and a panel of valves. **Jeana Yeager wrote down every transfer.** That log was the only true record of how much they had, since the gauges couldn't be trusted to do it.

Weather didn't care about the log. Over the western Pacific there was a **typhoon**, some 600 miles wide. The team's weather people, working from satellite pictures in a trailer at Mojave, steered them along its edge, where the spin of the storm gave them a **tailwind**. They got a push from a typhoon.

Off Africa and over it, thunderstorms stood higher than they could climb. They went up to **20,500 feet**, in an unpressurized cabin, on oxygen, to thread between them. That burned fuel. They were flying heavy over mountains with one engine that wasn't enough and two that drank too much.

The heat, the noise and the lack of sleep did their work. Dick had trouble giving up the controls. Jeana was battered against the walls in rough air, and came home covered in bruises. By their own later account they were no longer a couple. They'd stayed for the airplane. There was no one else who could do it.

On about the sixth day, the warning light for the rear engine's **oil** came on. They'd been so absorbed in the weather that the oil had run low. They added some, and waited to learn if they'd cooked the only engine that mattered. They hadn't."""),
  ("The night over the Atlantic", """After Africa came the Atlantic, in the dark, with no moon to show them the clouds.

Near Brazil they flew into a thunderstorm they never saw. The Smithsonian's account says it threw the airplane into a **ninety-degree bank**: one wing at the sky and the other at the sea. Ten years on, Dick Rutan described being pitched about, completely out of control, and nearly upside down.

This was an airplane that could be broken by its own bouncing. It had never been banked much more than a gentle turn. No one had any idea whether it could stand on its wing.

There's a trick to it, and he had about a second to use it. If you **pull** when you're on your side, you load the wings and tighten the turn into a dive. If you let go, and let the nose fall and the speed build, the load comes **off** the wings, and then you can roll level. He let it fall. It rolled level.

It was lighter by then. If it had happened over the Pacific, with the tanks full, the wings would very likely have come off."""),
  ("Five minutes of silence", """On the last night they were off the coast of **Mexico**, heading north, nearly home. They were pushing against headwinds and picking over what was left in the tanks. The front engine was off, to save fuel.

An electric pump failed. They worked around it by using the engine's own pump to pull fuel from a tank. Somewhere in the lines, air got in.

**The rear engine coughed and stopped.**

It was dark. They were at about 8,000 feet, over the ocean, in an airplane with no engine running, and after nine days it was suddenly **quiet.** You can hear the wind in the tapes. The rear engine had no starter; it depended on the propeller turning in the wind. The **front** one had a starter, but it had been off for days and was stone cold.

On the radio was **Mike Melvill**, a friend and fellow test pilot, in Mojave. He kept his voice level and told Dick to **start the front engine.** Down they went, gliding. The airplane glided beautifully; that's what it was for.

At about **3,500 feet** the front engine caught. As the nose came up level, fuel ran back to the rear pump, and that one started as well. They left **both** running the rest of the way. They were finished with saving."""),
  ("A hundred and six pounds", """At dawn on the 23rd, they came over the desert. There were thousands of people on the dry lake bed at Edwards. They had some minutes in hand, so Dick Rutan flew past them a few times, low, and then Jeana Yeager cranked down the landing gear, by hand.

Wheels down at **8:05 a.m.** Nine days, three minutes and forty-four seconds. The official distance was just under **25,000 miles**, at an average of about **116 miles an hour**.

They drained the tanks to see. Of 7,011 pounds, there were **106** left: about **18 gallons.** One and a half percent.

A few days later President Reagan gave them and Burt the Presidential Citizens Medal. The airplane never flew another mission. It was hung in the Smithsonian's National Air and Space Museum, with its scraped wingtips left as they were. It had been an airplane for two and a half years and had one job.

In **2005**, a jet called *GlobalFlyer*, also designed by Burt Rutan, carried **Steve Fossett** around alone in **67 hours**. Dick Rutan died in **2024**, at 85. Nobody has ever gone around on one tank in a plane driven by propellers since, and there isn't much reason to. It's been done."""),
  ("What it teaches, plainly", """**1. Know which number is the boss.** Dozens of things mattered on *Voyager*. One mattered more than all the rest: the share of takeoff weight that was fuel. When every argument in the shop could be settled by asking what it did to that one number, a dozen people could work without a rulebook.

**2. Know the price of a pound.** They knew what weight cost them, in fuel, all the way through. Most projects have a hidden currency like that: watts, seconds, dollars per part, minutes of a customer's patience. Work it out, write it on the wall, and most decisions make themselves.

**3. Margin is a choice, made early.** They landed with one and a half percent. By any normal standard that's reckless, and they knew it. They spent their margin on the possible. For a one-time feat with two volunteers, that's a decision grown people may make. For a bridge, it's a crime. What matters is that somebody **decides**, out loud.

**4. Test the thing that frightens you, and say so when you can't.** They never tested a full-weight takeoff. They didn't pretend otherwise.

**5. The person with the notebook saved the flight.** There were two pilots, and history remembers the one at the stick in the storm. But an airplane with seventeen tanks and gauges you can't trust goes around the world on somebody's handwriting.

If you're reading this at breakfast, look at the clock. Forty years ago, more or less now, they were turning onto final."""),
 ],
 "watch": "The airplane itself, at the Smithsonian's National Air and Space Museum in Washington. Galleries there have been moving around; check before you go.",
 "sources": ["Smithsonian National Air and Space Museum, Rutan Voyager object record: times, takeoff roll, runway left, 20,500 feet over Africa, the 90-degree bank, 106 pounds remaining; via search summary today", "Aerotech News, UPI (Dec 23 and Oct 2, 1986) and AOPA Pilot (Feb 1987) on the fuel pump, the engine restart and the propellers, via search summaries; accounts differ on which pump failed first and on which engine lost the blade in September", "Encyclopedia of Flight/EBSCO, Museum of Flight, migflug.com and Google Arts & Culture on dimensions, tanks and airframe weight, via search summaries; one distance figure of 26,366 miles also circulates, and 24,987 is the official one", "Roanoke Times, Dec 15, 1996, for Dick Rutan's description of the storm, via search summary", "From the standard histories, not re-checked this morning: the napkin lunch, the 'if it comes down' line, the July 1986 coastal flight, the porpoising, wing twist on takeoff, the bruises, the B-52 record, the medal, the altitude when the engine quit. See Yeager, Rutan and Patton, Voyager (1987)", "Staff arithmetic: 9,694.5 lb less 7,011 lb plus 106 lb gives about 2,790 lb at landing; ratio 3.5. Eighteen gallons assumes about 6 pounds per gallon"],
}

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "One long story, for an anniversary. Forty years ago this morning, the most fragile great airplane ever built came home. (It has nothing to do with OpenAI's program of the same name, which could learn a thing or two from it about margins.)",
 "stories": [STORY],
}
