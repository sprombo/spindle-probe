TIMELINE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 200" width="780" height="200" font-family="Georgia,serif">
<rect width="780" height="200" fill="#fff"/>
<line x1="40" y1="100" x2="740" y2="100" stroke="#000" stroke-width="3"/>
%s
</svg>"""
_events = [(1799, "Washington dies"), (1819, "Alabama"), (1900, "Planck: quanta"), (1911, "Amundsen: Pole"), (1962, "Mariner 2: Venus"), (1972, "Last Moon walk")]
def _tl():
    out = []
    for i, (yr, label) in enumerate(_events):
        x = 40 + (yr - 1790) * 700.0 / (1980 - 1790)
        up = i % 2 == 0
        out.append('<circle cx="%.1f" cy="100" r="8" fill="#000"/>' % x)
        out.append('<line x1="%.1f" y1="100" x2="%.1f" y2="%d" stroke="#000" stroke-width="1.5"/>' % (x, x, 55 if up else 145))
        out.append('<text x="%.1f" y="%d" font-size="17" text-anchor="middle" font-weight="bold">%d</text>' % (x, 40 if up else 168, yr))
        out.append('<text x="%.1f" y="%d" font-size="16" text-anchor="middle">%s</text>' % (x, 22 if up else 188, label))
    return TIMELINE % "".join(out)

SECTION = {
 "name": "This Day in History: December 14", "writer": "Professor Dusty Footnote",
 "stories": [
  {"id": "dec14", "label": "History",
   "headline": "December 14: the day quantum physics was born, a pole was reached, and the last astronaut left the Moon",
   "condensed": """**1799:** George Washington dies at Mount Vernon. **1819:** Alabama becomes the 22nd state. **1900:** Max Planck presents the idea that energy comes in discrete packets, the seed of quantum mechanics. **1911:** Roald Amundsen's party reaches the South Pole, five weeks ahead of Robert Falcon Scott's. **1962:** NASA's Mariner 2 flies past Venus, the first spacecraft to succeed at another planet. **1972:** Gene Cernan climbs the ladder of the lunar module, the last person to leave the Moon so far.""",
   "art": [(_tl(), "December 14 across two centuries. The staff's timeline.")],
   "full": [
    ("1900: Planck's act of desperation", """In the late 1800s, physics had a problem nobody could solve: the color of hot things. Heat a piece of iron and it glows red, then orange, then white. Physicists could measure exactly how much light of each color a hot object gives off, but the best theory of the day predicted something absurd: that a hot object should pour out unlimited energy at high frequencies, toward the ultraviolet. Later physicists named this the ultraviolet catastrophe.

Max Planck, a careful and conservative German physicist, found a formula that matched the measurements perfectly. Then he had to explain why it worked. The only way he could derive it was to assume that the vibrating sources of light could only give off energy in fixed chunks, each chunk's size proportional to its frequency. The constant of proportionality is now called Planck's constant, h. He presented this to the German Physical Society in Berlin on December 14, 1900.

Planck himself later called it "an act of desperation." He hoped the chunks were a mathematical trick that would go away. They didn't. Five years later Einstein used the same idea to explain the photoelectric effect, and the quantum revolution followed. Every transistor in the device you're reading this on works because of what Planck reluctantly proposed that winter."""),
    ("1911: Amundsen at the Pole", """The Norwegian Roald Amundsen and four companions reached the South Pole on December 14, 1911. His approach was ruthlessly practical: skis, dogs, furs learned from Arctic peoples, and supply depots laid with obsessive care. The British party led by Robert Falcon Scott, relying more on man-hauling and ponies, reached the Pole on January 17, 1912, found Amundsen's tent, and died on the return journey.

Engineers sometimes tell the story as a lesson in choosing the right tools and testing them before the stakes are high. Amundsen had spent years learning polar travel from people who already knew how to do it. Scott's expedition was braver than it was prepared."""),
    ("1962: Mariner 2", """On December 14, 1962, NASA's Mariner 2 passed Venus at a distance of roughly 21,000 miles, becoming the first spacecraft to return data from another planet. Its sister ship, Mariner 1, had been destroyed shortly after launch that July because of a guidance problem often blamed on a missing symbol in its software. Mariner 2's instruments showed Venus's surface was scorchingly hot, ending hopeful speculation about a temperate world under the clouds."""),
    ("1972: Leaving the Moon", """Apollo 17 commander Gene Cernan was the last of twelve men to walk on the Moon. Before climbing back into the lunar module Challenger on December 14, 1972, he said: "We leave as we came and, God willing, as we shall return, with peace and hope for all mankind." Nobody has walked on the Moon in the 54 years since. NASA's Artemis program aims to change that."""),
    ("1799 and 1819", """George Washington died at Mount Vernon on December 14, 1799, of a severe throat infection, after his doctors drained a large amount of his blood, the standard treatment of the day. Twenty years later to the day, Alabama became the 22nd state."""),
   ],
   "sources": ["Standard historical record, written from the staff's knowledge; Mariner 2 distance given as the commonly cited approximate figure"]},
 ]}
