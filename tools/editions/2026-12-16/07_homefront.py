# Home Front, Wed Dec 16, 2026. Sparks, Reno, Washoe County.

SECTION = {
 "name": "Home Front", "writer": "Marigold Sagebrush",
 "intro": "Data centers, a power-bill fight that started in Las Vegas, a road project that's eating a Sparks store's profits, and a hard conversation about classrooms.",
 "stories": [
  {"id": "datacenters", "label": "Reported · This Is Reno, KOLO",
   "headline": "Residents got 24 hours to read a 137-page data center report. The regional board agreed that wasn't enough",
   "condensed": """The **Truckee Meadows Regional Governing Board** voted last week to hold off on finalizing recommendations from its new data center report, after members of the public objected that the 137-page document had been posted about a day before the meeting. One account says a special meeting is planned for **January** to take more comment. The only dissent, by that account, came from Washoe County Commission Chair Clara Andriola.

**What the report recommends:** data centers drawing more than **20 megawatts** should be limited to industrial land, need discretionary approval, and be kept back from homes, schools and waterways. KOLO reported that **more than 90 percent** of people who commented during the study called for a moratorium or an outright ban. Reno's own pause on data center approvals runs through August 2027.

**What it isn't:** an ordinance. It's a stakeholder report. The cities and county would still have to write the rules.""",
   "full": [
    ("Why 20 megawatts is the line", """Twenty megawatts is roughly the continuous demand of a small town; the Energy Information Administration puts a typical American home at about 10,500 kilowatt-hours a year, an average draw of about 1.2 kilowatts, so it's on the order of fifteen thousand homes' average draw, running around the clock. Small server rooms and the data centers that serve local businesses fall well below it. The hyperscale campuses that have gone up at the Tahoe-Reno Industrial Center east of Sparks are planned at far larger scales, in some cases hundreds of megawatts. So the threshold is drawn to catch the big ones and leave the small ones alone.

The two resources that make people nervous here are electricity and water. Power, because new demand on that scale needs new transmission and generation, and the cost of those is shared across all ratepayers unless the rules say otherwise. Water, because many data centers cool with evaporative systems that consume water, though newer designs use closed loops or air cooling at the cost of more electricity. In a desert valley that already argues about the Truckee River, both are real questions, not just vibes."""),
   ],
   "watch": "The January special meeting date.",
   "sources": ["This Is Reno, 'Regional board delays vote on data center report after public objects to 24-hour review window,' Dec 2026, via search summary", "KOLO, Dec 11, 2026, via search summary", "The Cool Down, via search summary"]},

  {"id": "demandcharge", "label": "Reported · Multiple Nevada outlets",
   "headline": "NV Energy's new 'busiest 15 minutes' charge is pushed to July, and the incoming governor wants it banned",
   "condensed": """Nevada's attorney general and governor-elect, **Aaron Ford**, announced Monday that NV Energy agreed to postpone a planned **daily demand charge** for Southern Nevada residential customers from **January 1 to July 1, 2027**. The utility has asked the Public Utilities Commission to approve the new date.

The charge would replace part of the fixed monthly fee with one based on **a household's highest 15-minute burst of use each day**. Ford says he'll ask the 2027 Legislature to forbid mandatory peak-demand charges on homes and small businesses. NV Energy says it welcomes more time but that the delay doesn't fix what it sees as unfair billing between customers.

**Does this touch Sparks?** The coverage describes it as a Southern Nevada change. Northern Nevada's rates are set in separate cases, but a law like the one Ford wants would apply statewide.""",
   "full": [
    ("What a demand charge measures, and why it's controversial", """Your normal bill counts energy: kilowatt-hours, the total you used over the month. A demand charge counts power: the highest rate you drew, in kilowatts, during a short window. Run the oven, the dryer and the air conditioner at once for 15 minutes, and that becomes your number for the day, even if you used little the rest of the time.

The utility's argument is engineering. Wires, transformers and power plants are sized for the peak, not the average, so customers who spike hard cost more to serve. Businesses have paid demand charges for decades for exactly that reason.

The critics' argument is also engineering, plus fairness. Households can't see their 15-minute peak in real time without extra equipment, so they can't easily respond to the price. And the people hit hardest can be the ones who can't stagger their appliances: big families, people working from home, anyone with an electric car charging after work.

The tool that makes demand charges reasonable is a smart thermostat or home energy monitor that warns you before you spike. If the charge does come in July, that's the thing to buy, and it's one of the few cases where adding a gadget actually saves money."""),
   ],
   "sources": ["Las Vegas Sun, 'NV Energy puts demand charge on hold until July,' Dec 14, 2026, via search summary", "KTNV, Nevada Globe and Focal News, Dec 14-15, 2026, via search summaries", "Fox Reno headline, Dec 2026"]},

  {"id": "prater", "label": "Reported · News 4 / Fox Reno; owner's figure",
   "headline": "A Sparks discount store says Prater Way construction cut its profits by two-thirds",
   "condensed": """**Oasis Discounts**, a bin-style discount store near Prater Way and McCarran Boulevard, told News 4 that its profits are down about **65 percent** this year, which owner **Alesha Aleman** blames on the **Prater Way Rehabilitation Project**. She says other nearby owners report the same. The store started an extra 50 percent off on December 11, running through the end of the month.

The **$9.3 million**, fuel-tax-funded RTC project began in June: repaving, better sidewalks and crosswalks, buffered bike lanes and a reduced number of travel lanes. It was expected to finish this fall; the RTC now plans to wrap up by **the end of December**. Final paving closed westbound Prater between Fourth Street and Pyramid Way on December 2.

The 65 percent is the owner's estimate, not audited figures. If you've been avoiding Prater, the end is close, and a few shops along it could use the visit.""",
   "full": [],
   "sources": ["News 4 / Fox Reno, 'Sparks discount store struggles to survive after months of Prater Way construction,' Dec 2026, via search summary", "KOLO, July 1, 2026; Hyperlocal Loop on Dec 2 closure; Wise Voter, Dec 14, 2026, via search summaries"]},

  {"id": "classrooms", "label": "Reported · This Is Reno, News 4; data disputed",
   "headline": "Teachers and parents say classrooms are getting harder. The district's data says reported violence is down 47 percent. Both can be true",
   "condensed": """At a recent Washoe County School District board meeting, parents and teachers pressed trustees about violence, disruption and burnout, This Is Reno reported Tuesday. Parent and school nurse **Larissa Viner** said two veteran substitutes told her they'd quit this year because of student behavior.

Earlier coverage by News 4 laid out the puzzle: state discipline data shows a **47 percent drop in reported violence**, while teachers say daily disruptions are hurting learning. The teachers' union calls the gap "reporting fatigue" and wants tougher accountability and smaller classes. District area superintendent **Mike Paul** said changes in reported incidents "don't always reflect changes in actual behavior," and described an approach aimed at the causes of disruption, not only discipline.""",
   "full": [
    ("How a statistic can fall while the thing it measures rises", """Every engineer has seen this one. If a measurement depends on people filling out a form, the number tracks how often they fill out the form. If teachers believe reports lead nowhere, they stop writing them, and the count drops. State law has also changed how districts respond to and record behavior, according to This Is Reno, which breaks the comparison with earlier years. So the 47 percent figure doesn't settle anything by itself. It's the start of a question: what would we have to measure, independent of the form, to know? Teacher and substitute turnout, absence rates and anonymous surveys are the usual candidates, and they're harder to game in either direction."""),
   ],
   "sources": ["This Is Reno, 'Teachers, parents sound alarm over classroom safety, student behavior and staff burnout,' Dec 15, 2026, via search summary", "News 4 / Fox Reno, 'Washoe educators push for accountability as classroom disruptions hit learning,' late Nov 2026, via search summary"]},
 ]}
