# This Day in History, Dec 21. From NASA history office (Apollo 8), New York
# World archives and Smithsonian accounts (crossword), and the UK AAIB report
# 2/90 (Pan Am 103).

def trajectory(w=800, h=280):
    """Apollo 8 free-return figure-eight, schematic (not to scale)."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<circle cx="150" cy="140" r="55" fill="#ccc" stroke="#000" stroke-width="2"/>')
    out.append('<text x="150" y="145" font-size="16" text-anchor="middle">Earth</text>')
    out.append('<circle cx="660" cy="140" r="22" fill="#eee" stroke="#000" stroke-width="2"/>')
    out.append('<text x="660" y="190" font-size="15" text-anchor="middle">Moon (10 orbits)</text>')
    out.append('<path d="M205 125 C 380 30, 560 60, 640 120" fill="none" stroke="#000" stroke-width="2.5"/>')
    out.append('<path d="M640 160 C 560 220, 380 250, 205 155" fill="none" stroke="#000" stroke-width="2.5" stroke-dasharray="7,5"/>')
    out.append('<text x="420" y="58" font-size="15" text-anchor="middle">out: Dec 21-24</text>')
    out.append('<text x="420" y="248" font-size="15" text-anchor="middle">home: Dec 25-27 (dashed)</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "This Day in History", "writer": "Professor Dusty Footnote",
 "intro": "December 21: three people leave Earth, a newspaper invents a puzzle, a cartoon learns depth, and a crime is solved from a fragment the size of a fingernail.",
 "stories": [
  {"id": "apollo8", "label": "History · 1968",
   "headline": "1968: Apollo 8 launches, and for the first time people leave Earth's gravity behind",
   "condensed": """**What happened:** on the morning of **December 21, 1968**, **Frank Borman, Jim Lovell and Bill Anders** lifted off from Florida on the first **crewed Saturn V**, a rocket that had flown only twice before, the second time badly. A little under three hours later, after about two orbits of Earth, the third stage relit and sent them toward the Moon: the first humans ever to leave Earth orbit.

**The gamble:** the mission was originally meant to test the lunar module in Earth orbit. The lander wasn't ready, and intelligence suggested the Soviets might try a crewed flight around the Moon. So in August, NASA changed Apollo 8 into a lunar mission, with about four months' notice.

**The trajectory:** a **free return.** If the main engine failed, the Moon's gravity would swing them around and back to Earth on its own. That's the figure-eight in the drawing. They didn't need it: on **December 24** the engine fired behind the Moon, out of radio contact, and they entered lunar orbit. They orbited **ten times**, took the photograph **Earthrise**, read from Genesis on Christmas Eve to one of the largest audiences in television history, and splashed down on **December 27.**""",
   "art": [(trajectory(), "Apollo 8's path, schematic and not to scale: out to the Moon, ten orbits, and home. On a free-return path the Moon's gravity alone would have sent them back if the engine had failed. Staff drawing.")],
   "full": [
    ("The engineering in one sentence", """Every part of Apollo 8 was being used near the edge of its experience: a rocket on its third flight and its first with people, a service engine that had to fire perfectly, twice, on the far side of the Moon where nobody on Earth could hear, and navigation done partly by the crew sighting stars through a sextant. Lovell, the navigator, later commanded Apollo 13, where getting back onto a free-return path was the first step in bringing that crippled ship home."""),
   ],
   "sources": ["NASA History Office, Apollo 8 mission pages and The Apollo 8 Christmas Eve broadcast", "Robert Kurson, Rocket Men (2018)", "Andrew Chaikin, A Man on the Moon (1994)"]},

  {"id": "crossword", "label": "History · 1913",
   "headline": "1913: a Liverpool-born editor fills a page in a New York paper with a 'word-cross,' and the crossword is born",
   "condensed": """**What happened:** on **December 21, 1913**, the Sunday **New York World** ran, in its "Fun" supplement, a diamond-shaped grid of numbered squares with clues, by **Arthur Wynne**, an editor who had emigrated from Liverpool. He called it a **"Word-Cross."** A typesetting slip flipped the name, readers liked "Cross-Word," and it stuck.

**The first clue** most often quoted: **"What bargain hunters enjoy."** (SALES.) Wynne's grid had no black squares; those came later as constructors learned to make grids work.

**Then the craze:** in 1924, a new publishing house, **Simon & Schuster**, made its first book a collection of crosswords. It sold so well that newspapers that had sniffed at puzzles started printing them. The New York Times held out until **1942**, then gave in during the war; an editor there reportedly argued that readers needed something to do during blackouts.""",
   "full": [],
   "sources": ["Smithsonian Magazine and Library of Congress accounts of Arthur Wynne's 1913 puzzle", "Simon & Schuster company history", "The New York Times on its first crossword (Feb 15, 1942)"]},

  {"id": "snowwhite", "label": "History · 1937",
   "headline": "1937: 'Snow White' premieres, and a camera built like a glass bookcase makes cartoons look deep",
   "condensed": """**What happened:** on **December 21, 1937**, Walt Disney's **Snow White and the Seven Dwarfs** premiered at the Carthay Circle Theatre in Los Angeles: the first full-length cel-animated feature from an American studio. Hollywood had called it "Disney's Folly," on the theory that nobody would sit through 80-odd minutes of cartoon. The premiere audience reportedly wept at the end, and the film became one of the biggest hits of its era.

**The engineering:** the studio's big technical bet was the **multiplane camera**, a tall vertical rig that held painted layers of scenery on separate sheets of glass at different distances below a camera pointing straight down. Moving the layers at different speeds, or racking focus through them, gave a sense of depth that flat animation couldn't: when the camera "moved into" a forest, the near trees slid past faster than the far ones, as they do in life. Disney had tested it on a short, **The Old Mill**, earlier in 1937, which won an Academy Award, and the studio later received a technical Academy Award for the camera.

**Why it's here:** it's a lovely example of solving an artistic problem with mechanical engineering: parallax, built from glass, steel and very patient camera operators. Modern animation does it with software layers and virtual cameras, but the idea is the same one.""",
   "full": [],
   "sources": ["Walt Disney Family Museum and Library of Congress National Film Registry notes on Snow White and the multiplane camera", "Academy of Motion Picture Arts and Sciences award records (The Old Mill, 1937)"]},

  {"id": "lockerbie", "label": "History · 1988 · Reported from the official accident report",
   "headline": "1988: Pan Am Flight 103 is destroyed over Lockerbie, and investigators rebuild a jumbo jet from its pieces",
   "condensed": """**What happened:** on the evening of **December 21, 1988**, a bomb exploded in the forward cargo hold of **Pan Am Flight 103**, a Boeing 747 flying from London to New York, at about **31,000 feet** over southern Scotland. All **259** people aboard died, and **11** people in the town of **Lockerbie** were killed by falling wreckage, **270** in all.

**The engineering detective work:** the wreckage fell across hundreds of square miles. Investigators from Britain's **Air Accidents Investigation Branch** collected it and laid out the forward fuselage on a frame in a hangar, piece by piece. The reconstruction showed a blast hole and the pattern of a small explosion in a baggage container, enough to rule out structural failure. The charge, investigators found, was plastic explosive hidden in a **radio-cassette player** inside a suitcase.

**The fragment:** among the debris, searchers found a tiny piece of a **timer circuit board**, which investigators traced to a manufacturer and, through it, to Libyan intelligence. In 2001, a Scottish court sitting in the Netherlands convicted **Abdelbaset al-Megrahi.** The case remains disputed by some victims' relatives and others, and a further prosecution in the United States began decades later.""",
   "full": [
    ("Why the jet came apart so completely", """The bomb itself was small. What made it catastrophic was where it was and what it did next. The blast punched a hole in the fuselage near the front, and at cruise altitude the cabin was pressurized against thin outside air. The pressure difference drove cracks out from the hole along the skin, and within seconds the nose section separated from the rest of the aircraft. The AAIB's report described this sequence, and it changed how investigators and designers think about small explosions in pressurized hulls. It also helped drive the screening and matching of checked baggage that every air traveler now takes for granted."""),
   ],
   "sources": ["UK Air Accidents Investigation Branch, Aircraft Accident Report 2/90 (Boeing 747-121, N739PA, Lockerbie)", "Scottish High Court of Justiciary at Camp Zeist, verdict (2001)", "Contemporary BBC and US Department of Justice accounts"]},
 ]}
