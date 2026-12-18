# The Root Cellar, Fri Dec 18, 2026: downed power lines and wind-damaged trees;
# lighting for an outage. From utility safety, OSHA, CPSC and NFPA guidance.

def step_potential():
    w, h = 800, 280
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="20" y1="200" x2="780" y2="200" stroke="#000" stroke-width="3"/>')
    out.append('<path d="M120 60 Q 200 120 260 196" fill="none" stroke="#000" stroke-width="4"/>')
    out.append('<circle cx="262" cy="198" r="6" fill="#000"/>')
    out.append('<text x="130" y="50" font-size="16">downed line</text>')
    for r, lab in ((60, "higher"), (130, ""), (210, "lower")):
        out.append('<ellipse cx="262" cy="200" rx="%d" ry="%d" fill="none" stroke="#777" stroke-width="2" stroke-dasharray="6 4"/>' % (r, r / 4))
    out.append('<text x="262" y="250" font-size="15" text-anchor="middle">voltage in the ground fades with distance</text>')
    # person with wide stance
    out.append('<line x1="430" y1="120" x2="400" y2="200" stroke="#000" stroke-width="3"/><line x1="430" y1="120" x2="470" y2="200" stroke="#000" stroke-width="3"/><circle cx="430" cy="90" r="14" fill="#fff" stroke="#000" stroke-width="3"/><line x1="430" y1="104" x2="430" y2="122" stroke="#000" stroke-width="3"/>')
    out.append('<text x="435" y="230" font-size="15" text-anchor="middle">wide stride: feet at different voltages</text>')
    out.append('<line x1="640" y1="120" x2="636" y2="200" stroke="#000" stroke-width="3"/><line x1="640" y1="120" x2="646" y2="200" stroke="#000" stroke-width="3"/><circle cx="640" cy="90" r="14" fill="#fff" stroke="#000" stroke-width="3"/><line x1="640" y1="104" x2="640" y2="122" stroke="#000" stroke-width="3"/>')
    out.append('<text x="640" y="230" font-size="15" text-anchor="middle">feet together: shuffle away</text>')
    out.append('<text x="400" y="272" font-size="15" text-anchor="middle" font-style="italic">Step potential, schematic (staff drawing). Never approach a downed line to test this.</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Two fundamentals for a windy weekend: how to stay alive around a downed power line, and how to light a dark house without setting it on fire.",
 "stories": [
  {"id": "rc-lines", "label": "Fundamentals · Utility, OSHA and safety-council guidance",
   "headline": "A downed line: assume it's live, and know why your feet matter",
   "condensed": """**The rules, short:**

- **Assume every downed wire is live**, including phone and cable lines (you can't tell which is which, and they may be touching a power line). A line that isn't sparking or humming can still be energized, and lines can re-energize when an automatic recloser tries again.
- **Stay at least 35 feet away**, a figure many utilities use, and farther if the ground is wet or there's a fence or puddle nearby. Call the utility, then 911 if anyone is hurt or there's fire.
- **If you're too close, don't run.** Shuffle away with your feet together, never lifting one foot far from the other, until you're well clear.
- **If a line falls on your car, stay inside.** The car body is the safest place unless it's on fire. Call for help, warn people to stay back, and wait for the utility.
- **If you must leave a car that's on fire:** open the door, and **jump clear with both feet together**, without touching the car and the ground at the same time. Then shuffle away.
- **Never** try to move a line with a stick, a broom or anything else. "Non-conductive" household items aren't, at distribution voltages, especially when wet.""",
   "art": [(step_potential(), "When a live line touches the ground, current spreads out through the soil and the voltage falls off with distance. A long stride puts your two feet at different voltages, and the difference drives current up one leg and down the other.")],
   "full": [
    ("Why the ground itself becomes dangerous", """A distribution line in a neighborhood typically runs at several thousand volts to tens of thousands of volts between conductors. When one touches the ground, current flows into the soil and spreads out toward the system's grounding points. Soil isn't a great conductor, so as the current spreads, the voltage drops with distance from the contact point, in rings, like the ripples from a stone in a pond.

You don't have to touch the wire to be hurt. If your feet are in two different rings, there is a voltage between them, called the **step potential**, and your body completes the circuit between them. That's why the advice is so specific: feet together, short shuffles, never a stride. The same idea applies to touching anything connected to the line, like a fence or a car, while standing on the ground: that's **touch potential**.

Why doesn't the line always trip off? Because a wire lying on dry dirt or asphalt may draw too little current for the protective devices to notice it as a fault. It can sit there, energized, looking dead. That's the case that kills people."""),
    ("Trees after the wind, from the ground", """After a windstorm, look up before you walk under a tree. Arborists call broken branches hung in the canopy "widowmakers," which tells you what they think of them. Signs a tree needs a professional before anyone works near it: a split or crack in the trunk or a major limb; roots lifted on one side with the soil heaved up; a new lean that wasn't there before; or any contact with a wire. Don't cut a limb that's under tension (bent, pinned or holding up something else): when it's cut, it releases like a spring. Chainsaw work on storm damage is a leading cause of injuries after storms, and the most dangerous moment is the cut you weren't sure about. If a tree is on a service line to your house, call the utility; the line from the pole to your house is theirs to handle."""),
   ],
   "sources": ["Electrical Safety Foundation International (ESFI), downed power line guidance", "OSHA, 'Working Safely Around Downed Electrical Wires' fact sheet", "National Safety Council and utility safety guidance (NV Energy, PG&E) on downed lines and vehicles", "IEEE Std 80, 'Guide for Safety in AC Substation Grounding' (step and touch potential concepts)"]},

  {"id": "rc-light", "label": "Fundamentals · CPSC, NFPA and manufacturer data",
   "headline": "Lighting a dark house: headlamps first, candles last, and why your batteries care about the cold",
   "condensed": """**Ranked for an outage:**

1. **A headlamp per person.** Both hands free, light where you look. Nothing else beats it for cooking, finding the breaker panel or tending a kid.
2. **A lantern for the room.** A battery LED lantern lights a table; a flashlight pointed at the ceiling, or shone through a translucent water jug, does the same in a pinch.
3. **Flashlights** for walking around and for looking outside.
4. **Candles last.** They're dim, they're a fire risk, and in an outage they get used in exactly the conditions (tired people, kids, pets, unfamiliar placement) in which fires start. The National Fire Protection Association has long reported that candle fires peak in December. If you use one, put it in a sturdy holder on a stable surface, a foot away from anything that burns, and never leave it alone or near sleep.

**Don't use** camp stoves, lanterns that burn fuel, or grills indoors for light or heat. They make carbon monoxide.""",
   "full": [
    ("Lumens, and how much you actually need", """Lumens measure total light output. For reference, a household 60-watt incandescent bulb gives about 800 lumens. You need far less than that to function. A headlamp on 100 to 200 lumens is plenty for cooking and reading; many have a low mode of a few tens of lumens that runs much longer and is all you need to walk around a familiar house. The run-time numbers on packaging are measured under a standard (ANSI FL1) that allows output to fall to 10 percent of its starting value, so the "100 hours" is at the bottom of a long fade. Plan on less than the box says."""),
    ("Batteries in a cold house", """Battery chemistry slows as it gets cold. Ordinary alkaline AA cells lose a lot of their usable capacity near freezing, and more under heavy loads like a bright flashlight. Lithium primary cells (the non-rechargeable lithium AAs) hold up much better in the cold and store for many years, which makes them the best choice for an emergency kit. Rechargeable lithium-ion packs work in the cold but shouldn't be charged below freezing. Two practical moves: keep the spare batteries inside, not in the car or garage, and if a light dims in the cold, warming the batteries in a pocket often brings it back for a while.

Alkaline cells can also leak and corrode a flashlight that sits for years. Store the kit's lights with the batteries out, or use lithium cells, and check them when you change the clocks."""),
    ("The one-hour kit, if you do nothing else", """A headlamp per person, one lantern, spare lithium batteries for all of them, a battery bank charged to full, and a list taped inside a cabinet door with the utility's outage number and your neighbors' numbers. That's it. It fits in a shoebox and covers most outages people actually have."""),
   ],
   "sources": ["US Consumer Product Safety Commission, portable generator and carbon monoxide guidance", "NFPA, 'Candle Fires' research and safety tips", "ANSI/PLATO FL1 flashlight performance standard", "Battery manufacturers' published temperature performance data (Energizer, Duracell) for alkaline and lithium primary cells"]},
  {"id": "rc-house", "label": "Fundamentals · FEMA and building-science guidance",
   "headline": "Where a house fails in the wind: the garage door, the roof edge and the fence",
   "condensed": """Sunday's gusts are well below what destroys houses, but they're in the range that finds a house's weak points. Building scientists who study wind damage keep finding the same three:

**1. The garage door.** It's the biggest opening in most houses and often the least braced. In a strong gust it can bow inward and pop out of its tracks. If it fails, wind rushes into the garage and pressurizes it from inside, pushing up on the roof over it while the wind outside is pulling up too. FEMA's guidance for high-wind regions treats wind-rated or braced garage doors as one of the most effective upgrades. For Sunday: make sure the door is fully closed and latched, and don't open it during the peak gusts if you can avoid it.

**2. The roof edge.** Wind flowing over a roof speeds up and creates suction, strongest at the edges, corners and ridge. That's why shingles peel from the edges first, and why a few loose ones can start a zipper. If you know you have lifted or missing shingles, it's worth noting them now so you can check after the storm; don't go up on the roof in the wind.

**3. Fences and gates.** A solid board fence is a sail. In gusts it pushes hard on its posts, and old posts rotted at ground level snap. A gate left unlatched slams until its hinges fail. Latch gates, and if a fence section is already leaning, don't stand downwind of it.""",
   "full": [
    ("Why a 'solid' fence takes more force than a slatted one", """The force of wind on a surface goes roughly with the area facing the wind times the square of the wind speed. A solid fence presents its whole face; a fence with gaps between the boards lets some air through, reducing the pressure difference across it. That's why fence builders in windy areas often leave gaps or use shadowbox designs, and why a fence that survived fall breezes can go over on the one day a 65-mph gust arrives. The same idea is behind the Deep Dive: a solid girder facing the wind gets the full shove, and an open truss lets it through."""),
   ],
   "sources": ["FEMA, 'Home Builder's Guide to Coastal Construction' and wind-retrofit guidance on garage doors and roof edges", "Insurance Institute for Business & Home Safety (IBHS), FORTIFIED Home technical guidance", "ASCE 7, 'Minimum Design Loads for Buildings,' roof edge and corner pressure zones (general reference)"]},
 ]}
