# This Day in History, Dec 17. Written from the Wright brothers' own records
# (Library of Congress, Smithsonian) and the US Air Force's 1969 Blue Book
# announcement. Well-established; no live sources needed.

def flights_chart():
    w, h = 800, 300
    data = [("1 Orville", 120, 12), ("2 Wilbur", 175, 12), ("3 Orville", 200, 15), ("4 Wilbur", 852, 59)]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif"><rect width="%d" height="%d" fill="#fff"/>' % (w, h, w, h, w, h)]
    left = 140
    for i, (lab, ft, sec) in enumerate(data):
        y = 40 + i * 60
        bw = (w - left - 120) * ft / 852.0
        o.append('<text x="%d" y="%d" font-size="18" text-anchor="end">%s</text>' % (left - 10, y + 24, lab))
        o.append('<rect x="%d" y="%d" width="%.1f" height="34" fill="#555"/>' % (left, y, bw))
        o.append('<text x="%.1f" y="%d" font-size="17">%d ft, %d s</text>' % (left + bw + 8, y + 24, ft, sec))
    o.append('<text x="400" y="290" font-size="15" text-anchor="middle" font-style="italic">The four flights of Dec 17, 1903, as recorded by the Wrights. Staff chart.</text>')
    o.append('</svg>')
    return "".join(o)

SECTION = {
 "name": "This Day in History", "writer": "Professor Dusty Footnote",
 "intro": "December 17. Two bicycle makers fly, and sixty-six years later the Air Force stops looking for flying saucers. One is an engineering triumph; the other is an engineering argument that never quite ended.",
 "stories": [
  {"id": "wright", "label": "History · 1903",
   "headline": "1903: twelve seconds at Kitty Hawk, and the wind tunnel that made them possible",
   "condensed": """At about 10:35 a.m. on **December 17, 1903**, on the sand flats at Kill Devil Hills near Kitty Hawk, North Carolina, **Orville Wright** flew the Wright Flyer for **12 seconds and about 120 feet** into a freezing headwind. It was the first sustained, controlled, powered flight of a heavier-than-air machine. The brothers flew three more times that morning, taking turns. On the fourth flight **Wilbur** covered **852 feet in 59 seconds**. Then a gust caught the parked airplane and tumbled it, and it never flew again.

Five local men, mostly from the nearby lifesaving station, watched. One, John T. Daniels, had never used a camera before; Orville set it up on a tripod and asked him to squeeze the bulb if anything happened. He took one of the most famous photographs ever made.

**The technical twist:** the Wrights succeeded where better-funded rivals failed largely because, in 1901, they stopped trusting the published data. Their gliders weren't producing the lift the tables predicted, so they built a **wind tunnel** in their Dayton bicycle shop and measured it themselves.""",
   "art": [(flights_chart(), "Distance and time for each of the four flights on Dec 17, 1903, from the Wright brothers' records.")],
   "full": [
    ("The wind tunnel that rewrote the tables", """In 1900 and 1901, the Wrights flew gliders at Kitty Hawk designed using the best aerodynamic data of the day, much of it from the German glider pioneer Otto Lilienthal, and a long-standing number called Smeaton's coefficient, used to compute lift from air pressure. The gliders produced only about a third of the lift the calculations predicted. Wilbur, discouraged, reportedly said that men would not fly in their lifetimes.

Back in Dayton that autumn, they built a six-foot wooden wind tunnel with a fan driven by the shop's engine, and two ingenious balances, made from bicycle spokes and hacksaw blades, that measured lift and drag on small metal wing models. Over a couple of months they tested some 200 wing shapes. They found that Smeaton's coefficient, in use for more than a century, was wrong; the right value was closer to 0.0033 than the 0.005 everyone had used. They also learned which wing shapes and proportions worked best.

The 1902 glider, built from their own data, flew beautifully. It was the first aircraft with full three-axis control: elevator for pitch, wing warping for roll, and a movable rudder for yaw, linked to the wing warping to keep turns coordinated. That control system, not the engine, was their real invention."""),
    ("The engine and the propellers", """No manufacturer could supply a light enough engine, so their shop mechanic, Charlie Taylor, built one in about six weeks: a four-cylinder, water-cooled engine with an aluminum block, making about 12 horsepower. It was crude but light enough.

The propellers were harder. Nobody had a theory for them. Marine propeller designers worked by trial and error. The Wrights realized a propeller is a wing moving in a spiral, and used their own wing data to design them. Their carved spruce propellers, driven by bicycle-style chains, were remarkably efficient for the time, and later wind-tunnel tests of replicas confirmed it. Two engineers with no university degrees out-designed the professionals because they measured everything and believed only their measurements."""),
    ("The long road after", """The world mostly didn't notice. Newspapers garbled the story, and the brothers were secretive while they pursued patents. Not until Wilbur's public flights in France in 1908 did the aviation world accept that they had done it, and done it years ahead of anyone else. The Smithsonian, which had backed its own secretary Samuel Langley's failed aerodrome, refused for decades to credit the Wrights with the first flight, and Orville sent the original Flyer to a museum in London in protest. It came home to the Smithsonian only in 1948, after Orville's death."""),
   ],
   "sources": ["Library of Congress, Wilbur and Orville Wright Papers, including the Dec 17, 1903 diary entries and telegram", "Smithsonian National Air and Space Museum, 'The Wright Brothers: The Invention of the Aerial Age'", "Tom Crouch, 'The Bishop's Boys' (1989); David McCullough, 'The Wright Brothers' (2015)"]},

  {"id": "bluebook", "label": "History · 1969",
   "headline": "1969: the Air Force closes Project Blue Book, and 701 cases stay unexplained",
   "condensed": """On **December 17, 1969**, the US Air Force announced it was ending **Project Blue Book**, its program to investigate reports of unidentified flying objects, which had run since 1952. Over its life it collected **12,618 reports**. The Air Force said most were explained as aircraft, balloons, stars, planets, meteors and the like, and that **701 remained "unidentified."**

The decision rested on a University of Colorado study led by the physicist **Edward Condon**, released earlier in 1969, which concluded that further study of UFOs was unlikely to advance science. The Air Force stated that no UFO it had investigated had ever threatened national security, shown technology beyond present-day knowledge, or been shown to be extraterrestrial.""",
   "full": [
    ("A skeptical look at the skeptics", """The Condon Report's critics, including some scientists who had worked on it, said its conclusions were written before its research was done. A memo by the project's coordinator, Robert Low, that suggested the study would look objective while expecting to find nothing, was written in 1966 and became public in 1968, and it was widely quoted. The astronomer J. Allen Hynek, Blue Book's own scientific consultant for most of its life, started as a debunker and ended as its most famous critic, arguing that the program had been more about public relations than investigation.

That doesn't mean the 701 unidentified cases were spaceships. "Unidentified" means just that: the data weren't good enough to say what they were. But the fair reading of the history is that the government didn't want to keep looking, for budget reasons and because the subject had become an embarrassment, and then wrote a conclusion that matched. Fifty years later, in 2021 and after, the Pentagon was back in the business of studying what it now calls "unidentified anomalous phenomena," with the same core problem Blue Book never solved: most reports come with too little measurement to resolve.

That's the engineering lesson. A sighting is a single uncalibrated sensor reading. You can't explain it, and you can't rule anything out from it either. The Wrights' rule from the other story applies: measure, or you don't know."""),
   ],
   "sources": ["US Air Force, Project Blue Book fact sheet and Dec 17, 1969 termination announcement (National Archives)", "Scientific Study of Unidentified Flying Objects (the Condon Report), University of Colorado, 1969", "J. Allen Hynek, 'The UFO Experience' (1972)"]},
 ]}
