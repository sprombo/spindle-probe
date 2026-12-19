# The Root Cellar, Sat Dec 19, 2026. Frozen pipes; cold injuries.

def pipe_diagram():
    w, h = 800, 230
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="40" y="90" width="720" height="44" fill="#fff" stroke="#000" stroke-width="4"/>')
    out.append('<rect x="44" y="94" width="160" height="36" fill="#ddd"/>')
    out.append('<text x="124" y="118" font-size="15" text-anchor="middle">from the main</text>')
    out.append('<rect x="250" y="94" width="130" height="36" fill="#555"/>')
    out.append('<text x="315" y="80" font-size="16" text-anchor="middle">ice plug forms</text>')
    out.append('<text x="315" y="74" font-size="1"> </text>')
    out.append('<rect x="384" y="94" width="300" height="36" fill="#bbb"/>')
    out.append('<text x="534" y="118" font-size="15" text-anchor="middle">trapped water: pressure climbs</text>')
    out.append('<rect x="690" y="70" width="40" height="84" fill="#000"/>')
    out.append('<text x="710" y="60" font-size="15" text-anchor="middle">closed faucet</text>')
    out.append('<path d="M520 134 L530 160 L540 134" fill="none" stroke="#000" stroke-width="3"/>')
    out.append('<text x="530" y="182" font-size="15" text-anchor="middle" font-style="italic">the pipe splits here, often away from the ice</text>')
    out.append('<text x="400" y="215" font-size="15" text-anchor="middle">A dripping faucet lets the pressure out. Staff drawing.</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Sunday's wind could take the power, and Monday's freeze follows. Two fundamentals for that combination: keeping water pipes from bursting, and recognizing cold injuries before they get serious.",
 "stories": [
  {"id": "pipes", "label": "Fundamentals · From plumbing and insurance-industry guidance",
   "headline": "Why pipes burst where they do, and the two things that save them",
   "condensed": """**The surprise:** a frozen pipe usually **doesn't split where the ice is.** Water expands about 9 percent when it freezes. When a plug of ice forms in a cold section, it seals off the water between the plug and a closed faucet. As more ice forms, it pushes against that trapped water, and because water won't compress, the pressure climbs until the pipe gives way, often in a warmer section downstream where no ice ever formed. That's why a pipe can burst inside a heated wall.

**Fix one: let it drip.** A faucet left open to a slow drip on a cold night does two things: moving water is slower to freeze, and, more important, the open faucet **relieves the pressure** so a plug can't build it up. Drip the faucets on outside walls, hot and cold both.

**Fix two: know your main shutoff.** Find it today. In most Sparks houses it's where the line enters, often in the garage, a utility closet or near the water heater, and there's usually a curb valve at the meter box by the street. If a pipe bursts, shutting the main in the first minute is the difference between a mop and a contractor.

**Monday's risk is modest** in the valley, lows near or a bit below freezing. It rises if the power is out Sunday night and the house cools, and for pipes in exterior walls, crawlspaces, garages and hose bibs.""",
   "art": [(pipe_diagram(), "Why pipes split away from the ice: the plug traps water against a closed valve, and ice growth raises the pressure of the trapped water. Staff drawing.")],
   "full": [
    ("Before the freeze: a 20-minute list", """- **Disconnect garden hoses.** A hose left attached keeps water in the outdoor faucet, and frost-free hose bibs only work when they can drain. Put on a foam cover if you have one.
- **Open cabinet doors** under sinks on outside walls, so room heat reaches the pipes.
- **Keep the heat at 55°F or higher** if you're away, and don't let a garage with pipes in it drop far below freezing.
- **Find and test the main shutoff.** Turn it a quarter turn and back. An old gate valve that hasn't moved in years can stick or leak at the stem; better to learn that now.
- **Know where the water heater's shutoff is**, too, and which breaker or gas valve controls it."""),
    ("If a pipe freezes (no water, or a trickle)", """Leave the faucet open: as you thaw the pipe, water needs somewhere to go. Then apply gentle heat to the section you suspect, starting nearest the faucet and working back: a hair dryer, a heat lamp kept clear of anything flammable, a space heater at a safe distance, or towels soaked in hot water. **Never use an open flame**, a torch or a propane heater on a pipe: it's a leading cause of house fires in cold snaps, and a torch can boil the water inside and burst the pipe. Keep heating until full flow returns. If you can't find or reach the frozen section, call a plumber."""),
    ("If a pipe bursts", """Shut the main. Turn off the water heater (power or gas) if the leak is on the hot side or the heater is draining. Open a low faucet to drain the lines. If water is near outlets, a panel or appliances, shut off that power at the breaker only if you can reach the panel without standing in water. Photograph everything before cleanup for insurance, and get wet drywall, carpet and pads dry within a day or two; mold starts quickly."""),
   ],
   "sources": ["American Red Cross and Insurance Institute for Business and Home Safety (IBHS) frozen-pipe guidance", "US Fire Administration on heating-related fires", "Physical property: water expands about 9 percent on freezing"]},

  {"id": "coldinjury", "label": "Fundamentals · From CDC and Red Cross first-aid guidance. Not medical advice",
   "headline": "Hypothermia and frostbite: the early signs, and what not to do",
   "condensed": """Monday morning won't be dangerous for anyone dressed for it. Cold injuries happen when something goes wrong: a car stuck on a closed pass, a power outage in a cold house, wet clothes in wind. Know the signs.

**Hypothermia** is the body's core cooling below about 95°F. **Early signs:** shivering, fumbling hands, and, importantly, **confusion and poor judgment**, which means the person often doesn't notice. CDC's "umbles" are a good memory aid: someone who **stumbles, mumbles, fumbles and grumbles** may be getting hypothermic. Shivering that **stops** while the person is still cold is a bad sign, not a good one.

**What to do:** get them out of wind and wet, remove wet clothing, and warm the **core first**: chest, neck, head and groin, with dry blankets, skin-to-skin contact, and warm sweet drinks if they're alert. **Severe hypothermia is an emergency: call 911** and handle the person gently.

**Frostbite** is freezing of skin and the tissue under it, mostly fingers, toes, nose, ears and cheeks. **Frostnip**, the early stage, is red, numb skin that recovers fully when warmed. Real frostbite turns skin white or grayish-yellow, firm or waxy, and numb.

**What not to do:** **don't rub** frostbitten skin (it damages the tissue), **don't use a heating pad, stove or fire** to warm it (numb skin burns easily), and **don't thaw it if it might refreeze**, because thaw-and-refreeze is far worse than staying frozen until you reach real shelter. Warm it in warm, not hot, water, and get medical care.""",
   "full": [
    ("Why wind matters more than the thermometer", """Your body heats a thin layer of air next to the skin. Wind strips that layer away and replaces it with cold air, so you lose heat faster at the same temperature. The Weather Service's wind chill index puts a number on it. On Sunday night, a temperature in the 30s with gusts in the 50s or 60s makes the exposed-skin heat loss feel like much colder air. Wet clothing is worse still: water conducts heat away from the body about 25 times faster than air. A soaked cotton sweatshirt in Sunday's rain and wind is a genuine hazard; wool and synthetics keep some insulating value when wet."""),
    ("For an outage in a cold house", """Pick one room, ideally on the south side and small, and close it off. Hang blankets over windows and doors. Everyone sleeps in that room, in layers and hats, in sleeping bags if you have them. Eat and drink: digestion makes heat. And the rule from earlier this week bears repeating because it's the one that kills: never bring a grill, camp stove or generator inside, and never run a car in a closed garage. Carbon monoxide gives no warning."""),
   ],
   "sources": ["CDC, 'Hypothermia' and 'Frostbite' (Winter Weather: Prevent cold-related illness)", "American Red Cross first-aid guidance on cold emergencies", "NWS wind chill chart (2001 revision)"]},
 ]}
