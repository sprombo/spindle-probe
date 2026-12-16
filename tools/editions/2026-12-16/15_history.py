# This Day in History, Dec 16.

def contact_sketch():
    W, H = 800, 300
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]
    # germanium slab
    o.append('<rect x="250" y="190" width="300" height="50" fill="#bbb" stroke="#000" stroke-width="2"/>')
    o.append('<text x="400" y="222" font-size="17" text-anchor="middle">germanium crystal</text>')
    o.append('<rect x="250" y="240" width="300" height="14" fill="#555"/>')
    o.append('<text x="560" y="252" font-size="15">base contact</text>')
    # plastic wedge
    o.append('<path d="M350 50 L450 50 L405 188 L395 188 Z" fill="#eee" stroke="#000" stroke-width="2"/>')
    o.append('<text x="460" y="80" font-size="15">plastic wedge</text>')
    # gold foil edges
    o.append('<path d="M352 50 L396 186" stroke="#000" stroke-width="4"/>')
    o.append('<path d="M448 50 L404 186" stroke="#000" stroke-width="4"/>')
    o.append('<text x="190" y="120" font-size="15">gold foil, slit</text>')
    o.append('<text x="190" y="138" font-size="15">at the tip with</text>')
    o.append('<text x="190" y="156" font-size="15">a razor blade</text>')
    o.append('<text x="230" y="185" font-size="15" font-weight="bold">emitter</text>')
    o.append('<text x="470" y="180" font-size="15" font-weight="bold">collector</text>')
    o.append('<text x="400" y="285" font-size="15" text-anchor="middle" font-style="italic">two gold contacts a hair\'s width apart, pressed onto the crystal by a spring</text>')
    o.append('</svg>')
    return "".join(o)

SECTION = {
 "name": "This Day in History", "writer": "Professor Dusty Footnote",
 "intro": "December 16 gives us two events 136 years apart, one that shook the middle of the country and one that, quietly, rebuilt the world.",
 "stories": [
  {"id": "transistor", "label": "History · From the published record",
   "headline": "1947: a paper clip, a razor blade, some gold foil, and the first transistor",
   "condensed": """On **December 16, 1947**, at Bell Telephone Laboratories in Murray Hill, New Jersey, the physicists **John Bardeen** and **Walter Brattain** got a lump of germanium to amplify a signal. Their device was hand-made and absurd-looking: a plastic wedge wrapped in gold foil, the foil slit at the tip with a razor to make two contacts a hair's width apart, pressed onto the crystal by a spring made, by legend, from a bent paper clip.

A week later, on December 23, they demonstrated it to Bell Labs managers, amplifying a voice. It was the **point-contact transistor**, the first working solid-state amplifier. Everything with a chip in it, including the device you're reading this on, descends from that afternoon.

The drama came after: their group leader, **William Shockley**, wasn't on the patent, and was furious. Within weeks he invented a better design of his own.""",
   "art": [(contact_sketch(), "The point-contact transistor, simplified. A small current into one gold contact (the emitter) controls a larger current through the other (the collector). Staff drawing, not to scale.")],
   "full": [
    ("Why Bell Labs wanted it", """AT&T's long-distance network ran on vacuum tubes and electromechanical relays. Tubes amplified telephone signals across the continent, but they were hot, fragile, power-hungry and burned out. Relays switched calls, and they wore out and were slow. Bell Labs' research director, Mervin Kelly, had wanted a solid-state replacement since before the war, and in 1945 he set up a semiconductor group under Shockley to find one.

Shockley's first idea, a "field-effect" amplifier that would use an electric field to control current in a semiconductor, didn't work. Bardeen, a quiet theorist, worked out why: electrons trapped at the surface of the crystal shielded the inside from the field. Brattain, an experimentalist who could build anything, started poking at the surface to test the theory. Over a few weeks in November and December 1947, poking turned into amplification."""),
    ("The gold-foil trick", """The physics needed two metal contacts touching the germanium extremely close together, about two thousandths of an inch apart, closer than anyone could position two wires by hand. Brattain's solution was gloriously low-tech: wrap gold foil over the point of a plastic triangle, then cut the foil at the very tip with a razor blade. The two halves of the foil became two contacts separated by the width of the cut. Press the wedge onto the germanium, apply the right voltages, and a small current into one contact changed a much larger current through the other. On December 16, it gave power gain. That's the whole invention: a small signal controlling a big one, in solid matter, with no vacuum and no heater."""),
    ("Shockley's revenge, and Silicon Valley", """Bell's lawyers left Shockley's name off the point-contact patent, because his field-effect idea had prior art and his role in this device was managerial. He took it badly. In a burst of work starting around New Year's 1948, mostly alone in a Chicago hotel room by his own account, he conceived the junction transistor: a sandwich of differently doped semiconductor layers, more robust and far easier to manufacture than the fussy point contact. It's the ancestor of the transistors that made the first cheap radios and computers.

Bell announced the transistor publicly on June 30, 1948. The three men shared the 1956 Nobel Prize in Physics. Bardeen later won a second Nobel, for superconductivity, the only person to win the physics prize twice.

Shockley then left for California to start Shockley Semiconductor Laboratory near Palo Alto in 1956. He was a brilliant physicist and, by every account, an impossible boss. In 1957 eight of his young researchers quit together to start Fairchild Semiconductor. Shockley called them traitors; history calls them the "traitorous eight." Fairchild's people went on to found Intel and dozens of other companies. So the bitterness over a patent in 1948 is, in a real sense, how Silicon Valley got started."""),
   ],
   "sources": ["Riordan and Hoddeson, 'Crystal Fire: The Birth of the Information Age,' 1997", "Bell Labs and AT&T historical archives; Brattain's lab notebook entries, Dec 1947, as reproduced in published histories", "Nobel Prize in Physics 1956 and 1972 records", "Computer History Museum, 'The Silicon Engine' timeline"]},

  {"id": "newmadrid", "label": "History · From the published record",
   "headline": "1811: the night the Mississippi Valley shook, and why a Midwest earthquake is felt so far away",
   "condensed": """At about **2:15 a.m. on December 16, 1811**, a great earthquake struck near the frontier town of **New Madrid**, in what's now the Missouri Bootheel. It was the first of three huge shocks over the next two months, on December 16, January 23 and **February 7, 1812**, plus thousands of aftershocks. The US Geological Survey puts the largest at roughly **magnitude 7 to 7.5 or more**, though estimates have varied a lot.

The land itself rearranged. Riverbanks collapsed, islands vanished, sand and water erupted from the ground in "sand blows," and a stretch of the Mississippi briefly flowed backward on February 7. **Reelfoot Lake** in Tennessee was formed when land subsided and filled with water. Shaking was felt across much of the eastern United States.

The zone is still active. It sits about 150 miles south of St. Louis.""",
   "full": [
    ("Why the Midwest feels earthquakes so far away", """A California earthquake and a central-US earthquake of the same magnitude feel very different at a distance. The USGS has noted that shaking from eastern and central US quakes can be felt over an area roughly ten times larger than a similar quake in the West.

The reason is the rock. The western US is geologically young, hot and broken up by many faults, and seismic waves lose energy quickly as they travel through it. The center of the continent is old, cold, dense crust, more like a single bell than a pile of gravel, and it carries seismic waves efficiently for hundreds of miles. That's why accounts from 1811-12 report shaking in places as far away as the East Coast. It's also why a moderate quake in the New Madrid or Wabash Valley zones is felt in St. Louis, Chicago and beyond."""),
    ("Why a quake there at all", """New Madrid is a puzzle because it's nowhere near a plate boundary. The leading explanation is an old wound: a failed rift, the Reelfoot Rift, where the continent began to pull apart more than 500 million years ago and then stopped. The buried faults left behind are weak spots, and today's slow squeeze of the North American plate concentrates stress on them. Intraplate quakes like these are rare, but because they're rare, buildings in the region were long designed with less seismic margin than California's. The building codes for the area have since been strengthened, especially for schools, hospitals and bridges, and the states in the zone run public earthquake-preparedness programs."""),
    ("What to know if you live near it", """The basics are the same as anywhere: secure heavy furniture and water heaters, know how to shut off gas, and practice "drop, cover and hold on." The specific regional point is about bridges and the river: the Mississippi and Ohio river crossings and the soft, water-soaked soils of the floodplain are where shaking is amplified and the ground can liquefy, as it did in 1811."""),
   ],
   "sources": ["US Geological Survey, 'Summary of 1811-1812 New Madrid Earthquakes Sequence' and New Madrid Seismic Zone materials", "Missouri Department of Natural Resources and Central US Earthquake Consortium public materials", "Penick, 'The New Madrid Earthquakes,' University of Missouri Press, rev. ed. 1981"]},
 ]}
