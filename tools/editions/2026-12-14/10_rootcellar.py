COOLDOWN = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 330" width="780" height="330" font-family="Georgia,serif">
<rect width="780" height="330" fill="#fff"/>
<line x1="70" y1="270" x2="750" y2="270" stroke="#000" stroke-width="2"/>
<line x1="70" y1="20" x2="70" y2="270" stroke="#000" stroke-width="2"/>
%s
<line x1="70" y1="%.1f" x2="750" y2="%.1f" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>
<text x="745" y="%.1f" font-size="16" text-anchor="end" font-style="italic">32&#176; at the warmest pipe in the house</text>
<polyline fill="none" stroke="#000" stroke-width="4" points="%s"/>
<polyline fill="none" stroke="#777" stroke-width="3" stroke-dasharray="10 6" points="%s"/>
<text x="410" y="318" font-size="17" text-anchor="middle">hours after the heat goes out (outside: 20&#176;F)</text>
<text x="520" y="80" font-size="17">solid: average indoor air</text>
<text x="520" y="102" font-size="17" fill="#555">dashed: pipe in an outside wall</text>
</svg>"""

def _cool():
    import math
    def y(t): return 270 - (t - 20) * 250.0 / 50
    def x(h): return 70 + h * 680.0 / 36
    grid = []
    for t in (20, 30, 40, 50, 60, 70):
        grid.append('<text x="62" y="%.1f" font-size="16" text-anchor="end">%d&#176;</text>' % (y(t) + 5, t))
    for h in (0, 6, 12, 18, 24, 30, 36):
        grid.append('<text x="%.1f" y="292" font-size="16" text-anchor="middle">%d</text>' % (x(h), h))
    room = " ".join("%.1f,%.1f" % (x(h), y(20 + 48 * math.exp(-h / 17.0))) for h in range(0, 37))
    wall = " ".join("%.1f,%.1f" % (x(h), y(20 + 40 * math.exp(-h / 6.0))) for h in range(0, 37))
    return COOLDOWN % ("".join(grid), y(32), y(32), y(32) - 6, room, wall)

COOL_SVG = _cool()

SECTION = {
 "name": "The Root Cellar: Self-Reliance", "writer": "Juniper Hardtack",
 "intro": "Technical fundamentals for when the systems we rely on hiccup. Calm, practical, no bunker required.",
 "stories": [
  {"id": "furnace", "label": "Explainer · Worked example",
   "headline": "The furnace quits on a 20-degree night. How long do you have?",
   "condensed": """A house cools like a cup of coffee: fast at first, then slower as it nears the outside temperature. In a rough worked example for a typical 1,800-square-foot house, the living room falls from 68 into the 50s in about eight hours and approaches freezing after about a day. Pipes in outside walls, crawlspaces and garages can freeze much sooner.

The plan: keep water moving (drip the faucets on outside walls), open cabinet doors under sinks, retreat to one small room, and never heat with anything that burns fuel indoors unless it's rated for indoor use, with a working carbon monoxide alarm. If the outage will be long, shut off the main and drain the pipes.""",
   "art": [(COOL_SVG, "A rough worked example, not a measurement: a house with a heat-loss rate of 600 BTU per hour per degree and about 10,000 BTU per degree of stored heat, starting at 68 with 20 outside. Pipes in exterior walls see something much colder than the average room.")],
   "full": [
    ("A house is a leaky battery", """Think of your house as a battery that stores heat. Its walls, framing, drywall, furniture and floors all hold warmth, and the house leaks that warmth to the outdoors through walls, windows, the attic and every crack. Engineers describe the leak with one number, often written UA: how many BTUs per hour the house loses for every degree of difference between inside and outside. The storage is another number, C: how many BTUs it takes to warm the whole house by one degree.

Divide storage by leak, C over UA, and you get the house's time constant: roughly how many hours it takes to lose about two-thirds of its temperature difference with the outdoors.

Let me be clear that what follows is an illustrative estimate, not a measurement of your house. For a fairly ordinary 1,800-square-foot house, a heat loss of around 600 BTU per hour per degree is plausible, and adding up the drywall, wood framing and furniture gives on the order of 10,000 BTU per degree of storage. That gives a time constant of about 17 hours. A tight, newer house will do better; a drafty old one, worse. A basement or a concrete slab adds a lot of storage and slows everything down."""),
    ("Running the numbers", """With 68 inside and 20 outside, the temperature difference is 48 degrees. After one time constant, 17 hours, about 63% of that is gone: the house is around 38. To reach the 50s takes about 8 hours. To approach 32 takes about a day.

That's the average. The number that matters is the coldest pipe. A pipe in an outside wall, in a crawlspace, or under a sink against an exterior wall is much more tightly coupled to the cold. It might see freezing temperatures in a few hours on a windy night while the living room is still 55. Wind makes everything worse: it pulls warm air out through cracks, increasing the leak rate.

Sparks this week: lows in the upper 20s, calm. That's a fairly gentle test. Waterloo on Tuesday night: 18 and clear. That's a real one."""),
    ("Why pipes burst, and the trick that prevents it", """Water expands about 9% when it freezes, and most people assume the ice itself splits the pipe. It usually doesn't, at least not where you'd expect. Research done at the University of Illinois in the 1990s found that pipes typically burst somewhere between an ice blockage and a closed faucet. The growing ice plug acts like a piston, squeezing the trapped liquid water downstream until the pressure splits the pipe at its weakest point, often a spot that never froze at all.

That's why dripping a faucet works. The drip isn't about keeping the water warm; it keeps a path open so the pressure can escape. Drip both the hot and cold taps on fixtures along outside walls. Open the cabinet doors under sinks so room air can reach the pipes. Let a slow drip run in the laundry or any fixture fed by a pipe through the garage."""),
    ("Staying warm without poisoning yourself", """**Never** run a generator, a charcoal or propane grill, or a camp stove indoors or in an attached garage, even with the door open. Carbon monoxide is odorless, and the CDC counts hundreds of unintentional deaths from it in the United States every year, with a spike during winter storms and power outages. Keep a generator at least 20 feet from the house with the exhaust pointing away from windows and doors. Never heat a home with a gas oven.

A battery-powered or battery-backup CO alarm is the single best $25 you can spend on this.

Heaters sold specifically for indoor use, such as small propane heaters with an oxygen depletion sensor, are designed for this situation. Follow the instructions to the letter, crack a window for fresh air, keep a CO alarm in the room, and don't sleep with one running unless the manufacturer explicitly allows it."""),
    ("The one-room strategy", """Heat a small space instead of a big one. Pick one room, ideally an interior room or one with south-facing windows. Close the doors and hang blankets over doorways. Open the south curtains during the day to let the sun in and close all curtains at sundown.

People are heaters. A resting adult puts out roughly 100 watts, about as much as an old incandescent bulb. A family of four in one closed bedroom is running a 400-watt heater just by being there. Sleeping bags rated for the cold, wool hats and layered blankets do more than you'd guess."""),
    ("If you have a generator", """A natural-gas furnace needs only a few hundred watts of electricity for its blower, igniter and controls. A modest generator can keep the whole house warm, if it's connected safely. That means a transfer switch or a panel interlock installed by an electrician. Never feed power into the house through a dryer outlet with a double-ended cord: it can energize the power lines outside and kill the line workers trying to restore service."""),
    ("If it's going to be long", """If the heat will be out for days in hard cold, the safe move is to drain the house: shut off the main water valve, open every faucet starting with the highest one in the house, then the lowest, and flush the toilets. Turn off the water heater's gas or power before draining it. Fill some jugs first. The next article is about the water you already have."""),
   ],
   "sources": ["Heat-loss example: the staff's own estimate, using standard heat-transfer relations; assumptions stated in the story", "Pipe-burst mechanism: University of Illinois Building Research Council research (1990s), as widely cited", "Carbon monoxide guidance: CDC (20-foot generator distance, no indoor fuel-burning appliances for heat)"]},

  {"id": "waterheater", "label": "Explainer",
   "headline": "The 40 gallons you forgot you own, and how to make any water safe",
   "condensed": """Most American homes have a water heater holding 40 to 50 gallons of clean water, plus more in the pipes and the toilet tanks (not the bowls). In an emergency that's two weeks or more of drinking water for one person. To drain it safely: turn off the gas or power, close the cold-water inlet, open a hot faucet somewhere in the house to let air in, and drain from the valve at the bottom.

Untrusted water can be boiled for one minute (three above 5,000 feet), or treated with plain, unscented bleach: 8 drops per gallon of 6% bleach, then wait 30 minutes. Dry calcium hypochlorite stores far longer than bleach and makes a stock solution you can dilute.""",
   "full": [
    ("The hidden reserve", """When the water stops, or comes out brown after a main break, your house still holds a surprising amount. A standard tank water heater holds 40 to 50 gallons. Every toilet tank holds a couple of gallons of the same water that comes out of the tap. Your pipes hold more.

To get water out of the heater: first turn off the gas valve or the circuit breaker. A heater that runs empty can damage itself. Close the cold-water inlet valve on top so that if the city's water is contaminated, it doesn't flow in. Open a hot-water faucet somewhere in the house; that lets air in so the water can drain. Then attach a short hose to the drain valve at the bottom, or put a clean pan under it, and open it slowly. Let the water cool first. The first gallon or so may carry rust-colored sediment; let it settle. Water from the heater is generally treated city water and fine to drink, but if you're not sure, treat it."""),
    ("Boiling", """Boiling is the gold standard against germs. The EPA says a rolling boil for at least one minute, or three minutes above 5,000 feet. Sparks is around 4,400 feet, so one minute is enough, but three costs you little. If boiled water tastes flat, pour it back and forth between clean containers a few times. Boiling doesn't remove chemicals or salt, and it uses fuel, which may be scarce in an outage."""),
    ("Bleach, done right", """Plain household chlorine bleach works if it's unscented and has no additives; check the label for sodium hypochlorite at around 6% or 8.25%. The EPA's numbers for clear water: 8 drops of 6% bleach, or 6 drops of 8.25%, per gallon. Stir and wait 30 minutes. The water should have a faint chlorine smell. If it doesn't, repeat the dose and wait another 15 minutes. If the water is cloudy, let it settle and filter it through a clean cloth or coffee filter first. Double the dose for water that's cloudy, colored or very cold.

The catch is that bleach doesn't keep. Sodium hypochlorite breaks down over months, faster when warm. A jug that's been in a hot garage for two years may be much weaker than its label, which is why the smell test matters."""),
    ("The long-storage option", """Calcium hypochlorite, sold as granular "pool shock," is the same active chemistry in a dry form that stores for years when sealed. The EPA describes a two-step method: dissolve one heaping teaspoon, about a quarter ounce, of high-test granular calcium hypochlorite in two gallons of water to make a stock solution. Then add one part of that stock to 100 parts of water you want to treat, about a pint of stock per 12.5 gallons, and wait 30 minutes. Mix the stock in a ventilated spot and wear eye protection. Use a product that's plain calcium hypochlorite, with no algaecides or clarifiers.

It's a strong oxidizer, so it deserves respect: store it sealed, cool and dry, away from anything flammable, from acids and from other pool chemicals. Mixing it with the wrong thing can start a fire or release chlorine gas. Kept properly, a one-pound container can treat thousands of gallons."""),
    ("The bigger idea", """If you've ever looked at how a city treats water, you know the key word is contact time. Chlorine needs minutes to work, which is why treatment plants build big tanks where water sits after it's dosed, and why the EPA says wait 30 minutes rather than drinking right away. Your two-jug version of that plant is a pair of clean containers: one being treated, one ready to drink."""),
   ],
   "sources": ["EPA, 'Emergency Disinfection of Drinking Water' (bleach drops per gallon; calcium hypochlorite stock method; boiling)", "EPA guidance checked Dec 13, 2026, including boiling times"]},
 ]}
