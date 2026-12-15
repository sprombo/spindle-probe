COHB = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 320" width="780" height="320" font-family="Georgia,serif">
<rect width="780" height="320" fill="#fff"/>
<text x="390" y="30" font-size="18" text-anchor="middle" font-weight="bold">UL 2034: how soon a home CO alarm must sound</text>
<line x1="80" y1="270" x2="740" y2="270" stroke="#000" stroke-width="2"/>
<line x1="80" y1="270" x2="80" y2="50" stroke="#000" stroke-width="2"/>
<text x="40" y="160" font-size="15" transform="rotate(-90 40 160)" text-anchor="middle">minutes of exposure</text>
<g font-size="15">
<rect x="130" y="60" width="120" height="210" fill="#ddd" stroke="#000" stroke-width="2"/><text x="190" y="290" text-anchor="middle">70 ppm</text><text x="190" y="80" text-anchor="middle">60 to 240</text>
<rect x="330" y="225" width="120" height="45" fill="#999" stroke="#000" stroke-width="2"/><text x="390" y="290" text-anchor="middle">150 ppm</text><text x="390" y="218" text-anchor="middle">10 to 50</text>
<rect x="530" y="255" width="120" height="15" fill="#333" stroke="#000" stroke-width="2"/><text x="590" y="290" text-anchor="middle">400 ppm</text><text x="590" y="248" text-anchor="middle">4 to 15</text>
</g>
<text x="390" y="312" font-size="14" text-anchor="middle" font-style="italic">Bars show the latest allowed alarm time. Alarms may not sound at low levels on purpose.</text>
</svg>"""

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Self-reliance fundamentals. Today: the winter gas you cannot see, smell or taste, and the engineering of the little box that warns you.",
 "stories": [
  {"id": "co", "label": "Explainer · Safety",
   "headline": "Carbon monoxide: the gas that hides in winter, and the five-dollar box that out-thinks it",
   "condensed": """Carbon monoxide is made whenever fuel burns without enough oxygen: furnaces, water heaters, gas ranges, fireplaces, cars, and above all **portable generators**. You can't see, smell or taste it. It poisons by taking the place of oxygen in your blood.

**The rules that matter most:**
- A **CO alarm on every level** of the house and outside sleeping areas. Replace it when it reaches its end-of-life date, usually 7 to 10 years; the date is printed on the back.
- **Never run a generator indoors**, in a garage (even with the door open), or near a window, door or vent. The CDC says at least 20 feet from the house.
- **Never heat the house with a gas oven** or a charcoal grill.
- If the alarm sounds: **get everyone out into fresh air first**, then call 911 from outside. Don't hunt for the source.
- Headache, dizziness, nausea in several people (or pets) at once, better when you leave the house: think CO.""",
   "art": [(COHB, "The response times the UL 2034 standard requires of home carbon monoxide alarms. Drawn by the staff from the standard's published thresholds.")],
   "full": [
    ("The chemistry", """Hemoglobin, the protein in red blood cells that carries oxygen, has four binding sites. Carbon monoxide binds to the same sites, and it binds hundreds of times more tightly than oxygen does. Breathe a little CO for a long time and it steadily occupies more of those sites, because it doesn't let go easily. The result is called carboxyhemoglobin, and the percentage of your hemoglobin tied up that way is what doctors measure.

It's worse than simply losing carrying capacity. CO bound to one site makes the remaining sites hold their oxygen more tightly, so the oxygen that is still carried is released less readily to the tissues that need it. The brain and heart, the most oxygen-hungry organs, suffer first. That's why the early symptoms (headache, confusion, fatigue) are so easily mistaken for flu, and why people asleep can slide from mild symptoms to unconsciousness without waking."""),
    ("Why it's a winter problem", """CO poisoning peaks in winter for three reasons, and they stack. Homes are closed up, so combustion products have nowhere to go. Furnaces and water heaters run hard, and a cracked heat exchanger or a flue blocked by a bird's nest or snow can spill exhaust into the house. And winter storms cause power outages, which bring out generators, the deadliest source by far. A small portable generator's engine produces as much CO as many idling cars. Run in a garage attached to the house, it can reach dangerous levels inside in minutes.

Today's Weather Desk has a Sparks connection, too: inversions trap air at ground level. That doesn't put CO in your house, but it's a reminder that "it'll blow away" isn't always true, outdoors or in."""),
    ("How the alarm decides", """A home CO alarm doesn't sound at the first trace of gas. That surprises people, but it's careful engineering. CO harm depends on concentration and time together, because the blood soaks it up gradually. The UL 2034 standard, which nearly every alarm sold in the US meets, specifies a window for each concentration: at 70 parts per million the alarm must sound within 60 to 240 minutes; at 150 ppm, within 10 to 50 minutes; at 400 ppm, within 4 to 15 minutes. It also requires the alarm not to sound at low levels such as 30 ppm for 30 days. The chart above shows the shape.

That's a deliberate trade-off between two failures. Sound too eagerly, and people get false alarms from a gas stove's normal startup and pull the batteries out, which is the Therac lesson from the Deep Dive in another form: alarms that cry wolf get ignored. Sound too late, and people get hurt. The standard's answer integrates exposure over time, roughly the way your blood does.

Most alarms use an electrochemical cell: CO reacts at an electrode and produces a tiny current in proportion to the concentration. The cell slowly degrades, which is why alarms have end-of-life dates and a distinctive chirp when they reach them. A chirp with fresh batteries usually means "replace me," not "replace my battery." """),
    ("A generator plan, written down", """If you have a generator, or might buy one for an outage, decide where it goes before the outage, in daylight, with a tape measure. It should be outdoors, at least 20 feet from the house, with the exhaust pointed away from doors, windows and vents, and on the downwind side. It needs a dry spot or a proper cover, because a generator in the rain is an electrocution risk. Use a heavy, outdoor-rated extension cord of the right gauge, and never backfeed a house through a dryer outlet; it can kill a lineworker down the street. A properly installed transfer switch is the right way to connect a generator to household circuits.

Then put a battery-powered CO alarm in the room nearest the generator's location, as a second line of defense. Defense in depth again: the plan is the software, the alarm is the fuse."""),
    ("Checklist for this week", """1. Count your CO alarms. One per level, plus outside bedrooms, is the usual recommendation. 2. Read the date on the back of each. 3. Press the test button. 4. If you have gas appliances, has the furnace been inspected this year? 5. If a storm buries the house, clear snow from the furnace and water-heater vents outside, which on many newer furnaces are plastic pipes low on an outside wall."""),
   ],
   "sources": ["US Centers for Disease Control and Prevention, carbon monoxide poisoning prevention guidance (public domain), general background", "UL 2034, Standard for Single and Multiple Station Carbon Monoxide Alarms, alarm thresholds as widely published", "US Consumer Product Safety Commission, generator safety guidance (public domain), general background"]},
  {"id": "ice", "label": "Explainer · Winter",
   "headline": "Salt, sand or nothing: the physics of the icy front step",
   "condensed": """For Waterloo this morning and McHenry County tomorrow: a quick guide to ice on steps and walks.

**Salt melts; sand grips.** Rock salt (sodium chloride) lowers the temperature at which water freezes, so it turns ice into brine. It works well near freezing and slows down a lot as temperatures fall into the teens. **Sand** or grit doesn't melt anything, but it gives traction immediately at any temperature. On a very cold morning, sand is often the better tool.

**Best practice:** shovel first, before the snow gets packed into ice. Apply salt before a freeze or right after shoveling, sparingly; a coffee mug of salt covers more than people think. Use sand or kitty litter for grip when it's too cold for salt to work. And for older walkers: ice cleats that slip over shoes prevent more falls than any amount of salt.""",
   "full": [
    ("Why salt melts ice", """Ice at the surface is constantly melting and refreezing at the molecular level, even below freezing; at equilibrium the two rates balance. Dissolved salt ions get in the way of water molecules rejoining the ice crystal, without slowing the melting side much. So the balance tips toward melting, and the freezing point of the brine drops. The more salt dissolved, the lower it goes, down to a limit: for sodium chloride, the coldest a salt-water mix can stay liquid is a little below zero Fahrenheit.

In practice, salt needs some liquid water to get started, and as the temperature drops, it melts much less ice and much more slowly. That's why road crews switch to other chemicals, or mix salt with liquid brine, on bitter nights. Calcium chloride, sold for sidewalks, works at much colder temperatures and even releases heat as it dissolves, which is why it feels warm in a wet hand."""),
    ("What salt costs", """Salt is hard on things. It speeds corrosion of steel, which is why cars in the Midwest rust from below. It can damage concrete, especially concrete less than about a year old, because brine soaks into the surface and makes freeze-thaw cycles more destructive. It's hard on lawns and plants along the walk, and it irritates dogs' paws. None of that means don't use it. It means use the least that works, sweep up what's left when the ice is gone, and keep sand handy for the coldest days."""),
    ("The fall is the real danger", """For older adults, a fall on ice is one of the most serious everyday winter risks, far more likely than any dramatic emergency. The basics: wear shoes with real tread or cleats, walk like a penguin (short steps, feet flat, weight over your front foot), keep hands out of pockets for balance, and use the railing. And a porch light on a timer, so nobody steps out onto black ice in the dark."""),
   ],
   "sources": ["Basic physical chemistry of freezing-point depression (general background)", "General winter safety guidance from the CDC and National Safety Council (general background)"]},
 ]}
