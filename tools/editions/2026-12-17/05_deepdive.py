# The Deep Dive, Thu Dec 17, 2026: Air Canada Flight 143, the "Gimli Glider" (1983).
# Written from the published record: the Canadian Board of Inquiry (Lockwood)
# report, 1985, and widely published accounts including Hoffer and Hoffer,
# "Freefall" (1989). No live sources needed.

def box(x, y, w, h, lines, fill="#fff", bold=False):
    out = ['<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#000" stroke-width="3"/>' % (x, y, w, h, fill)]
    for i, ln in enumerate(lines):
        out.append('<text x="%d" y="%d" font-size="17" text-anchor="middle"%s>%s</text>' % (x + w / 2, y + 26 + 22 * i, ' font-weight="bold"' if (bold and i == 0) else "", ln))
    return "".join(out)

def arrow(x1, y1, x2, y2):
    return ('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="3"/>' % (x1, y1, x2, y2)
            + '<path d="M%d %d L%d %d L%d %d Z" fill="#000"/>' % (x2, y2, x2 - 10, y2 - 6, x2 - 10, y2 + 6))

def fuel_chain():
    w, h = 800, 420
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif"><rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h)]
    o.append('<text x="400" y="28" font-size="20" text-anchor="middle" font-weight="bold">One number, two units</text>')
    o.append(box(20, 50, 220, 100, ["DRIPSTICK", "reads fuel volume", "in LITRES"], "#eee", True))
    o.append(arrow(240, 100, 290, 100))
    o.append(box(290, 50, 220, 100, ["x 1.77", "(pounds per litre:", "the old habit)"], "#ddd", True))
    o.append(arrow(510, 100, 560, 100))
    o.append(box(560, 50, 220, 100, ["RESULT treated", "as KILOGRAMS", "(but it's pounds)"], "#eee", True))
    o.append(box(20, 200, 220, 100, ["SAME LITRES"], "#eee", True))
    o.append(arrow(240, 250, 290, 250))
    o.append(box(290, 200, 220, 100, ["x 0.80", "(kilograms per litre:", "what the 767 needed)"], "#ddd", True))
    o.append(arrow(510, 250, 560, 250))
    o.append(box(560, 200, 220, 100, ["TRUE MASS", "in KILOGRAMS", "about 45% as much"], "#fff", True))
    o.append('<text x="400" y="345" font-size="18" text-anchor="middle">Ratio of the two factors: 0.80 / 1.77 = 0.45.</text>')
    o.append('<text x="400" y="372" font-size="18" text-anchor="middle">A crew that believed it had enough for Edmonton had less than half.</text>')
    o.append('<text x="400" y="399" font-size="15" text-anchor="middle" font-style="italic">Staff drawing. The density of jet fuel varies a little with temperature; 0.80 kg/L is typical.</text>')
    o.append('</svg>')
    return "".join(o)

def glide():
    w, h = 800, 340
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif"><rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h)]
    o.append('<line x1="40" y1="290" x2="770" y2="290" stroke="#000" stroke-width="3"/>')
    o.append('<line x1="60" y1="50" x2="740" y2="290" stroke="#000" stroke-width="3" stroke-dasharray="10 6"/>')
    o.append('<path d="M52 44 l30 6 l-30 6 z" fill="#000"/>')
    o.append('<line x1="60" y1="50" x2="60" y2="290" stroke="#777" stroke-width="2"/>')
    o.append('<text x="70" y="175" font-size="17">height lost</text>')
    o.append('<text x="380" y="315" font-size="17" text-anchor="middle">distance covered over the ground</text>')
    o.append('<text x="470" y="150" font-size="19" font-weight="bold">glide ratio = distance / height</text>')
    o.append('<text x="470" y="178" font-size="17">airliner, clean, engines out: roughly 12 to 1 (the</text>')
    o.append('<text x="470" y="200" font-size="17">crew\'s own estimate from their altimeter)</text>')
    o.append('<text x="470" y="230" font-size="17">sailplane: 40 to 1 or better</text>')
    o.append('<text x="470" y="252" font-size="17">landing gear down: much worse</text>')
    o.append('</svg>')
    return "".join(o)

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "July 23, 1983. A brand-new Boeing 767 runs out of fuel at 41,000 feet over Ontario, halfway to Edmonton. The story of how it got there is a story about units, checklists and a broken solder joint. The story of how it got down is about two pilots, one of whom happened to fly gliders, and the other of whom happened to know an abandoned air base, which wasn't quite abandoned. About 12 minutes.",
 "stories": [
  {"id": "gimli", "label": "History · Written from the Board of Inquiry record and published accounts",
   "headline": "The Gimli Glider: the 767 that ran out of fuel because of a conversion factor, and landed on a drag strip",
   "condensed": """**The short version.** In 1983, Canada was halfway through going metric, and Air Canada had just received its first airplane designed in metric units, the Boeing 767. On July 23, Flight 143 left Montreal for Edmonton, via Ottawa, with **61 passengers and 8 crew**. Its electronic fuel gauges weren't working, so the ground crew measured the fuel by hand, with dipsticks, in litres. To turn litres into weight, someone used **1.77, the number of pounds in a litre of jet fuel**, when the 767's paperwork needed **kilograms, about 0.8 per litre**. The plane took off with **less than half** the fuel the crew believed they had.

At **41,000 feet** over northwestern Ontario, both engines quit. The cockpit's new glass screens went dark. Captain **Bob Pearson**, who flew gliders as a hobby, and First Officer **Maurice Quintal**, who had once been stationed at a Royal Canadian Air Force base at **Gimli, Manitoba**, glided the airliner to that base's old runway, which was now a **drag racing strip** with a family event under way. Pearson used a glider pilot's trick, the **sideslip**, to lose height, the nose gear collapsed, and the airplane scraped to a stop. **Nobody died.**

**Why it matters.** Gimli is the textbook case of a units error, but the units were only the last link. A broken part, a confusing rulebook, an airline mid-transition and a string of reasonable people each doing something almost right all lined up. The full story is below.""",
   "art": [(fuel_chain(), "The arithmetic at the heart of Flight 143. The dripstick readings were correct. The conversion factor wasn't. Staff drawing."),
           (glide(), "What 'gliding' means for an airliner. With no engines, every mile forward costs height. Staff drawing, not to scale; the 12-to-1 figure is the crew's rough in-flight estimate as reported in published accounts.")],
   "full": [
    ("1. A new airplane in a country between two systems", """In the early 1980s, Canada was in the awkward middle of metric conversion. Road signs had switched to kilometres in 1977. Gasoline was sold by the litre. But a nation's industry doesn't convert on a single day, and aviation was among the most stubborn holdouts, because almost everything in aviation, from altitudes in feet to speeds in knots to fuel in pounds, was set by American manufacturers and international convention.

Air Canada's older jets, the DC-8s, DC-9s, Boeing 727s and Lockheed TriStars, measured their fuel in pounds. The Boeing 767 was different. Air Canada had ordered it configured for metric units, so its fuel was measured in kilograms. The airline took delivery of its first 767s in 1982 and early 1983. Aircraft 604, registered C-GAUN, was one of the newest airplanes in the fleet, just months old.

The 767 was also one of the first "glass cockpit" airliners. Instead of dozens of round mechanical gauges, it had computer screens, and a two-person crew instead of three. The flight engineer, whose job on older jets included calculating the fuel load, was gone. On the 767, the airplane's computers knew how much fuel was aboard. The fuel quantity indicating system, or FQIS, read sensors in the tanks and showed the total on the flight deck. Pilots no longer did fuel arithmetic as a matter of routine. Neither, it turned out, did anyone else reliably know how to."""),
    ("2. The broken processor", """The FQIS on aircraft 604 had a fault. The system's processor had two channels, built so that if one failed the other would keep the gauges working. On 604, one channel had a bad electrical connection, which the investigation later traced to a faulty solder joint. The redundancy was supposed to handle exactly that. But the fault was of a kind that, instead of letting the good channel take over cleanly, could leave the whole display blank.

In the days before the accident, the plane had flown with intermittent fuel gauge trouble. Technicians in Edmonton, working on it the day before, found that pulling a circuit breaker for one channel brought the gauges back. It's here that the story turns into a game of telephone. Over the next day, through a chain of conversations between technicians and pilots across two cities, different people came away with different beliefs: that the gauges worked with the breaker pulled, that the plane had already flown a leg with blank gauges, that this was acceptable as long as the fuel was measured by hand.

One technician in Montreal, running a test of the system, reset the circuit breaker in a way that left the gauges blank, and tagged it. The pilots who took the airplane on July 23 believed, from what they were told, that it had come in from Edmonton that way and was cleared to continue."""),
    ("3. The rulebook nobody could quite read", """Every airliner has a document called the Minimum Equipment List, or MEL. It says which parts can be broken while the airplane still legally flies, and under what conditions. The 767's MEL was new, the airplane was new, and Boeing's manual, the Board of Inquiry later found, had been revised so often in those early months that pilots struggled to keep track.

The MEL said a 767 could not be dispatched with no working fuel quantity indicators. Captain Pearson looked at it. But he had been told, in a conversation at the airport, that the plane had flown in that way, and he came away believing that a measured fuel load would satisfy the rules. The investigation found the MEL was clear on the point, and that the captain had erred in accepting the airplane. It also found that Air Canada had given its pilots and mechanics confusing procedures, and that the airline had been flying 767s with inoperative gauges on other occasions. Nobody in the chain thought they were taking a risk, because each believed someone else had checked."""),
    ("4. Litres, pounds and kilograms", """With the gauges blank, the fuel had to be measured by hand. The 767's tanks had drip sticks, also called dripsticks or floatsticks: calibrated rods that are pulled down from the bottom of the wing until fuel drips out, giving a reading that a table converts into volume. The readings were in litres.

The flight plan needed fuel by mass, because engines burn fuel by mass. For the trip from Montreal through Ottawa to Edmonton, the crew needed 22,300 kilograms, including reserves. To get from litres to kilograms you multiply by the fuel's density: about 0.8 kilograms per litre for jet fuel, varying a little with temperature.

The number that got used was 1.77. That's the density in pounds per litre. It was the number on the paperwork the fuelers and mechanics had always used for the airline's other jets, which measured fuel in pounds. Nobody on the ground had ever been trained to do this calculation for a 767. The crew and the ground staff worked it out together, on paper, and the paper said they had enough. In fact, because a pound is a bit less than half a kilogram, they had less than half of what they believed. The figure most widely published is that the airplane left Montreal with roughly 22,300 pounds of fuel, about 10,100 kilograms, when it needed 22,300 kilograms.

They made the same error twice. At the Ottawa stop, the dripsticks were read again, and the calculation was done again, with the same factor. The paper said they had plenty. So the airplane took off for Edmonton, a flight of about 1,800 miles, with fuel for well under half of it.

This is the part every engineering student is told about, and the lesson usually drawn is "always write your units." That's right, but it's not the whole lesson. Nobody wrote 1.77 without units out of carelessness. They wrote it because it was the number they'd always written. The error wasn't in anyone's arithmetic. It was in a system that changed one airplane's units without changing everyone's habits around it."""),
    ("5. Forty-one thousand feet", """About an hour after leaving Ottawa, cruising at 41,000 feet over northwestern Ontario, the cockpit sounded a warning: low fuel pressure in the left fuel pump. Then the other left pump. The pilots, believing they had plenty of fuel, suspected a pump failure. Within minutes the warnings spread to the right side. They turned for Winnipeg, the nearest major airport.

The left engine stopped. The crew prepared for a single-engine landing, a routine emergency. Then a sound none of them had ever heard on a 767 came from the cockpit speakers: a long "bong," the all-engines-out warning. It wasn't in their training because nobody had imagined they would need it. The right engine stopped.

On a glass-cockpit airplane, electrical power comes from the engines. With both engines dead, most of the screens went dark. What remained were a few battery-powered standby instruments: a small artificial horizon, an airspeed indicator, an altimeter and a magnetic compass. The 767's flight controls are hydraulic, and the hydraulic pumps are also driven by the engines. As the engines spooled down, a small propeller called the ram air turbine, the RAT, dropped out of the fuselage into the airflow. Spun by the wind, it drives a hydraulic pump, enough to move the controls, heavily, as long as the airplane is moving fast enough. (Shop Talk explains how it works.)

So: a loaded twin-engine jetliner, no engines, a handful of instruments, controls that worked as long as the airspeed held. And a problem nobody had a checklist for. The 767's emergency manual had no procedure for losing both engines and no figure for the airplane's best gliding speed, because Boeing hadn't imagined it would be needed."""),
    ("6. The glider pilot", """Bob Pearson was a veteran Air Canada captain, but the detail everyone remembers is that he was also an experienced glider pilot. Gliders have no engines at all; their pilots spend every flight managing a single budget, height, and trading it for distance and time. Pearson picked a speed he judged would give the best glide, about 220 knots, and held it.

Maurice Quintal worked the numbers in the other direction. Using the standby altimeter and the distance readings from air traffic control's radar, he checked how much height they lost per mile. By his estimate, they were losing roughly 5,000 feet every ten nautical miles, a glide ratio of about 12 to 1 (a nautical mile is about 6,076 feet). At that rate, Winnipeg was too far. They weren't going to make it.

Quintal suggested Gimli. He had served at RCAF Station Gimli, a former military air base on the shore of Lake Winnipeg, and he knew it had long runways. Winnipeg's controller found it on his radar, and it was in reach. What neither the crew nor the controller knew was that the base had closed years earlier, and one of its two parallel runways had become Gimli Motorsport Park. On that Saturday, the Winnipeg Sports Car Club was holding a "family day": car and go-kart races, with families camped along the old runway and a guardrail down its middle."""),
    ("7. Too high", """Gliding in, the crew faced the problem that bedevils every engine-out landing: getting the height exactly right. Too low and you land short, in a field. Too high and you overshoot the runway, with no engines to go around and try again. As they approached Gimli, they were too high and too fast.

They lowered the landing gear, which on the 767 normally needs hydraulic power. With the RAT barely keeping the controls working, the crew used the alternate system: unlock the gear and let gravity pull it down. The main gear fell and locked. The nose gear came down but didn't lock, because the airflow pushed back against it.

Then Pearson did something no airline pilot does with a jetliner. He put the airplane into a forward slip: full rudder one way, the wings banked the other, so the airplane flew partly sideways, presenting its broad flank to the wind. That increases drag enormously, so the airplane loses height fast without gaining speed. Glider and light-plane pilots use it routinely. Nobody had ever tried it in a 767, and nobody knew if the airplane would recover from it near the ground. Doing it also blocked the airflow to the RAT, so the controls went heavier at the worst moment. Pearson held the slip, then straightened out just over the runway's threshold."""),
    ("8. The drag strip", """The 767 touched down at Gimli. Pearson stood on the brakes, and two tires blew. The unlocked nose gear collapsed, and the nose dropped onto the concrete and scraped along it, throwing sparks, and the friction slowed the airplane faster than brakes alone could. The plane came to rest on the old runway's guardrail, by most accounts a few hundred feet short of the people at the race event, who'd seen a silent airliner coming at them and had started to run.

There was a small fire in the nose area, which people from the race put out with hand extinguishers. Because the airplane was tilted nose-down, the rear doors were high off the ground, and some passengers were hurt jumping from the end of the steep escape slides. Those were the only injuries. All 69 people aboard survived.

The flight from engine failure to landing took about 17 minutes, by the most widely published accounts."""),
    ("9. The second van", """The best detail in the whole story came the next day. Air Canada sent a team of mechanics to Gimli to repair the airplane well enough to fly it out. They drove from Winnipeg in a van. On the way, the van ran out of fuel.

The 767 was patched up at Gimli, given a new nose gear, and flown out about two days later. It went back into service, and flew for Air Canada for another 25 years, until it was retired in 2008 and flown to the desert storage yard in Mojave, California, where pieces of it were later sold off as souvenirs."""),
    ("10. The verdict", """The government appointed a Board of Inquiry, led by Justice George Lockwood, which reported in 1985. Its findings spread the blame widely. Air Canada had failed to assign clear responsibility for calculating fuel loads on the new airplane, had trained nobody to do it, and had let confusing MEL procedures stand. The maintenance chain had passed along garbled information about the fuel gauges. And the crew had accepted an airplane the MEL said shouldn't have flown, and had done fuel arithmetic without checking it against any independent number.

Air Canada demoted Captain Pearson for six months and suspended First Officer Quintal for two weeks. Three maintenance workers were also suspended. Then, in 1985, the two pilots received the first-ever Diploma for Outstanding Airmanship from the Fédération Aéronautique Internationale, the world body for air sports, for the landing.

Both judgments can be right at once. The crew made a mistake that a well-designed system would have caught. Then, with a problem no one had trained them for, they flew one of the finest pieces of emergency airmanship in history. Simulator reconstructions afterward, by accounts of the time, had other crews attempt the same glide; they reportedly did not get the airplane down on the runway."""),
    ("11. What an engineer should take from it", """Write your units, yes. But three deeper lessons are in this story, and they're the ones I'd tape above a desk.

**Transitions are the dangerous part.** A fully metric airline would have been fine. A fully imperial one would have been fine. The accident happened in the gap: one airplane, in a fleet otherwise in pounds, with paperwork and habits that hadn't caught up. If you're ever changing units, file formats, a supplier or a control system, the riskiest day is the day both versions exist side by side. Mars Climate Orbiter was lost in 1999 to the same shape of error, one team's software working in pound-force seconds and another's expecting newton-seconds.

**Automation removes practice.** The 767 took the fuel calculation away from a flight engineer and gave it to a computer. When the computer broke, the job fell to people who had never done it on that airplane. Any system that automates a task should ask: when this fails, who does it by hand, and when did they last practice?

**Redundancy that fails together isn't redundancy.** The FQIS had two channels so one could fail. A single bad joint in one channel blanked both. True redundancy means independent failure modes, and the best independent check here would have been the simplest: a rough estimate of fuel burn from the previous flights, compared with the number on the paper. A sanity check from a different direction catches errors that a careful repeat of the same method never will. That's why they made the mistake twice, in Montreal and Ottawa: they checked the calculation by doing the calculation again."""),
   ],
   "sources": ["Board of Inquiry into Air Canada 767 Flight 143 (George H. Lockwood, commissioner), Final Report, 1985", "William and Marilyn Hoffer, 'Freefall: 41,000 Feet and Out of Fuel' (1989)", "Transport Canada and aviation-safety literature summaries of the accident; FAI Diploma for Outstanding Airmanship records", "NASA, Mars Climate Orbiter Mishap Investigation Board Phase I Report (1999)", "Specific numbers here are the widely published ones from the inquiry record and later accounts; some details (exact fuel figures, glide time, distance from spectators) vary between sources"]},
 ]}
