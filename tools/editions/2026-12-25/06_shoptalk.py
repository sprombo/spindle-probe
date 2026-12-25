# Shop Talk, Fri Dec 25, 2026: river flow and the canceled crossing; tilt-up walls.

def ferry(w=820, h=300):
    """Drift crossing a river at two current speeds."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="20" y="50" width="780" height="190" fill="#e4e4e4"/><line x1="20" y1="50" x2="800" y2="50" stroke="#000" stroke-width="3"/><line x1="20" y1="240" x2="800" y2="240" stroke="#000" stroke-width="3"/>')
    sc = 190.0 / 900.0  # px per foot
    x0 = 80
    for drift, dash, lab in ((1090, "", "at the safe limit: about 1,100 ft downstream"), (1570, "10,6", "at 2.5 times the flow: about 1,600 ft")):
        x1 = x0 + drift * sc
        out.append('<line x1="%d" y1="240" x2="%.1f" y2="50" stroke="#000" stroke-width="3" stroke-dasharray="%s"/>' % (x0, x1, dash or "none"))
    out.append('<circle cx="%d" cy="240" r="8" fill="#000"/><text x="%d" y="268" font-size="18">start</text>' % (x0, x0 - 18))
    out.append('<text x="60" y="38" font-size="17">solid: at the safe limit, about 1,100 ft downstream. Dashed: 2.5 times the flow, about 1,600 ft</text>')
    out.append('<line x1="560" y1="150" x2="730" y2="150" stroke="#000" stroke-width="4"/><polygon points="730,141 752,150 730,159" fill="#000"/><text x="650" y="136" font-size="18" text-anchor="middle">current</text>')
    out.append('<text x="410" y="288" font-size="16" font-style="italic" text-anchor="middle">River 900 ft wide, boat pushing straight across at 2 mph. To scale.</text></svg>')
    return "".join(out)

def panel(w=820, h=300):
    """Free-standing panel: wind vs weight; and braced."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="20" y1="250" x2="800" y2="250" stroke="#000" stroke-width="3"/>')
    for x in (210, 560):
        out.append('<rect x="%d" y="50" width="10" height="200" fill="#999" stroke="#000" stroke-width="2"/>' % x)
        for y in (80, 120, 160, 200):
            out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="2"/><polygon points="%d,%d %d,%d %d,%d" fill="#000"/>' % (x - 90, y, x - 18, y, x - 18, y - 6, x - 4, y, x - 18, y + 6))
    out.append('<line x1="570" y1="110" x2="690" y2="250" stroke="#000" stroke-width="6"/><circle cx="570" cy="110" r="6" fill="#000"/><circle cx="690" cy="250" r="7" fill="#000"/>')
    out.append('<text x="215" y="34" font-size="19" text-anchor="middle">standing free</text><text x="600" y="34" font-size="19" text-anchor="middle">braced</text>')
    out.append('<text x="236" y="150" font-size="17">23 tons of concrete,</text><text x="236" y="172" font-size="17">balanced on a six-inch foot</text>')
    out.append('<text x="215" y="280" font-size="17" text-anchor="middle">tips at about 24 mph</text><text x="630" y="280" font-size="17" text-anchor="middle">the brace works with a long arm</text></svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Two pieces of arithmetic, each about something heavy that looks as if it ought to stay put.",
 "stories": [
  {"id": "delaware", "label": "Explainer · Rivers, tied to the canceled crossing",
   "headline": "Washington crossed the Delaware 250 years ago tonight. This afternoon it can't be done. Here's what 'two and a half times the flow' does to a boat",
   "condensed": """**The news:** for the **250th anniversary** of the crossing, volunteers were to row replicas of Washington's **Durham boats** over the Delaware this afternoon. After Thursday's storm, forecasters expected the river to run at about **2.5 times** the boats' safe limit. One report gives the forecast as above **60,000 cubic feet a second**. Trenton had its wettest December day on record, **2.78 inches**. The boats are staying ashore. The speeches and music go on.

**The question:** two and a half times the water sounds like two and a half times as fast. It isn't. A river has two ways of carrying more. It gets **deeper**, and it gets **quicker**, and it mostly chooses deeper.

**The rough answer:** at 2.5 times the flow the current is about **44 percent faster** and the river about **73 percent deeper**. The push of the water on anything trying to hold still rises by the **square** of the speed, so it **doubles.**

**And he did it with ice.** On the other hand, he had men who did it for a living.""",
   "art": [(ferry(), "How far you're carried while you row. Staff estimate with the assumptions given in the text.")],
   "full": [
    ("Where 44 percent comes from", """Water running down a slope is pulled along by gravity and held back by rubbing on the bed. In a wide river the deep water gets a better deal: more weight is being pulled along for the same amount of bottom to rub on. An Irish engineer named **Robert Manning** boiled down a pile of measurements in 1889 into a rule that's still used every day. Speed goes as the **two-thirds power** of the depth.

Flow is speed times depth times width. If the banks are steep and the width hardly changes, flow goes as depth to the **five-thirds**. Turn it inside out: depth goes as flow to the three-fifths, and speed as flow to the two-fifths. Two and a half to the two-fifths is **1.44**. That's all there is to it.

So for a real river in flood, the thing that ought to scare you isn't quite the thing you'd guess. It isn't racing. It's **deep**, it's cold, and it's full of trees."""),
    ("Rowing across a moving floor", """Suppose the river's 900 feet wide, and the crew can push the boat at **2 miles an hour**, straight for the other side. It takes about **five minutes**. All that time the whole river is sliding sideways, and it takes the boat with it.

At 60,000 cubic feet a second, with a depth of about 13 feet, the current averages around **5 feet a second**, or 3.5 mph. In five minutes that's about **1,600 feet**. At the boats' safe limit it's more like **1,100**. (Staff estimates with an assumed width and depth.) Notice that rowing harder doesn't reduce the current at all. It only shortens the time you're exposed to it.

Now the landing. You need a place to put in, and you've got to arrive at it, not 500 feet past it, sideways, at a jogging pace, against a bank with a tree in it. **That's** where people get hurt. Crossing a river is easy. It's stopping that's the trouble."""),
    ("So how did he manage?", """The Durham boat was a **freight** boat, made to carry iron and grain down this same river. It was 40 to 60 feet long, 8 wide, and flat on the bottom. Empty, it floated in about **five inches** of water. It could carry 15 tons or more. It wasn't pretty. It was exactly right.

The men at the poles were fishermen and sailors from Marblehead, Massachusetts, under **John Glover**, and local ferrymen who knew the bottom by feel. They took over about **2,400** soldiers and **18** cannon, with horses, at night, in a storm of sleet. Two other groups, downstream, tried the same thing that night and **couldn't**. That's how near it was.

And they did it with chunks of river ice coming down. Ice doesn't travel faster than the water, so to a drifting boat most of it's nearly standing still, bumping alongside. The moment you're **tied to the bank** it's a different matter. Then every floe arrives at full speed.

The safety officer who kept the boats ashore today made the right call. It's worth saying, since somebody will call it soft. Washington had an army about to go home when its enlistments ran out within the week. The volunteers have a pageant and families watching. The same river deserves a different answer when the stakes are different. That's not timidity. That's engineering."""),
   ],
   "sources": ["NJDEP event page, Philadelphia Inquirer, Yahoo, Peterson's Breaking News of Trenton, CBS Philadelphia and News USA Today, Dec 24-25, 2026, via search summaries; the 60,000 figure is from one of these and is a forecast", "Durham boat dimensions: Washington Crossing Historic Park and Wikipedia, via search summaries; sources differ on length and draft", "American Battlefield Trust and Mount Vernon on the 2,400 men, 18 guns and two failed crossings, via search summaries", "Manning's rule for a wide channel: standard hydraulics. Drift arithmetic: staff, assuming 900 ft wide, 13 ft deep, 2 mph across"]},

  {"id": "tiltup", "label": "Explainer · Structures, prompted by the Laredo collapse; not a finding about it",
   "headline": "A concrete wall weighing 23 tons can be tipped over by a breeze that wouldn't take your hat. Buildings are most fragile the week before they're finished",
   "condensed": """**Why now:** three men were killed on Wednesday when a warehouse being built near **Laredo** came down. Reports say a crew was setting metal beams across the building when its **concrete walls** gave way. Winds were 25 to 30 mph. Investigators **haven't named a cause**, nor said what was bracing the walls, and nothing here is a guess about it. But it's a good reason to explain a danger that nearly everybody underrates.

**The idea:** most big warehouses are built by pouring the walls **flat on the floor** and tilting them up with a crane. A finished one is very strong. That strength comes from the **roof**. Until the roof is on, each wall is a playing card standing on its edge.

**The number:** take a panel 25 feet square and 6 inches thick. It weighs about **23 tons**. Standing free, it would blow over in a wind of about **24 miles an hour.**

**What holds it up** in the meantime is a couple of slanting steel poles. They're temporary, they're in everybody's way, and taking them out too soon has killed people before.""",
   "art": [(panel(), "Same wall, same wind. Staff drawing; the tipping speed is worked out below.")],
   "full": [
    ("The arithmetic of a playing card", """Weight feels like safety. It would be, if the weight were standing on something wide.

To tip the panel, the wind has to rotate it about its bottom edge. What resists is the weight, acting at the middle of the thickness, **three inches** in from that edge. So: 47,000 pounds times a quarter of a foot is about **11,700 foot-pounds**. That's the whole of its stability.

The wind pushes on 625 square feet, and the push acts halfway up, at 12.5 feet. To make 11,700 foot-pounds with an arm that long, it needs only about **940 pounds** of push. That's a pound and a half on each square foot, about the weight of a bath towel laid on a table. A wind of roughly **24 mph** does it. (Staff arithmetic, using the standard rule for wind pressure and ignoring gusts and any help from the footing.)

Because pressure goes by the **square** of wind speed, 35 mph is twice as bad as 25. And making the wall taller is worse than it looks, since both the area and the arm grow, while the three inches stay three inches."""),
    ("What the roof does", """Once the building's done, a thin steel deck covers the top, welded to the joists and to the walls all round. It doesn't look like much. You could dent it with a hammer.

But try this with a shoebox. Take the lid off and push on a long side. It folds in at once. Put the lid on and push again. The lid is only card, and it's done nothing except hold the top edges **in square**. The wall you're pushing on now leans on the lid, and the lid passes the push to the two end walls, which are being pushed **along** their length. And a wall pushed along its length is about the strongest thing there is.

Engineers call the lid a **diaphragm**. Every wall in the building relies on it, so until the last weld's made, none of them can.

That's why the timing's so treacherous. The day the joists go up, the thing **looks** finished. There are walls, and there's a roof of sorts. The braces are in the way of the forklift. In one case that OSHA wrote up, in North Carolina, braces were missing or had been taken from about **fourteen** panels before the permanent connections were made. One panel, 20 tons of it, fell on three men who were eating lunch in its **shade**."""),
    ("The rule that generalizes", """A structure has to stand up not once but on **every day** of its construction, and each of those days it's a different structure, and nobody drew most of them. The architect drew the last one.

You'll meet this on a small scale. The half-built deck, the garage door with one spring off, the trusses on a shed roof before the sheathing. Of all of them, it's the trusses that catch people. They stand in a row like books with no bookend, and one push sends the lot. So put a **temporary brace** on the first one, down to a stake in the ground. Tie each new one back to the last. Leave them alone till the plywood's nailed. And have lunch somewhere else."""),
   ],
   "sources": ["ENR, NBC News, KSAT, HSE Blog and Fox Weather on Laredo, Dec 23-24, 2026, via search summaries; accounts differ on whether roof or walls went first", "OSHA Safety and Health Information Bulletin 10-15-03 on tilt-up panels, and STRUCTURE magazine (Sept 2014), via search summaries", "Arithmetic (staff): 25 x 25 ft x 0.5 ft at 150 lb per cubic foot is 46,900 lb; pressure in lb/sq ft = 0.00256 x mph squared, shape factor of 1"]},
 ]}
