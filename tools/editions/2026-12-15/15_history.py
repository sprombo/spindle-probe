EYEBAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 260" width="780" height="260" font-family="Georgia,serif">
<rect width="780" height="260" fill="#fff"/>
<g stroke="#000" stroke-width="3" fill="#eee">
<rect x="60" y="80" width="300" height="34" rx="17"/><rect x="60" y="130" width="300" height="34" rx="17"/>
<rect x="420" y="80" width="300" height="34" rx="17"/><rect x="420" y="130" width="300" height="34" rx="17"/>
</g>
<circle cx="390" cy="122" r="22" fill="#555" stroke="#000" stroke-width="3"/>
<text x="390" y="195" font-size="15" text-anchor="middle">pin joint</text>
<line x1="346" y1="85" x2="356" y2="110" stroke="#000" stroke-width="3"/>
<text x="250" y="60" font-size="15" text-anchor="middle">a tiny crack at the eye of one bar</text>
<line x1="300" y1="64" x2="345" y2="86" stroke="#000" stroke-width="1.5"/>
<text x="390" y="230" font-size="16" text-anchor="middle">Each link had just two bars. When one cracked, the other could not carry the load alone,</text>
<text x="390" y="252" font-size="16" text-anchor="middle">and with the chain broken there was no second path. Drawn by the staff; simplified.</text>
</svg>"""

SECTION = {
 "name": "This Day in History", "writer": "Professor Dusty Footnote",
 "stories": [
  {"id": "dec15", "label": "History",
   "headline": "December 15: a bridge falls at rush hour, two spacecraft meet, and ten amendments become law",
   "condensed": """**1967:** The **Silver Bridge** between Point Pleasant, West Virginia, and Ohio collapsed into the Ohio River at the evening rush, ten days before Christmas. Forty-six people died. The cause was a crack no deeper than about a tenth of an inch in a single steel bar, and it changed how America inspects its bridges.

**1965:** **Gemini 6A** caught up with **Gemini 7** in orbit and flew within about a foot of it: the first time two crewed spacecraft met in space, a skill without which no one could have landed on the Moon.

**1791:** The **Bill of Rights**, the first ten amendments to the US Constitution, was ratified when Virginia approved it.""",
   "art": [(EYEBAR, "How the Silver Bridge's eyebar chain was built, and why one crack was enough.")],
   "full": [
    ("The Silver Bridge", """The Silver Bridge, named for its aluminum paint, opened in 1928. It was an eyebar-chain suspension bridge: instead of wire cables, its towers held chains made of long steel bars with an eye (a ring-shaped end) at each end, pinned together like a bicycle chain. Each link was a pair of bars.

At about 5 p.m. on December 15, 1967, with traffic backed up across the span, one eyebar cracked through at its eye. Its partner couldn't carry the load alone. With the chain broken on one side, the rest of the structure, which depended on it, came down within about a minute, dropping cars into the icy river.

Investigators found that the crack had started from a tiny flaw and grown slowly through stress corrosion and fatigue, in a place nobody could inspect without taking the joint apart. The bridge also carried far heavier traffic than its 1920s designers had imagined.

Two things changed. Engineers came to call designs like this "fracture critical," meaning a single member's failure brings down the whole structure, and learned to avoid them or watch them very closely. And Congress created the National Bridge Inspection Standards, which since the early 1970s have required regular inspection of public bridges across the country. If you've ever driven past a bridge-inspection truck with its long arm folded under a deck, you've seen the Silver Bridge's legacy. It's also the Therac-25's lesson, in steel: two bars was not two independent paths."""),
    ("Gemini 6A and 7", """Gemini 6A had a rough start. Its original target vehicle exploded on launch in October. On December 12 the rocket's engines ignited and then shut down on the pad; commander Wally Schirra, trusting his instincts and the instruments, chose not to eject, saving the mission. Three days later it flew. Schirra and Tom Stafford chased down Frank Borman and Jim Lovell, two weeks into their marathon flight in Gemini 7, and flew in formation with them for hours.

Rendezvous sounds simple and isn't. To catch a spacecraft ahead of you in the same orbit, you slow down: dropping to a lower orbit makes you go around faster. Speed up, and you rise and fall behind. Getting that backwards-sounding physics right was one of the main jobs of the Gemini program, and Apollo depended on it. Schirra, the joker of the astronaut corps, later radioed that he'd spotted an unidentified object with a man in a red suit, then played "Jingle Bells" on a smuggled harmonica."""),
    ("The Bill of Rights", """James Madison drafted the amendments, largely to win over opponents of the Constitution who feared a strong central government. Congress sent twelve to the states in 1789; ten were ratified by December 15, 1791, when Virginia's approval made three-quarters of the states. One of the two that failed at the time, on congressional pay raises, was finally ratified in 1992 as the 27th Amendment, after a Texas college student wrote a paper about it and began a letter campaign."""),
   ],
   "sources": ["National Transportation Safety Board, Highway Accident Report on the Silver Bridge collapse (1970), as summarized in standard references", "NASA history of Project Gemini, Gemini 6A and 7 missions (public domain), as summarized in standard references", "National Archives, Bill of Rights history"]},
 ]}
SECTION["stories"].append({"id": "venera7", "label": "History · Space",
   "headline": "December 15, 1970: the first spacecraft to talk to us from the surface of another planet",
   "condensed": """Fifty-six years ago today, the Soviet probe **Venera 7** landed on Venus, the first spacecraft to soft-land on another planet and send data back from its surface.

It nearly didn't count. Its parachute appears to have failed partway down, it hit the ground harder than planned, and it probably tipped over. Its signal was so faint that controllers at first thought it had died on impact. Weeks later, reprocessing the recordings, they found it had kept transmitting from the surface for about 20 minutes: a temperature of roughly 475 degrees Celsius and a pressure around 90 times Earth's.""",
   "full": [
    ("Built like a submarine for a furnace", """By 1970 the Soviets had learned, by losing earlier probes, that Venus's atmosphere was far denser and hotter than anyone had guessed. Earlier Veneras were crushed on the way down. Venera 7's lander was built as a thick titanium sphere designed to survive enormous pressure, pre-chilled before entry so it could last a little longer in the heat, like a cooler packed with ice for a desert drive.

Its instruments were simple: mainly temperature and pressure. That was enough. The numbers it sent back, a surface hot enough to melt lead under an atmosphere as heavy as the ocean a kilometer down, made Venus the textbook example of a runaway greenhouse effect. Every later Venus lander, and every model of how a planet's atmosphere can go wrong, starts from that faint 20-minute whisper."""),
   ],
   "sources": ["NASA Space Science Data Coordinated Archive, Venera 7 entry (public domain), as summarized in standard references"]})
