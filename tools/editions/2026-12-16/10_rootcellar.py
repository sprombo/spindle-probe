# The Root Cellar, Wed Dec 16, 2026. Self-reliance fundamentals.

def energy_bar():
    rows = [("Furnace blower, 50% of the time", 7.2), ("Refrigerator", 1.5), ("Lights, phone, router, radio", 0.8)]
    W, H = 800, 230
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]
    scale = 60
    for i, (name, kwh) in enumerate(rows):
        y = 25 + i * 60
        o.append('<text x="10" y="%d" font-size="17">%s</text>' % (y, name))
        o.append('<rect x="10" y="%d" width="%.1f" height="24" fill="%s" stroke="#000"/>' % (y + 8, kwh * scale, ["#555", "#999", "#ccc"][i]))
        o.append('<text x="%.1f" y="%d" font-size="17" font-weight="bold">%.1f kWh/day</text>' % (kwh * scale + 20, y + 27, kwh))
    o.append('<text x="10" y="215" font-size="15" font-style="italic">Staff worked example; your numbers come from your own nameplates. Total about 9.5 kWh a day.</text>')
    o.append('</svg>')
    return "".join(o)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "This week's storm is the kind that knocks out power in the Sierra and sometimes in the valley. So: the one thing many people don't realize about their gas furnace, how to size a battery to keep it running, and how much water to keep in the house.",
 "stories": [
  {"id": "furnace-power", "label": "How-to · With a staff worked example",
   "headline": "Your gas furnace needs electricity. Here's how to keep it running when the grid doesn't",
   "condensed": """**The surprise:** almost every modern gas furnace stops the moment the power goes out, even though the gas is still flowing. Its electronic igniter, its inducer fan (which pulls exhaust out through the flue), its control board and the big blower that pushes warm air through the ducts all run on 120-volt household power.

**The fix, in order of cost:**

- **Know your load.** Read the furnace's nameplate. The blower motor's amps times 120 gives watts while it runs.
- **Decide how long you need to last.** A cold night is 12 hours; a big storm can be days.
- **Get it connected safely.** An electrician can install a furnace power inlet or a small transfer switch, so a generator or battery can plug in without touching the rest of the house's wiring. Never "backfeed" through a dryer outlet with a double-ended cord: it can kill a lineworker down the street.

**A battery or generator?** For a furnace, a portable battery "power station" is quiet, safe indoors and enough for a night or two. A generator is better for longer outages, but only ever outdoors, 20 feet from the house, for the carbon-monoxide reasons covered in yesterday's Root Cellar.""",
   "art": [(energy_bar(), "A worked example for a cold-weather outage day. Assumptions: blower 600 watts (5 amps on the nameplate) running half the time; an efficient refrigerator; a few small loads. These are illustrative numbers, not measurements of any particular house.")],
   "full": [
    ("The worked example", """Let's size it with honest assumptions, stated so you can replace them with your own.

Say the furnace label lists the blower at 5 amps. At 120 volts that's 600 watts while running, plus a little for the inducer and controls. On a cold night the furnace might run about half the time, so the average is around 300 watts, or **7.2 kilowatt-hours a day**.

A modern refrigerator uses roughly 400 to 600 kilowatt-hours a year, according to typical Energy Star ratings, which is a bit over **1 to 1.5 kilowatt-hours a day**. Its compressor cycles, so it's a modest average with short spikes when it starts.

Lights, phones, the internet router and a radio might add **under 1 kilowatt-hour**.

That's about **9.5 kilowatt-hours a day** for heat, food and light. Now compare it with what's for sale. Portable power stations are commonly sold in the 1 to 3 kilowatt-hour range; some expandable systems reach 5 to 10 or more. So a single mid-size unit buys you **a cold night of furnace**, not a week. That's still enormous: the night is the dangerous part. For longer outages, the usual answer is a generator, or a battery plus solar panels to recharge it, or simply running the furnace only enough to keep pipes and people safe."""),
    ("Three details that trip people up", """**Pure sine wave.** Cheap inverters make a choppy "modified sine" output. Furnace control boards and the efficient variable-speed (ECM) blower motors in newer furnaces can misbehave or fail on it. Buy a battery or generator rated for pure sine wave output (most modern "inverter generators" and power stations are).

**Starting surge.** Motors draw several times their running current for a moment at startup. A unit that can run 600 watts might trip when the blower starts. Look at the surge rating, not just the continuous one.

**Polarity and ground.** Some furnace control boards refuse to light if the neutral and ground aren't bonded the way they expect, which happens with some portable generators. An electrician who installs the inlet will know how to handle it; it's one more reason not to improvise with cords."""),
    ("Keep the food, too", """The USDA's rule of thumb: a refrigerator keeps food safe for about **4 hours** if you keep the door shut. A full freezer holds its temperature for about **48 hours**, a half-full one about **24**. So the order of priorities in a winter outage is usually: heat first, food second. If the outage looks long and it's below freezing outside, a cooler on the shaded side of the house is a perfectly good refrigerator. When in doubt, a thermometer in the fridge settles it: above 40 degrees Fahrenheit for more than two hours, perishables go."""),
    ("If you have no backup at all", """Close off rooms you don't need and gather in one, ideally on the side away from the wind. Hang blankets over doorways. Wear a hat indoors. Let faucets drip on exterior walls to keep pipes from freezing. Never use a gas oven, grill or camp heater for heat indoors. A house loses heat slowly: a well-insulated one can stay above freezing for a day or more even in a Sparks cold snap. The risk isn't the first hour; it's the second night."""),
   ],
   "sources": ["Furnace and inverter basics: manufacturer installation manuals and US Department of Energy guidance on furnaces", "Energy Star refrigerator ratings (typical annual consumption ranges)", "USDA Food Safety and Inspection Service, 'Keeping Food Safe During an Emergency'", "Ready.gov and CDC guidance on generators and carbon monoxide", "Staff worked example; assumptions stated in the text"]},

  {"id": "water-store", "label": "How-to",
   "headline": "How much water to keep in the house, and how long it lasts",
   "condensed": """The official number from Ready.gov: **one gallon per person per day**, for drinking and basic hygiene, for **at least three days**, and ideally **two weeks** at home. For one person, two weeks is 14 gallons, about two of the common 7-gallon jugs. Add more for pets, hot weather or anyone sick, nursing or elderly.

**Storage:** commercially bottled water keeps until its date, unopened. Water you bottle yourself from the tap should go in clean, food-grade containers, sealed, in a cool, dark place, and be **replaced every six months**. Don't use old milk jugs: the proteins and sugars are hard to clean out and the plastic breaks down.

**You already have some:** your water heater holds a tank's worth (often 40 to 50 gallons) of drinkable water. Turn off its power or gas first, then drain from the valve at the bottom. Last week's Root Cellar covered how to treat water you're unsure of.""",
   "full": [
    ("Why a gallon is about right", """A resting adult needs roughly two to three liters of drinking water a day in mild conditions, more in heat or with exertion, which is a bit under a gallon. The rest of the gallon covers cooking and a minimum of washing. It's not luxurious: no showers, no flushing. For toilet flushing during a water outage, any water works, including what's left in a bathtub you filled when the storm warning came. Fill the tub before the storm, not during it."""),
   ],
   "sources": ["Ready.gov, 'Water' (emergency supply guidance)", "CDC, 'Creating and Storing an Emergency Water Supply'", "The Daily Spark, Dec 14, 2026 (water heater and chlorination)"]},
 ]}
