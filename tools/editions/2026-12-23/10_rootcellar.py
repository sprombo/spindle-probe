# The Root Cellar, Wed Dec 23, 2026. Stuck in a snowed-in car; altitude and food.

def cycle(w=820, h=190):
    """Ten minutes on, fifty off, over three hours."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    left, pw = 30, 760
    out.append('<rect x="%d" y="40" width="%d" height="56" fill="#fff" stroke="#000" stroke-width="2"/>' % (left, pw))
    for i in range(3):
        x = left + i * pw / 3.0
        out.append('<rect x="%.1f" y="40" width="%.1f" height="56" fill="#333" stroke="#000"/>' % (x, pw / 18.0))
        out.append('<text x="%.1f" y="28" font-size="16">run 10 min</text>' % x)
        out.append('<text x="%.1f" y="75" font-size="17" text-anchor="middle">engine off, 50 min</text>' % (x + pw / 18.0 + pw * 5 / 36.0))
    for i in range(4):
        out.append('<text x="%.1f" y="120" font-size="16" text-anchor="%s">%d h</text>' % (left + i * pw / 3.0, "start" if i == 0 else ("end" if i == 3 else "middle"), i))
    out.append('<text x="410" y="164" font-size="18" text-anchor="middle" font-weight="bold">Clear the tailpipe by hand before every run. Every single one.</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Two pieces for the week. One is for a night you hope never to have, in a car that isn't going anywhere. The other is for the kitchen, and explains why Sparks cooks by different rules from the cookbook.",
 "stories": [
  {"id": "snowcar", "label": "Explainer · From state and federal winter-driving guidance; worked numbers are the staff's",
   "headline": "Stuck in a snowed-in car: stay put, dig out the tailpipe, and run the engine ten minutes an hour",
   "condensed": """**The short list, in order:**

- **Stay with the car.** It's shelter, and it's what searchers look for. People who set off on foot in blowing snow lose their way within sight of the road.
- **Be findable.** Call 911, give a mile marker or the last exit, and tie something bright to the antenna or door handle. Turn on the dome light only while the engine runs.
- **Clear the tailpipe.** Get out and dig snow away from the exhaust **before you start the engine, and again every time.**
- **Run the engine about 10 minutes an hour** for heat, with a window open a crack on the side **away from the wind.**
- **Insulate.** Put on everything you have. Stuff floor mats, maps and paper between you and the cold, and huddle together under whatever's there.
- **Move.** Clap, stamp, and bend your arms and legs every so often. Don't let everybody sleep at once.
- **Drink water.** Don't eat snow unless you've melted it.

**The killer is the exhaust.** Snow that covers the tailpipe can send **carbon monoxide** back into the cabin. You can't see it or smell it, and it makes you sleepy. People have died this way within minutes, in a car they thought was the safe place.""",
   "art": [(cycle(), "One pattern to follow. Advice varies from 10 minutes an hour to short runs a few times an hour; all of it says to clear the exhaust first. Staff drawing.")],
   "full": [
    ("How long will the gas last?", """Longer than you'd fear. A typical engine idling burns something like **0.3 to 0.5 gallons an hour** (my assumption; big trucks use more). Run it ten minutes in each hour, and that's about **0.07 gallons an hour.** On half a tank, say 7 gallons, you'd have around **100 hours.**

Leave it running the whole time and the same 7 gallons lasts about **17**. That's one reason for the ten-minute rule. The other is the exhaust: each hour of running is another hour in which drifting snow may close the pipe.

**So the most useful winter gear is a full tank.** Don't cross the Sierra or the Black Rock on a quarter."""),
    ("If you drive an electric car", """The common fear is being stranded with a dying battery. The arithmetic is kinder than that. Holding a small cabin at a tolerable temperature might take **1 to 2 kilowatts** once it's warm. With 40 kilowatt-hours left, that's **20 to 40 hours** without stopping, and much longer if you heat only the **seats**, which use perhaps a tenth as much.

And there's **no exhaust.** You can run the heat all night, buried to the windows, and it won't poison you. In this one situation the electric car is plainly the better place to be. Its weakness is afterward: nobody can bring you a can of electricity. So arrive at the mountains charged."""),
    ("What the cold is taking, and how to stop it", """You're a heater yourself. A resting adult gives off about **100 watts.** Two people make a 200-watt heater, which isn't much against the wind, but is quite enough inside a **small, still, insulated** space. So make the space small. Everyone in one row. Hang a blanket behind the front seats. Trapped air does the insulating, which is why three thin layers beat one thick one, and crumpled newspaper under a jacket works.

**Wet is the enemy.** Water carries heat away far faster than air. Brush the snow off before you get back in from clearing the tailpipe, and keep one set of gloves for outside and a dry pair for in."""),
    ("The box to put in the trunk today", """Our car kit from last week still holds. If you have ten minutes before a trip, the short version is: **a blanket or sleeping bag for each seat, a shovel, water, food that doesn't freeze hard, a flashlight, a phone cable that works in the car, something bright, and a bag of cat litter or sand.** Then add one item people forget: a battery **carbon monoxide alarm.** It weighs a few ounces, and it's awake when you aren't."""),
   ],
   "sources": ["Massachusetts state guidance on being stranded in winter; NHTSA as quoted by Snopes; CNN and SheKnows/AccuWeather on run times, via search summaries", "Idle fuel use, cabin heat and seat heater power: staff assumptions for illustration", "Resting heat output of about 100 watts: standard physiology", "General safety information; follow local officials"]},

  {"id": "altitude", "label": "Explainer · Food science, from USDA-based extension guidance; worked numbers are the staff's",
   "headline": "Water boils cold in Sparks. For the potatoes that's a nuisance. For canning, it can be deadly",
   "condensed": """**The fact:** water boils when its vapor can push back the air. Up here, at about **4,400 feet**, there's less air to push. So it boils at around **204 degrees**, not 212.

**For Christmas dinner:** anything that cooks **in water** takes longer, because boiling water is as hot as it gets, and turning up the flame only makes it leave faster. Give potatoes, beans, rice and pasta extra time. **Meat in the oven** hardly notices. The safe internal temperature is the same everywhere: **165** for poultry, by thermometer.

**For canning it's serious.** The spores of the bacterium that causes **botulism** can survive boiling, for hours. To kill them in **low-acid** food (vegetables, beans, meat, soup) you need about **240 degrees**, and the only way to get water that hot is **under pressure.**

**In Sparks that means more pressure than the recipe says:**

- **Dial-gauge canner:** guides I read call for **13 pounds** between 4,001 and 6,000 feet, against 10 or 11 near sea level.
- **Weighted-gauge canner:** use the **15-pound** weight anywhere above 1,000 feet.
- **Jam, pickles and fruit** (high acid) can go in boiling water, with extra time: about **10 more minutes** at our height, in one guide.

**Always use a tested recipe** and its altitude table.""",
   "full": [
    ("Checking the 13 pounds for ourselves", """You don't have to take the table on faith.

Steam at 240 degrees has a pressure of about **25 pounds per square inch**, counting from a perfect vacuum. That's a property of water and is the same in Sparks, Denver or Death Valley. But your gauge counts from the **air around you**. At sea level the air supplies 14.7 of those pounds, so the gauge must read **10.3.** Here the air supplies only about **12.5**, so the gauge must read **12.5** as well. Round up for safety, and there's your 13.

If you canned at the sea-level setting here, the inside would reach only about **235 degrees.** That sounds close. But killing spores is steeply sensitive to temperature: as a rule of thumb, each drop of **18 degrees** means you need **ten times** as long. Five degrees short means about **twice** the time. The jars would seal, look perfect, and might not be safe."""),
    ("Why sealed jars are the perfect trap", """Botulism spores are ordinary. They're in garden soil, and we swallow them often without harm. They only turn dangerous when they can **grow**, and for that they need warmth, moisture, little acid, and **no oxygen.** A badly processed jar of green beans offers all four.

The toxin they make is among the most poisonous substances known. It often gives **no sign**: no bulge, no smell. Hence the old rule, which is worth keeping: **when in doubt, throw it out**, and don't taste it to check.

If you've been given home-canned vegetables or meat and don't know how they were done, boil them hard before anyone tastes. The guidance is **10 minutes, plus one for each thousand feet** of altitude, so 15 minutes here. The toxin, unlike the spore, is destroyed by heat.

Acid is the other way out. At a pH below **4.6**, the spores can't wake up. That's why jam and pickles are forgiving and beans aren't, and why recipes for canned tomatoes, which sit right on the line, ask you to add lemon juice."""),
   ],
   "sources": ["Utah State, Virginia Tech and University of Minnesota extension guidance based on USDA tables, via search summaries; brackets vary slightly between guides, so use your canner's manual and the current USDA guide", "Steam pressure at 240°F (about 25 psia) and standard atmosphere at 4,400 feet (about 12.5 psia): standard tables; subtraction by the staff", "Tenfold change per 18°F (10°C): standard z-value for C. botulinum", "I found no Nevada-specific page this morning; University of Nevada, Reno Extension is the local authority"]},
 ]}
