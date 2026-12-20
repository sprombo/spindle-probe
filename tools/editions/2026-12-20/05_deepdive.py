# The Deep Dive, Sun Dec 20, 2026: the Boston Molasses Flood, 1919.
# Written from the long-published record (Puleo, 'Dark Tide', 2003; the Ogden
# auditor's report, 1925; Mayville's 2014 structural analysis; Sharp et al.,
# APS fluid dynamics meeting, 2016). Arithmetic is the staff's, assumptions stated.

def tank_drawing(w=800, h=430):
    """Schematic of the tank: rings of riveted plate, thickest at the bottom, manhole near the base."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    x0, x1, base, top = 150, 470, 380, 60
    rings = 7
    rh = (base - top) / float(rings)
    for i in range(rings):
        y = base - (i + 1) * rh
        sw = 7 - i  # thicker lines for thicker plate at the bottom
        out.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="#eee" stroke="#000" stroke-width="%d"/>' % (x0, y, x1 - x0, rh, max(1, sw)))
        for k in range(12):
            out.append('<circle cx="%.1f" cy="%.1f" r="1.8" fill="#000"/>' % (x0 + 12 + k * (x1 - x0 - 24) / 11.0, y + rh - 4))
    out.append('<path d="M%d %d Q%d %d %d %d" fill="#ccc" stroke="#000" stroke-width="2"/>' % (x0, top, (x0 + x1) / 2, top - 40, x1, top))
    out.append('<ellipse cx="%d" cy="%d" rx="18" ry="14" fill="#fff" stroke="#000" stroke-width="3"/>' % (x0 + 70, base - 22))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="2"/>' % (x0 + 88, base - 26, x0 + 150, base - 26))
    out.append('<rect x="%d" y="%d" width="74" height="22" fill="#fff"/><text x="%d" y="%d" font-size="15">manhole</text>' % (x0 + 152, base - 40, x0 + 156, base - 23))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/>' % (x0 - 20, base, x1 + 20, base))
    # dimension lines
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/><text x="%d" y="%d" font-size="16" text-anchor="middle">about 90 ft across</text>' % (x0, base + 22, x1, base + 22, (x0 + x1) / 2, base + 42))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/><text x="%d" y="%d" font-size="16" transform="rotate(-90 %d %d)" text-anchor="middle">about 50 ft tall</text>' % (x0 - 30, top, x0 - 30, base, x0 - 40, (top + base) / 2, x0 - 40, (top + base) / 2))
    # labels to the right
    notes = [("Top rings: thinnest plate", top + 20), ("Pressure grows with depth", top + 130), ("Bottom ring: thickest plate,", base - 70), ("most stress, rivet holes,", base - 48), ("and the manhole", base - 26)]
    for t, y in notes:
        out.append('<text x="%d" y="%d" font-size="16">%s</text>' % (x1 + 20, y, t))
    out.append('<polygon points="%d,%d %d,%d %d,%d" fill="#999" stroke="#000"/>' % (x1 + 20, top + 145, x1 + 20, base - 90, x1 + 120, base - 90))
    out.append('</svg>')
    return "".join(out)

def stress_chart(w=800, h=320):
    """Hoop stress at the bottom ring versus plate thickness, staff arithmetic."""
    # sigma = rho g h r / t ; rho 1400 kg/m3, h 14.6 m, r 13.7 m
    rho, g, hh, r = 1400.0, 9.81, 14.6, 13.7
    left, bottom, top, right = 90, h - 50, 20, 30
    ts = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    def sig(t_in): return rho * g * hh * r / (t_in * 0.0254) / 6.895e6  # ksi
    ymax = 40.0
    def X(t): return left + (w - left - right) * (t - 0.45) / 0.6
    def Y(s): return bottom - (bottom - top) * s / ymax
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for s in (0, 10, 20, 30, 40):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#ccc"/><text x="%d" y="%.1f" font-size="15" text-anchor="end">%d ksi</text>' % (left, Y(s), w - right, Y(s), left - 8, Y(s) + 5, s))
    pts = []
    t = 0.45
    while t <= 1.05:
        pts.append("%.1f,%.1f" % (X(t), Y(min(sig(t), ymax))))
        t += 0.01
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="3"/>' % " ".join(pts))
    pts2 = []
    t = 0.45
    while t <= 1.05:
        pts2.append("%.1f,%.1f" % (X(t), Y(min(sig(t) / 0.7, ymax))))
        t += 0.01
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="8 6"/>' % " ".join(pts2))
    out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#000" stroke-dasharray="3 4"/>' % (X(0.687), top, X(0.687), bottom))
    out.append('<text x="%.1f" y="%d" font-size="15">0.687 in. (reported bottom plate)</text>' % (X(0.687) + 6, top + 16))
    for t in ts:
        out.append('<text x="%.1f" y="%d" font-size="15" text-anchor="middle">%.2f</text>' % (X(t), bottom + 20, t))
    out.append('<text x="%d" y="%d" font-size="16" text-anchor="middle">bottom plate thickness, inches</text>' % ((left + w - right) / 2, h - 8))
    out.append('<text x="%d" y="%.1f" font-size="15">solid plate</text>' % (w - right - 110, Y(sig(1.0)) + 22))
    out.append('<text x="%d" y="%.1f" font-size="15">through a riveted seam</text>' % (w - right - 210, Y(sig(1.0) / 0.7) - 16))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "Today's long read is about a tank that leaked so badly the neighbors filled buckets from it, and the man who painted it brown. A storm Sunday is a good day for a story about what pressure does to steel.",
 "stories": [
  {"id": "molasses", "label": "History · Deep Dive · From the published record",
   "headline": "The Great Molasses Flood: a 50-foot tank, a treasurer who couldn't read a blueprint, and a wave of syrup through Boston",
   "condensed": """**What happened:** a little after **12:30 p.m. on January 15, 1919**, a steel tank holding about **2.3 million gallons of molasses** burst on Commercial Street in Boston's North End. A wave reported at up to **25 feet high**, moving about **35 mph**, flattened buildings, knocked a firehouse off its foundation and bent the girders of the elevated railway. **Twenty-one people died** and about **150 were hurt.**

**Why it happened:** the tank, built in 1915 for the Purity Distilling Company, a subsidiary of **United States Industrial Alcohol**, was put up in a hurry under the supervision of the company's **treasurer, Arthur Jell**, who had no engineering training. It was **never properly tested with water.** It leaked from the start. The company's answer was to **paint it brown.**

**The twist:** the company spent years insisting **anarchists had bombed it.** A court-appointed auditor heard testimony for about three years and rejected the bomb theory. A century later, engineers found the steel itself was **too thin and too brittle** for the job, and fluid physicists explained why so many people who survived the wave died anyway: the **cold.**""",
   "art": [(tank_drawing(), "The tank, schematically: seven rings of riveted steel plate, thicker toward the bottom, with a manhole in the lowest ring. Dimensions are the commonly reported ones (about 50 feet tall, 90 feet across). Staff drawing, not to scale."),
           (stress_chart(), "The squeeze on the bottom ring. Hoop stress from a full tank of molasses, versus plate thickness. Solid line: the plate itself. Dashed: through a riveted seam, assuming the joint keeps 70 percent of the plate's strength. Staff arithmetic: density 1.4 times water, 48 feet of molasses, 45-foot radius. Illustrative, not a reconstruction.")],
   "full": [
    ("A warm day in January", """January 15, 1919 was a gift of a day in Boston. Two days earlier the temperature had been in the single digits; now it was in the 40s, and people were out on the waterfront eating lunch in the sun. The war had been over for two months. Commercial Street, along the North End, was a working street: freight sheds, the city's paving department, a firehouse for the fireboats, tenements full of Italian immigrant families, and the Atlantic Avenue elevated railway running overhead on steel girders.

At the edge of it all stood the tank. It was enormous by the standards of the day, about 50 feet high and 90 feet across, a squat cylinder of riveted steel plates. It belonged to the Purity Distilling Company, and it held molasses: thick, black, sweet, shipped up from the Caribbean and destined for a distillery in Cambridge, where it would be fermented into industrial alcohol. Industrial alcohol was a war material. It went into munitions.

A few days earlier, a ship had topped the tank off with a fresh load of molasses, warmer than what was already inside. The tank was close to full.

Shortly after noon, people nearby heard a sound they would later struggle to describe. Some said it was a low rumble. Others said it sounded like a machine gun: the rivets popping out of the seams, one after another. Then the tank opened."""),
    ("The wave", """What came out wasn't a flood in the ordinary sense. Molasses is about 40 percent denser than water, and there were millions of gallons of it, all of it suddenly free and falling. Survivors and later accounts describe a wall of it, reported at up to 25 feet high, moving at something like 35 miles an hour.

The wave hit the freight sheds and the paving department's buildings and flattened them. It hit the firehouse and shoved it off its foundation, trapping firemen inside. A piece of the tank's steel struck the elevated railway and bent its supports; a train had passed moments before. Horses were caught and drowned. Children who had been playing near the tank, some of them collecting molasses that dripped from its seams, were swept away.

Then the wave spread out and slowed, and that's when the second disaster began. People who survived the impact found themselves stuck. The molasses was waist-deep in places, and it held them like glue. Rescuers waded in and got stuck too. Some of the dead were found days later, encased in it. Sailors from a Navy training ship docked nearby were among the first to arrive, along with police and the Red Cross.

Twenty-one people died. About 150 were injured. Firefighters eventually used salt water from fireboats, which cuts molasses, to wash the streets, and accounts say the harbor ran brown for months."""),
    ("The man who built it", """The tank went up in 1915, and the story of how is the core of the case.

United States Industrial Alcohol wanted storage capacity fast. The war in Europe had sent demand for industrial alcohol soaring, and a big tank on the Boston waterfront would let the company buy molasses by the shipload. The project was handed to **Arthur P. Jell**, the company's treasurer. Jell was a finance man. He couldn't read a blueprint, and he later admitted as much under oath. He didn't hire an architect or an engineer to check the design. The steel was ordered from a tank builder, the plans were taken more or less as given, and the main priority was to finish before the first shipment arrived.

That deadline is why the tank was **never properly tested.** The standard test for a storage tank was, and is, simple: fill it with water and watch. Water is cheaper than molasses, and lighter, so a tank that holds water without leaking has a margin of safety. Jell's tank got only a few inches of water before the molasses came. Nobody ever saw it full of anything but the real load.

It leaked right away. The seams wept molasses, and neighbors, many of them poor, came with buckets and pans to collect it. People who worked near the tank later testified that it groaned and rumbled when it was being filled. When the leaks were reported, the company's response was to have the tank **painted brown**, so the streaks wouldn't show.

At least one worker later testified that he reported the leaks and the noises and was brushed off. The tank stayed in service. It was filled and emptied over and over for three years."""),
    ("The bomb", """United States Industrial Alcohol had a ready answer when the lawsuits came: it wasn't the tank, it was **anarchists.**

It was not a crazy defense in 1919. Italian anarchists, followers of Luigi Galleani, were bombing American targets that year, and a tank of war-material molasses in an Italian neighborhood was the sort of target they might choose. The company's lawyers argued that a bomb had been set off at the base of the tank. They brought in expert witnesses. It was, essentially, a claim that the disaster was an act of war, and the company wasn't responsible.

More than a hundred lawsuits were combined into one proceeding, one of the first big cases of its kind in Massachusetts. The court appointed an **auditor**, a retired Army officer named **Hugh W. Ogden**, to hear the evidence. It took years. Ogden heard from hundreds of witnesses, many of them engineers and metallurgists, and the record ran to tens of thousands of pages.

In 1925 he ruled. There was no evidence of a bomb. The tank had failed because it was **too weak for the load**, and the company had been negligent in building and keeping it. United States Industrial Alcohol settled for about **$628,000**, a huge sum then.

The case had another consequence. Massachusetts began requiring that plans for structures like this be prepared by, or signed off by, a qualified engineer or architect, and other states followed. Every stamped drawing you've ever seen on a building permit traces part of its lineage to the treasurer who couldn't read one."""),
    ("What a full tank does to steel", """Here is the engineering in two paragraphs, and the chart above shows the numbers.

A liquid in a tank pushes outward on the walls with a pressure that grows with depth: density times gravity times depth. At the bottom of a nearly full tank of molasses about 48 feet deep, that's on the order of 29 pounds per square inch, the staff's arithmetic, using molasses at about 1.4 times the density of water. That doesn't sound like much until you multiply by the size of the tank. The wall has to hold that pressure all the way around a circle 90 feet across, and the stress in the steel, called **hoop stress**, is the pressure times the radius divided by the wall thickness.

For a bottom plate a bit under 0.7 inches thick, which is the figure reported for the tank's lowest ring, that works out to roughly **23,000 pounds per square inch** in solid plate. Riveted seams are weaker than solid plate because the rivet holes remove metal; assume the joint keeps 70 percent of the plate's strength and the stress at the seam is over **30,000 psi.** For the ordinary mild steel of 1915, that's close to the point where it starts to yield. A careful designer of the day would have wanted to stay well below that. These are the staff's rough figures with stated assumptions, not a reconstruction. But they show why the tank lived so close to the edge: it was holding its load, just barely, every time it was full."""),
    ("A century later: the steel, the manhole and the cold", """For most of the 20th century, the molasses flood was a piece of Boston folklore, the subject of jokes that on hot days the North End still smells sweet. Then two groups of scientists took a fresh look.

In 2014, structural engineer **Ronald Mayville** went back to the original drawings and records and recalculated the tank. He concluded the steel plates were **thinner than they should have been** for the load, even by the standards of 1915, and that the steel itself was low in **manganese**, which makes steel more brittle, especially in the cold. He traced the failure to the area around a **manhole** in the bottom ring: a hole cut into the most heavily stressed plate in the tank, surrounded by rivets, exactly where a crack would most easily start. A brittle steel, a big stress concentration, a wall near its limit, and three years of fill-and-drain cycles to grow a crack: that's a complete explanation, no bomb required.

In 2016, a team of fluid physicists including **Nicole Sharp** and colleagues at Harvard studied the wave itself. Molasses gets dramatically thicker as it cools. On that warm January afternoon, the molasses came out of the tank warm and runny, which is why it moved so fast. As it spread out over the cold street in the winter air, it cooled and thickened. People who survived the impact were then trapped in a fluid that was stiffening around them. Rescuers couldn't pull them free. That's why the death toll was so high for a "flood" that was, by the evening, only a few feet deep.

And the warm day had one more role. The temperature had jumped sharply in two days, and the fresh, warmer molasses added just before the failure may have made things worse. Researchers have suggested the warm-up raised the pressure inside or added thermal stress, though nobody can prove which straw broke it."""),
    ("Brittle steel and cold days", """The low manganese finding deserves its own paragraph, because it connects the molasses tank to a whole family of 20th-century failures.

Ordinary carbon steel has a split personality. At room temperature it's **ductile**: overload it and it stretches, bends and tears slowly, giving warning. Below a certain temperature, it turns **brittle**: a crack runs through it at hundreds of meters a second, with almost no stretching. The temperature where it switches is called the ductile-to-brittle transition, and it depends heavily on the steel's chemistry. Manganese, in the right ratio to sulfur and carbon, pushes the transition lower, keeping the steel tough in the cold. Steel short of manganese can turn brittle at temperatures you'd meet on a winter day in Boston.

Engineers would learn this lesson again, the hard way, with the **Liberty ships** of World War II, some of which cracked in half in cold water, and earlier still with the steel of the **Titanic**, whose plates and rivets have been studied for the same weakness. The test that reveals the problem, the **Charpy impact test**, swings a pendulum into a notched bar of steel and measures how much energy it absorbs as it breaks, at different temperatures. Charpy published it in 1901. Nobody ran it on the molasses tank's steel. It wouldn't have been required."""),
    ("What a water test proves", """It's worth being precise about what the skipped test would have shown, because it's the crux of the case.

A **hydrostatic proof test** fills a vessel with water and watches it. Water was the right test liquid for two reasons. First, it's cheap and harmless if the tank leaks or fails. Second, molasses is about 1.4 times as dense as water, so a tank full of water carries only about **70 percent of the stress** a tank full of molasses does. Passing the water test wouldn't have proved the tank could hold molasses. But **failing** it, or leaking badly during it, would have been an unmistakable warning before anyone loaded the real product.

Modern codes for storage tanks handle this the other way around: they design for the actual liquid's density, then test with water, and they require weld or rivet inspection, material certificates and calculations stamped by an engineer. Every one of those steps would have caught something in 1915. None was done, because none was required, and because the treasurer had a ship arriving."""),
    ("What it teaches", """Engineers like the molasses flood because it's a clean lesson with a sticky surface. Strip away the strangeness and it's the same story as most failures in this section: a schedule beat a test.

The proof test with water was the single cheapest thing that could have saved it. It would have shown the leaks before the molasses went in. It might have shown the tank couldn't hold a full load at all. Arthur Jell skipped it to make a delivery date. When the tank leaked, the warning was treated as a cosmetic problem and painted over. And when it failed, the company's first move was to blame someone else.

Every one of those choices has modern versions. Software ships without its integration tests to make a launch date. A warning light is put on a longer list. A failure is blamed on an attacker before the investigation starts. The molasses flood just makes the lesson easy to remember: when the thing you built starts leaking, don't change the color of the paint."""),
   ],
   "sources": ["Stephen Puleo, Dark Tide: The Great Boston Molasses Flood of 1919 (Beacon Press, 2003)", "Report of the Auditor, Hugh W. Ogden, in the consolidated molasses cases, Massachusetts Superior Court (1925), as described in Puleo and later accounts", "Ronald Mayville, structural analysis of the Purity Distilling tank (2014), as reported by Smithsonian, Boston Globe and others", "N. Sharp et al., 'The Great Molasses Flood,' American Physical Society Division of Fluid Dynamics meeting (2016), and coverage in The New York Times and Science News", "Hoop-stress and pressure figures are the staff's own arithmetic from textbook relations, with assumptions stated in the text and chart caption"]},
 ]}
