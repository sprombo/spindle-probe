# The Deep Dive, Sat Dec 26, 2026: the 2004 Indian Ocean tsunami and the
# people who saw the earthquake and couldn't see the wave.

def shoal(w=820, h=350):
    """Wave slows, bunches and grows as the water shallows."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<path d="M20 300 L330 290 L560 210 L700 142 L800 100 L800 310 L20 310 Z" fill="#bbb" stroke="#000" stroke-width="2"/>')
    out.append('<path d="M20 122 Q170 104 330 122 Q400 128 450 114 Q500 96 545 120 Q580 128 610 104 Q632 74 652 112 L716 132" fill="none" stroke="#000" stroke-width="4"/>')
    for x, y1, y2 in ((170, 130, 290), (480, 122, 234), (632, 112, 172)):
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="1.5" stroke-dasharray="4,4"/>' % (x, y1, x, y2))
    for x, y, a, b, c in ((170, 26, "4,000 m deep", "about 710 km/h", "a jetliner"), (440, 26, "200 m deep", "about 160 km/h", "a racing car"), (690, 26, "10 m deep", "about 36 km/h", "a sprinter")):
        out.append('<text x="%d" y="%d" font-size="18" font-weight="bold" text-anchor="middle">%s</text><text x="%d" y="%d" font-size="18" text-anchor="middle">%s</text><text x="%d" y="%d" font-size="16" font-style="italic" text-anchor="middle">%s</text>' % (x, y, a, x, y + 22, b, x, y + 43, c))
    out.append('<text x="410" y="338" font-size="17" font-style="italic" text-anchor="middle">Heights are hugely exaggerated. In deep water the wave is under a meter tall.</text></svg>')
    return "".join(out)

def clock(w=820, h=420):
    """Two columns: what the wave did, what the watchers knew."""
    T = lambda m: 60 + m * 0.72
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<text x="380" y="28" font-size="20" font-weight="bold" text-anchor="end">The wave</text><text x="440" y="28" font-size="20" font-weight="bold">The warning center</text>')
    out.append('<line x1="410" y1="44" x2="410" y2="396" stroke="#000" stroke-width="4"/>')
    L = [(0, "0:00  the seabed breaks"), (42, "within the hour: Aceh is struck"), (120, "about 2 hours: Thailand, Sri Lanka"), (157, "about 2:35: Chennai"), (420, "about 7 hours: Somalia")]
    R = [(15, "0:15  bulletin: magnitude 8.0, no Pacific threat"), (65, "1:05  raised to 8.5"), (190, "3 to 5 hours: they read about"), (221, "the wave in the news"), (290, "over 4 hours: a true figure, 8.9 or 9.0")]
    for m, t in L:
        y = T(m)
        out.append('<circle cx="410" cy="%.1f" r="7" fill="#000"/><text x="394" y="%.1f" font-size="17" text-anchor="end">%s</text>' % (y, y + 6, t))
    for m, t in R:
        y = T(m)
        if m != 221:
            out.append('<circle cx="410" cy="%.1f" r="7" fill="#fff" stroke="#000" stroke-width="3"/>' % y)
        out.append('<text x="428" y="%.1f" font-size="17">%s</text>' % (y + 6, t))
    out.append('</svg>')
    return "".join(out)

def ruler(w=820, h=250):
    """Rupture lengths compared: M8.0 vs 2004."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    s = 0.55
    out.append('<text x="40" y="40" font-size="18">What a magnitude 8.0 usually breaks: very roughly 150 to 200 km</text>')
    out.append('<rect x="40" y="52" width="%.1f" height="30" fill="#777" stroke="#000" stroke-width="2"/>' % (175 * s))
    out.append('<text x="40" y="122" font-size="18">What broke on December 26, 2004: about 1,300 km, for some ten minutes</text>')
    out.append('<rect x="40" y="134" width="%.1f" height="30" fill="#777" stroke="#000" stroke-width="2"/>' % (1300 * s))
    out.append('<path d="M40 176 v10 h%.1f v-10" fill="none" stroke="#000" stroke-width="2"/>' % (240 * s))
    out.append('<text x="40" y="208" font-size="17">the first two minutes or so: all that a quick reading hears</text>')
    out.append('<text x="410" y="240" font-size="16" font-style="italic" text-anchor="middle">To scale by length. The two-minute mark assumes the break ran at about 2 km a second.</text></svg>')
    return "".join(out)

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "Twenty-two years ago today. It's a sad story and I've tried to tell it straight. It's also one of the best examples I know of how an instrument can be working perfectly and be wrong.",
 "stories": [
  {"id": "flyingblind", "label": "Deep Dive · Main facts checked by search; the rest from the standard accounts, as marked in the sources",
   "headline": "Flying Blind: the afternoon two men in Hawaii caught the biggest earthquake in forty years, and called it an eight",
   "condensed": """At one minute to three on Christmas afternoon, 2004, in Hawaii, the ground on the far side of the world began to tear. It was already the 26th there, and just before eight in the morning. The needle at the **Pacific Tsunami Warning Center** near Honolulu picked it up within minutes.

The man on duty was a geophysicist named **Stuart Weinstein**. His colleague **Barry Hirshorn** raced in to join him. They were good at this. In **fifteen minutes** they had a location, a size and a bulletin out to every country on their list.

The size was **8.0**. The bulletin said there was no danger to the Pacific. Both statements were reasonable. The first was wrong by a factor of about **forty-five**.

And there wasn't a single country on their list where the wave was going.

This is the story of how the best earthquake watchers in the world saw the thing happen, did their jobs correctly, and learned what it meant from a **news report**. It has a slow, silent wave in it that a satellite flew straight over. It has a meteorologist who'd said it would come and was called a crackpot, an island saved by a lullaby, and a ten-year-old who'd been paying attention in geography. And it has a second act, seven years later, when the same mistake was made by the people least likely to make it.""",
   "art": [(clock(), "The first seven hours, from the same starting gun. Times are approximate, and accounts of when the center learned of the wave differ. Staff drawing.")],
   "full": [
    ("1. A very slow collision", """Under the sea west of **Sumatra**, the floor of the Indian Ocean slides beneath Asia. It moves at about the speed your fingernails grow. It doesn't slide smoothly. The two plates are **stuck**, and as the lower one creeps on, it drags the edge of the upper one down with it, bending it like a ruler held over the side of a desk.

A ruler can be bent for a long time. This one had been bending for centuries. Nobody living had seen this stretch let go, and there wasn't much written down. The experts knew the fault was there. Farther south it had thrown great earthquakes in the 1800s. But this northern piece, running up past the Nicobar and Andaman Islands, was widely thought to be the lazy end, where the plates mostly scrape **past** one another.

At **7:59 in the morning**, local time, it let go near the northern tip of Sumatra. Then it kept going. The break ran **north**, unzipping the seabed, for something like **1,300 kilometers**. Some later studies say 1,600. That's about as far as from Reno to Denver, and it took about **ten minutes**.

Most earthquakes are over before you've found your shoes. This one lasted as long as a coffee break. All along that line the edge of Asia sprang back up and seaward, and it lifted the ocean on top of it. The water had nowhere to go but out."""),
    ("2. How do you measure something that hasn't finished?", """Now go back to Hawaii. You've got a wiggle on a screen, and you need its size **right away**, because if it's in the Pacific there's a wave coming and people to move.

An earthquake sends out several kinds of waves. The quickest is the **P wave**, a push through the rock, like a shove passed down a line of people. It arrives first and it's sharp. So for a fast answer you use the beginning of the P wave. For a magnitude 7, which is over in well under a minute, that's a wonderful method. You've heard the whole song.

For a very large one it fails, and always in the **same direction**. A bigger earthquake isn't much **louder** than a merely big one. It's **longer**. The rock at any one spot can only break so hard. What makes a nine a nine is that the break goes on and on along the fault. If your measurement listens to the first minute or two, then a break that lasts one minute and a break that lasts ten sound about alike.

Seismologists call it **saturation**. It's what happens when you try to judge the length of a freight train by how hard the first car hits the crossing.

So 8.0 wasn't a blunder. It was a correct reading of the **first part**. Nothing on the screen said that there was more."""),
    ("3. The arithmetic of being off by one", """An 8.0 and a 9.1. It sounds like the difference between a B plus and an A.

The scale is built so that each whole step means about **32 times** the energy. Go up 1.1 steps and it's about **45 times**. (Staff arithmetic: ten to the power of 1.5 times 1.1.)

You can get at it another way, with a pencil. The real measure of an earthquake is how **stiff** the rock is, times the **area** that slipped, times **how far** it slipped. Take a strip 1,300 kilometers long and, say, 150 wide. Let it slip ten meters on average. Use the usual stiffness for deep rock, 40 billion newtons per square meter. Multiply it out and turn it into the magnitude scale, and you get **9.2**. (That's the staff's own estimate with round numbers. The published figures run from 9.0 to 9.3.)

Nobody could've done that sum on the day. It needs the length, and the length was still being written.

An 8.0 at sea **may** raise a dangerous wave close by. It very rarely drowns people on the other side of an ocean. A 9.1 does. So the whole question of whether India was in danger was sitting inside that missing one-point-one."""),
    ("4. The wave nobody could see", """Here's something that surprises people. Out at sea, the deadliest wave in modern history was about **60 centimeters** high. Two feet. A fisherman over deep water would never have noticed it.

We know because of a coincidence. About **two hours** after the earthquake a satellite called **Jason-1**, built to measure the height of the sea, happened to pass directly over the wave as it crossed the Bay of Bengal. It recorded it beautifully. But its data came down in batches and was worked up over **hours**. It was built for studying climate. No one was sitting at the other end waiting. The only eye in the sky saw it, wrote it down, and filed it.

What makes a two-foot wave lethal is how **long** it is. Ordinary waves are wind on the surface, and a few dozen meters down it's calm. In a tsunami the **entire depth of the ocean** is moving, from top to bottom, and from one crest to the next can be a couple of hundred kilometers.

A wave like that obeys a very simple rule. Its speed is the square root of gravity times depth, and nothing else matters. In 4,000 meters of water that's 198 meters a second, about **710 kilometers an hour**. In ten meters of water it's **36**.

So as it comes ashore, the front slows down while the back is still tearing along behind it at highway speed. The wave **bunches up**. All that length turns into height. And it isn't a curling breaker that arrives, hits and drains away. It's the front edge of a hill of water a great many kilometers deep, and it keeps on coming in for **ten or twenty minutes**."""),
    ("5. An hour that nobody could use", """The coast of **Aceh**, in northern Sumatra, had perhaps fifteen minutes to half an hour. No warning center on Earth could have done much for it. The only alarm was the ground itself. In places on that coast the water reached heights of around **thirty meters**. In Indonesia more than **167,000** people died.

But **Thailand** had close to two hours. So did **Sri Lanka**, 1,600 kilometers away, where more than **35,000** were killed. The wave reached **Chennai**, in India, at **9:05** in the morning, over two and a half hours after the fault broke. **Somalia** had about **seven hours**, which is long enough to drive somewhere, and people died there too.

The saddest detail I came across concerns an Indian air base on the island of **Car Nicobar**, almost on top of the fault. By the later account of India's air chief, it managed to get out a radio message: the island was sinking and there was water everywhere. That was at about **7:50**. The wave didn't reach Chennai's beach for another **hour and a quarter**. The message was received. It went up a chain of command. It was a message about an air base in trouble, and nobody on the chain had the job of asking **where the water was going next**."""),
    ("6. In the room", """In Hawaii the numbers were creeping up. About an hour in, with slower waves arriving, the center raised its figure to **8.5**. The second bulletin said there might be a tsunami near the epicenter. It repeated that the Pacific wasn't at risk.

Now they were worried. But worried isn't the same as **knowing**. In the Pacific they'd have checked a tide gauge, or one of a handful of deep-ocean sensors that feel a tsunami pass overhead. In the Indian Ocean they had next to nothing they could read in real time. "In a sense, we were flying blind," Weinstein said later.

And suppose they had known. Whom would they call? They had telephone lists for the Pacific, practiced and up to date, because twenty-six nations had spent forty years building them after earlier disasters. For the Indian Ocean there was nobody. "There were no contact points for people to receive a warning," Hirshorn said, "even if there had been a warning center."

They found out the way everyone else did. Accounts differ on whether it was about three hours in or closer to five. Someone was looking at the news on the internet, and there was a **Reuters** report that a tidal wave had struck **Phuket**.

Then a group at Harvard, using the very slow waves that take hours to go round the planet, put the earthquake at **8.9**. By that time the wave had finished with Asia and was on its way to **Africa**. The center did start calling people then."""),
    ("7. The man who'd been told to stay away", """In Bangkok there was a retired meteorologist who knew exactly what he was looking at.

**Smith Dharmasaroja** had been Thailand's chief forecaster. In **1998**, after a tsunami killed more than a thousand people in Papua New Guinea, he said in public that the west coast of Thailand could be next, and that the country needed a warning system. The hotels wanted to know what he thought he was doing.

On Phuket the authorities put loudspeakers on **pickup trucks** and drove along the beaches telling people that all was well. Mr. Smith was warned not to come to town. He was called a crackpot, a man who frightened off tourists. He left his post under a cloud.

Six years later more than **8,000** people died on that coast. Less than a week after that, the prime minister asked him back and put him in charge of building the thing he'd asked for.

It's a satisfying story, and I'd like to be careful with it. He didn't predict the earthquake. Nobody can. He'd said that a hazard was **real** and unprepared for, which is a much more useful thing to say and a much easier one to ignore. For six years, every single day, the men with the loudspeakers were right."""),
    ("8. The lullaby", """The inhabited island nearest to the break is **Simeulue**, off Sumatra. It had around **78,000** people. The wave would've been on it in minutes. If you were guessing the toll you'd have guessed tens of thousands.

**Seven** people died.

In **1907** a great wave had killed a large part of the island. The survivors gave it a name, **smong**, and they did something cleverer than putting up a monument. They made it into a **story and a song**. Grandmothers sang it to babies. The words are nearly an instruction sheet. If the ground shakes hard, and then the sea draws back, don't stop to look. Run for the hills.

So on that Sunday morning, when the shaking stopped, people shouted one word and walked uphill, and took the buffalo with them.

Consider that as engineering. It cost nothing. It needed no power, no satellite and no telephone list. It worked after **ninety-seven years** in storage, with the original builders all dead. It had no single point of failure, for a copy was kept in every house. I've worked on systems with a budget in the millions that couldn't say as much."""),
    ("9. Two weeks after geography class", """On **Mai Khao** beach in Phuket there was a ten-year-old English girl, **Tilly Smith**, on holiday with her parents. The sea was behaving oddly. It was frothing, "like the top of a beer," as she put it afterward, and it was coming in and not going out.

About two weeks before, her geography teacher had shown the class a film of a tsunami in Hawaii.

She told her mother. Her mother couldn't see anything wrong. Tilly didn't let it go; by all accounts she got quite upset. Her father decided to believe her and spoke to a guard at the hotel, and the beach was **cleared**. She's credited with saving about a **hundred** people. Mai Khao was one of the few beaches on the island where nobody was killed.

She wasn't a genius, and she'd be the first to say so. She had one correct picture in her head and the nerve to make a fuss. In a day that defeated satellites, observatories and an air force, the two things that worked perfectly were a **song** and a **lesson**."""),
    ("10. What got built", """The world was ashamed, and did something about it. The Indian Ocean now has its own warning system, with regional centers in **Australia, India and Indonesia**. It has seismometers, tide gauges and pressure sensors on the seabed that report by satellite. In 2013 Hawaii was able to stop covering that ocean, because somebody else was.

The mathematics improved as well. There's a very long, slow, faint signal called the **W phase**, which travels ahead of the big surface waves and doesn't saturate. The seismologist **Hiroo Kanamori** had described it in the 1990s. After 2004 he and others turned it into a tool. It gives you the size of a giant earthquake in something like **twenty minutes**, and it isn't fooled by length.

It got its test on **April 11, 2012**, when a magnitude **8.6** struck off the same coast. Warnings went out to all of the countries that had heard nothing in 2004. Coasts were evacuated. The slow-wave method showed that this one was different: the plates had slid **sideways** and hadn't lifted the sea. The tsunami was small. The system had cried wolf, found out it wasn't a wolf, and said so, all in one afternoon.

That should be the end of it."""),
    ("11. The same mistake, by the best in the world", """On **March 11, 2011**, a year before that, a fault broke off the northeast of **Japan**.

No country on Earth was better prepared. It had a thousand instruments, sirens on every coast, sea walls, drills in every school. Its meteorological agency got out a warning in **three minutes**. That was a triumph. It was based on a magnitude of **7.9**.

The real figure was about **9.0**.

It was saturation again. They'd listened to the beginning, since that's all there is to listen to after three minutes. A 7.9 gave a forecast of **three meters** of water in some places and **six** in others. There were sea walls that would hold three meters. Some people looked at the number, looked at the wall, and **stayed**. The forecast was raised, and raised again, to ten meters and more. By then the shaking had cut the power in many towns, and they never heard the second number.

Everybody in that agency knew about 2004. They knew what saturation was. But the machine was built to give a **number**, quickly, and it gave one, and it didn't say "at least."

Afterward they changed it. If a very large earthquake looks likely, and there's reason to doubt the quick figure, Japan's first warning now leaves the numbers **out**. It uses a word instead: **huge**."""),
    ("12. What I take from it", """I've spent a lot of my life around gauges, and there are two ways for one to be wrong. It can be broken, and then usually it looks broken. Or it can be **pinned**. The needle has swung over as far as it goes and it's resting against the stop. It isn't lying. It's telling you "this much **or more**." If you don't know where the stop is, you'll read it as an answer.

Hawaii's 8.0 was a needle against the stop. So was Japan's 7.9. The lesson isn't "get a better needle," though they did. It's that whoever designs the gauge has to **mark the stop**, in red, where a tired person will see it at three in the afternoon on Christmas Day.

The rest of it isn't about instruments. They could've had the number right at minute fifteen and it would've changed very little, because there was nobody to ring. A warning is a **chain**. It has a sensor at one end and somebody's legs at the other. In 2004 the world had put its money into the first link. The people who lived were the ones who, by luck or by lullaby, already had the last."""),
   ],
   "watch": "If you're ever on a beach and the ground shakes for more than about twenty seconds, or the sea goes out when it shouldn't, don't wait for a siren. Go up, or go inland, and stay there for hours. The first wave often isn't the largest.",
   "sources": ["Checked by search today: the bulletin times and magnitudes, the Weinstein and Hirshorn quotations and the discovery by news report (CBC, Newsweek, NOAA/ITIC timeline, Fire Engineering, PBS); accounts differ on whether that was about three or five hours in", "Also checked: Jason-1 (NASA/JPL, NOAA); rupture length and duration (NOAA, a 2024 Nature review); deaths (NOAA, France 24 citing EM-DAT); Smith Dharmasaroja (NBC, Wikipedia and others); Simeulue and Tilly Smith (Wikipedia, UN Early Warnings for All); Car Nicobar and Chennai times (secondary accounts, IIT Kanpur study); the 2012 earthquake (USGS and others)", "From the standard accounts, not rechecked today: arrival times in Thailand, Sri Lanka and Somalia, wave heights in Aceh, Tilly Smith's description of the froth, the details of Japan's 2011 warnings and later reforms, and the history of the W phase", "Wave speeds from the shallow-water formula, magnitude arithmetic and the two-minute sketch: staff"]},

  {"id": "shoal", "label": "Drawing and worked example · Staff",
   "headline": "Two pictures that explain most of it: a wave that slows down, and a ruler",
   "condensed": """The first drawing is why a two-foot swell can become a wall. The second is why an honest instrument said eight.

**Try the wave yourself.** Multiply the depth in meters by 9.8 and take the square root. That's the speed in meters per second. Multiply by 3.6 for kilometers an hour. At 4,000 meters you get 713. At 50 meters it's **80**. At 10 it's 36.

**And how much does it grow?** There's a rule of thumb from 1838, by the mill owner's son and mathematician **George Green**: the height goes up as the **fourth root** of the depth ratio. From 4,000 meters to 10 is a factor of 400, and its fourth root is about **4.5**. So 60 centimeters becomes nearly **three meters** before the wave has even met the beach. After that, the shape of the bay takes over, and it can do far worse.""",
   "art": [(shoal(), "Speed depends on depth and on nothing else. Staff drawing."), (ruler(), "The quick method hears the first part of the break. Staff drawing.")],
   "full": [],
   "sources": ["Shallow-water wave speed and Green's law: standard physics; arithmetic by staff with g = 9.8 m/s2", "Typical rupture length for a magnitude 8.0: a rough textbook range (staff)"]},
 ]}
