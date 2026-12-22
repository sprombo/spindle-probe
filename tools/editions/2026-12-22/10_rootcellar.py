# The Root Cellar, Tue Dec 22, 2026. Ice safety and sump pumps.

def ice_chart(w=820, h=330):
    rows = [("On foot", 4, 4), ("Snowmobile, ATV", 5, 7), ("Side-by-side ATV", 7, 8), ("Small car", 9, 10), ("Small truck, midsize SUV", 11, 12), ("Medium truck", 13, 13), ("Heavy-duty truck", 16, 17)]
    left = 230
    k = (w - left - 90) / 18.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, (n, a, b) in enumerate(rows):
        y = 8 + i * 45
        out.append('<text x="%d" y="%d" font-size="17" text-anchor="end">%s</text>' % (left - 10, y + 22, n))
        out.append('<rect x="%d" y="%d" width="%.1f" height="30" fill="#ccc" stroke="#000"/>' % (left, y, b * k))
        out.append('<text x="%.1f" y="%d" font-size="17">%s in</text>' % (left + b * k + 8, y + 22, str(a) if a == b else "%d-%d" % (a, b)))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Two pieces on water in the wrong form or the wrong place: ice that won't hold you, and rain in the basement.",
 "stories": [
  {"id": "ice", "label": "Explainer · From Minnesota DNR guidance and cold-water safety research",
   "headline": "Thin ice: how thick is thick enough, and the ten minutes you have if you're wrong",
   "condensed": """**The rule:** at least **4 inches of new, clear ice** to walk on, says Minnesota's Department of Natural Resources. The same agency says no ice is ever completely safe. The chart has the numbers for machines.

**Clear means clear.** White or cloudy ice has air in it, and the usual advice is to **double** the thickness. Gray ice has water in it: stay off. Ice that thawed and refroze, which is what northern Illinois will have on Thursday, is the least trustworthy, whatever it measures.

**If you go in, remember 1-10-1:**
- **1 minute** to get your breathing under control. Cold water makes you gasp. Don't thrash; keep your mouth clear and wait. It passes.
- **10 minutes** of useful movement before your hands stop working. This is when you get out.
- **1 hour**, roughly, before the cold makes you unconscious. If you can't get out, stop trying, get your arms up on the ice and hold still.

**Getting out:** turn **back the way you came**, since that ice held you. Put your arms flat on it, **kick your legs up** behind you as if swimming, and slide out on your stomach. Then **roll**, don't stand, until you're well away.

**If it's someone else:** don't walk out to them. Call 911, then **reach** with a pole or ladder or **throw** a rope from shore.""",
   "art": [(ice_chart(), "Minimum thickness of new, clear ice, per Minnesota's Department of Natural Resources as reported by news outlets; versions differ slightly for vehicles. Double it for white ice. Staff drawing.")],
   "full": [
    ("Why ice holds you at all", """Ice doesn't hold you by being strong where you stand. It works like a **plate floating on water.** Your weight bends a wide, shallow dish into it, and the water pushes back over the whole dish. The strength of a plate goes roughly with the **square** of its thickness, so 4 inches holds not twice but about **four times** what 2 inches does. The last inch matters most.

That also explains the odd advice to **lie down.** Your weight hasn't changed, but spread over six feet instead of one boot, it bends the plate less sharply and is less likely to crack it.

Ice on one lake is never one thickness. It's thin over springs and currents, near inlets and docks, around rocks and reeds that soak up sun, and under snow, which is a blanket that keeps the ice from growing. People check at the shore, get a good number and walk out onto a worse one. Check **every 150 feet or so**, with a chisel or a drill."""),
    ("The gasp is the killer", """Most people think of cold water as slow. The research, much of it by the Canadian physiologist **Gordon Giesbrecht**, who has repeatedly climbed into freezing lakes to test his own ideas, says the danger comes earlier and faster.

In the first minute, sudden cold on the skin forces a deep gasp and then rapid breathing you can't control. If your head is under during the gasp, you can drown in seconds, in shallow water, as a strong swimmer. Next, the body pulls blood away from the arms and legs to protect the core. Fingers go first. Within about ten minutes you can't grip, and soon you can't kick.

**Hypothermia is the last thing to arrive**, not the first. Knowing that should calm you: after the first minute, you have **time**. People who think they have two minutes panic and spend them badly."""),
    ("A few dollars of gear", """**Ice picks** on a cord around your neck: two handles with a spike in each, so you can claw your way out of a slick hole. You can make a pair from dowels and nails. **A whistle.** **A life jacket**, worn over or under the coat; it handles the gasp for you. And **a rope in the truck**, 50 feet, with a loop already tied, so that nobody has to walk out after you.

Afterward: get inside, get the wet clothes off, warm the **trunk** first and don't rub the skin. If someone is confused, clumsy or has **stopped shivering**, they need an ambulance and not a hot drink. Saturday's Root Cellar has the full version."""),
   ],
   "sources": ["Minnesota DNR ice thickness guidelines, via CBS Minnesota and KSTP search summaries", "1-10-1 principle (Dr. Gordon Giesbrecht), via the Canadian Safe Boating Council and search summaries", "Floating-plate strength (load varying roughly with thickness squared): Gold's formula, standard ice engineering", "This is general safety information and no substitute for local advice"]},

  {"id": "sump", "label": "Explainer · Household; worked numbers are the staff's",
   "headline": "The five-minute sump pump test, for anyone with heavy rain coming tonight",
   "condensed": """**Who needs this today:** anyone with a basement in the path of the Midwest storm. In Sparks, where many houses sit on crawlspaces, save it for spring.

**The test:**
- **Look in the pit.** Clear out gravel, toys and leaves. Make sure the **float**, the part that rises with the water, can move freely and isn't caught on a cord or against the wall. A stuck float is among the most common failures.
- **Pour in a bucket of water**, about five gallons, until the float lifts. The pump should start, empty the pit and **stop by itself.**
- **Go outside.** Water should be coming out of the discharge pipe, **well away** from the house, and it should be able to run downhill from there. Ten feet is better than three.
- **Listen when it stops.** A gush running back into the pit means the **check valve** has failed, and the pump is lifting the same water over and over.

**The big weakness:** storms that flood basements also cut the power. A **battery backup** pump is the usual fix. If you don't have one, move whatever you'd hate to lose at least a foot off the floor tonight.""",
   "full": [
    ("How much water are we talking about?", """More than people guess. **One inch of rain on 1,000 square feet of roof is about 620 gallons.** (Staff arithmetic: 1,000 square feet times one-twelfth of a foot, times 7.48 gallons per cubic foot.) So a roof with a 1,500-square-foot footprint sheds more than **900 gallons** in a one-inch rain.

If a gutter is clogged or a downspout ends at the foundation, much of that goes straight down beside your basement wall. The cheapest basement waterproofing there is, by a wide margin, is a **clean gutter and a six-foot downspout extension.** Do that before you spend a cent on a pump."""),
    ("Reading a pump's label honestly", """The big number on the box, "4,000 gallons per hour," is measured with the water lifted **zero feet.** Real pumps work against **head**: the height from the pit to the pipe's highest point, plus friction from pipe and elbows. At a typical 10 feet of head, many pumps deliver only about half to two-thirds of the headline number. Somewhere on the side of the box is a small chart. That's the one to read.

Bigger isn't automatically better, either. A pump too large for its pit empties it in seconds, stops, and starts again a minute later. **Starting** is what wears out the motor and the switch."""),
    ("If the water wins", """**Don't step into a flooded basement** if the water could have reached outlets, cords, an appliance or the electrical panel. Water and a live outlet can kill you before you've felt anything wrong. If you can't shut off the power from a dry place, call the utility or an electrician and wait.

Once it's safe, take photographs before you move anything, then start drying. Mold gets going in roughly **24 to 48 hours**, so fans and open windows on day one are worth more than bleach on day five."""),
   ],
   "sources": ["General manufacturer and home-inspection guidance on sump pump testing (staff summary)", "FEMA and EPA guidance on drying within 24 to 48 hours: established advice", "Roof runoff: staff arithmetic", "Forecast: see the Weather Desk"]},
 ]}
