# The Root Cellar, Thu Dec 24, 2026.

def store_map(w=820, h=430):
    """Temperature vs relative humidity: where common crops keep."""
    L, R, T, B = 90, 790, 30, 360
    X = lambda t: L + (R - L) * (t - 30) / 40.0
    Y = lambda rh: B - (B - T) * (rh - 40) / 60.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#000" stroke-width="2"/>' % (L, T, R - L, B - T))
    for t in range(30, 71, 10):
        out.append('<text x="%.1f" y="%d" font-size="17" text-anchor="middle">%d F</text>' % (X(t), B + 24, t))
    for r in range(40, 101, 20):
        out.append('<text x="%d" y="%.1f" font-size="17" text-anchor="end">%d%%</text>' % (L - 8, Y(r) + 6, r))
    boxes = [(32, 40, 90, 98, "#bbb", "carrots, beets"), (32, 40, 80, 89, "#fff", "apples"), (40.5, 47, 85, 95, "#ddd", "potatoes"),
             (32, 45, 50, 60, "#fff", "onions, garlic"), (50, 57, 50, 70, "#ddd", "squash"), (57.5, 64, 80, 92, "#fff", "sweet potatoes")]
    for a, b, c, d, f, n in boxes:
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="#000" stroke-width="2"/>' % (X(a), Y(d), X(b) - X(a), Y(c) - Y(d), f))
        out.append('<text x="%.1f" y="%.1f" font-size="16" text-anchor="middle">%s</text>' % ((X(a) + X(b)) / 2, (Y(c) + Y(d)) / 2 + 5, n))
    out.append('<text x="%d" y="%d" font-size="17" font-style="italic" text-anchor="middle">Temperature across, humidity up. A heated house is off the bottom right corner.</text>' % ((L + R) / 2, B + 54))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "It's been pointed out that this column has run for eleven days without once discussing a root cellar. Let's fix that. And a word about the fireplace tomorrow morning.",
 "stories": [
  {"id": "cellar", "label": "How-to · Missouri Extension and storage guides via search summaries; standard practice",
   "headline": "The actual root cellar: cold, dark, damp and breathing. How to keep a winter's vegetables alive with no electricity",
   "condensed": """**The idea:** a carrot in the ground isn't dead, and neither is one in a box. It's **alive and idling**, burning its own sugar, breathing out water and carbon dioxide. Storage is the art of slowing it down without killing it.

**Four dials:**

- **Cold.** Roots and apples want **32 to 40 degrees**. Each 18-degree drop roughly halves the rate at which they use themselves up. Below about 30 they freeze and turn to mush.
- **Damp.** Roots want **90 percent** humidity or better, or they go limp.
- **Dark.** Light makes potatoes turn **green**, and with the green comes a toxin.
- **Fresh air.** Stored food makes heat, moisture and **ethylene**, a ripening gas. It has to leave.

**The exception that ruins most cellars:** **onions and garlic want it dry**, 50 to 60 percent, or they mold and sprout. Keep them somewhere else.

**The bad neighbor: apples.** They give off ethylene, which makes potatoes sprout and carrots go bitter. Never store them together, even though they like the same weather.

**No cellar?** An unheated garage, a picnic cooler and a cheap thermometer will do most of it.""",
   "art": [(store_map(), "Where things keep, roughly. The boxes blend several guides that don't agree to the degree. Staff drawing.")],
   "full": [
    ("Why it's a hole in the ground", """Dig down and the seasons fade. Dirt is a poor conductor and a heavy one, so the summer's heat takes months to soak a few feet down, and by the time it arrives, it's winter. Deep enough, perhaps 20 or 30 feet, the ground sits all year near the **average annual temperature** of the air above. In much of the country that's in the 50s.

But the 50s isn't cold enough. So a root cellar isn't only a hole. It's a hole with **two pipes**. One brings outside air in **near the floor**, and the other lets it out **at the ceiling**. Warm air in the cellar rises out of the high pipe and pulls cold air in through the low one. It needs no fan.

Then you run it by hand. In autumn you **open** the vents on cold nights and **shut** them on warm days, and you ratchet the room down, night by night, well below what the ground alone would give. The earth's job is then to hold what you've captured. Here in the high desert, with 30 or 40 degrees between afternoon and night for much of the fall, that works very well. The dry air doesn't help, so people sprinkle the floor. A **dirt or gravel floor** is better than concrete for that reason."""),
    ("The garage version, for this week", """**Potatoes:** a cardboard box or burlap sack, dark, somewhere between about **40 and 50 degrees**. A closed box inside a picnic cooler with the lid cracked will even out the nights. **Not the refrigerator**, if you mean to fry them. In deep cold a potato turns starch to sugar, and the sugar browns too dark and makes more of an unwanted chemical called acrylamide.

**Carrots and beets:** twist off the leafy tops, because leaves keep drinking from the root. Don't wash them. Pack in **barely damp sand** so they don't touch. The sand keeps them from drying out, and keeps one rotten carrot from telling the others.

**Onions:** hang them in a mesh bag, somewhere cool, dry and moving. A pair of old tights with a knot between each onion is ugly and perfect.

**Apples:** alone, in the coldest spot that doesn't freeze.

**On a night that'll go far below freezing:** put a jug of water in with them. As water freezes it gives off heat, a good deal of it: a gallon releases about **1,200 BTU**, roughly what a small space heater makes in **15 minutes**. It'll hold a cooler at 32 for hours. Farmers used to roll whole barrels into the cellar for just this. A potato freezes a couple of degrees below water, so the barrel goes first."""),
    ("The weekly walk", """The old saying about one bad apple is chemistry. A bruised apple makes more ethylene, which ripens its neighbors, which then make more. It's a **chain reaction**, and you can stop it only early.

So once a week, go down and look. Lift, sniff, and take out anything soft. **Eat the worst one first.** People who do it the other way, eating the best and leaving the rest, eat bad potatoes all winter and wonder why.

If a potato is a little green, cut the green away generously. If it's very green, tastes bitter, or has long sprouts and has gone soft, throw it out. Cooking doesn't destroy the toxin."""),
   ],
   "sources": ["University of Missouri Extension MP562 and other storage guides, via search summaries: apples and roots 32-40 F at 80-95 percent, onions and garlic 32-45 F at 50-60 percent, apples kept apart for ethylene", "Potato, squash and sweet potato ranges, cold sweetening and greening: standard extension guidance, from memory", "Heat of freezing: 8.34 lb x 144 BTU = about 1,200 BTU per gallon; a 1,500-watt heater makes about 5,100 BTU an hour. Staff arithmetic", "Halving per 18 F is a rule of thumb"]},

  {"id": "chimney", "label": "How-to · EPA Burn Wise and fire departments, via search summaries; general fire-service advice",
   "headline": "Tomorrow morning, don't burn the wrapping paper. A chimney fire sounds like a freight train, and you built it one log at a time",
   "condensed": """**The scene:** eight o'clock, a knee-deep drift of wrapping paper, and a fire already lit. It's the obvious thing to do. **Don't.**

**Why not:** a wad of thin paper burns **hot, fast and tall**. The flame reaches up into the chimney, and burning scraps go up with it. If the flue is lined with **creosote**, the tarry leftovers of a season's smoke, that's a match held to it. The inks and foils also give off fumes you don't want in the room. Bag it. Plain paper can be recycled; foil and glitter can't.

**What a chimney fire is like:** a loud **roar or rumble**, like a train or a low airplane. Sparks or flames from the top. Sometimes nothing at all, just a hot smell.

**What to do:** get everyone **out**, and call **911**. If you can do it in a second on the way, **close the stove's air supply or the glass doors**, to starve it. **Don't pour water on it.** A red-hot flue that's suddenly cooled can crack and let the fire into the walls.

**The cure is dull:** burn wood that's **dry**, below **20 percent** moisture, and have the chimney looked at **once a year.**""",
   "full": [
    ("Where creosote comes from", """Wood doesn't burn, exactly. Heat it and it gives off **gas**, and the gas burns. In a hot, airy fire nearly all of it does, and what goes up the chimney is mostly water vapor and carbon dioxide.

In a cool or smothered fire, much of the gas goes up **unburned**. When it touches a chimney wall that's cooler than about the boiling point of water or a bit above, it condenses, just as breath does on a window. First it's a brown, flaky soot that a brush will take off. Then more settles on it, bakes, and settles again, and in time you have a black, shiny glaze as hard as a road. That's fuel. It's **the part of last month's firewood that you didn't burn**, stored in the worst place in the house.

So the thing people do to be thrifty, damping the stove down low overnight with a big wet log, is what builds it fastest. **Small, bright fires are safer than big, sleepy ones.** The other half is **wet wood.** A log at 40 percent moisture has to boil away pounds of water before it can burn properly, and all that steam cools the flue on its way up."""),
    ("How to tell if it's dry", """The EPA says at least **6 months** of drying for softwood and **12** for hardwood, split and stacked with the top covered and the **sides open**. Out here the desert air does it faster than that.

Knock two pieces together. Dry wood **rings**; wet wood thuds. Look at the ends for cracks. Pick it up: it should be lighter than you expect. A moisture meter is a cheap tool and settles it. Split a log and test the **fresh inside face**, since the outside always lies."""),
    ("And the ashes", """The other holiday fire starts two days later, in the trash. A bed of ash is a superb insulator. Under it, a coal can stay alive for **days**.

So ashes go in a **metal bucket with a tight metal lid**, and the bucket goes **outside, on dirt or stone, well away from the house and off the deck.** Not in a paper bag. Not in the garage. Not in the plastic bin, however cold they look. If you want to be sure, stir in water until it's soup. Check that your smoke and carbon monoxide alarms work before you light anything, and have a peaceful fire. I plan to."""),
   ],
   "sources": ["EPA Burn Wise on moisture, seasoning times and annual inspection, via search summaries", "Greenfield, Wis., fire department and San Diego-area safety pages on wrapping paper, NPR (2008) and LAist, via search summaries", "Chimney-fire response and ash disposal: widely published fire-service advice, from memory and not confirmed by today's search", "If local fire officials tell you something different, follow them"]},
 ]}
