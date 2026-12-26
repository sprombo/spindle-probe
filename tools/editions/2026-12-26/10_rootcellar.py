# The Root Cellar, Sat Dec 26, 2026: sanitation without water; portable generators.

def buckets(w=820, h=290):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for x, t, fill in ((60, "PEE", 60), (330, "POO", 95)):
        out.append('<polygon points="%d,70 %d,70 %d,230 %d,230" fill="#fff" stroke="#000" stroke-width="4"/>' % (x, x + 170, x + 150, x + 20))
        out.append('<text x="%d" y="120" font-size="28" font-weight="bold" text-anchor="middle">%s</text>' % (x + 85, t))
        out.append('<ellipse cx="%d" cy="70" rx="85" ry="13" fill="#eee" stroke="#000" stroke-width="4"/>' % (x + 85))
    out.append('<path d="M75 185 h140 l-6 42 h-128 z" fill="#bbb"/>')
    out.append('<path d="M339 145 h152 l-10 82 h-132 z" fill="#ccc"/>')
    for i in range(26):
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="2"/>' % (352 + (i * 37) % 124, 152 + (i * 23) % 70, 360 + (i * 37) % 124, 156 + (i * 23) % 70))
    out.append('<text x="145" y="258" font-size="17" text-anchor="middle">a little water in the bottom;</text><text x="145" y="279" font-size="17" text-anchor="middle">empty it every day</text>')
    out.append('<text x="415" y="258" font-size="17" text-anchor="middle">bag inside; a cup of sawdust</text><text x="415" y="279" font-size="17" text-anchor="middle">on top, every single time</text>')
    out.append('<rect x="620" y="110" width="150" height="120" fill="#fff" stroke="#000" stroke-width="3"/><text x="695" y="150" font-size="18" text-anchor="middle">sawdust,</text><text x="695" y="174" font-size="18" text-anchor="middle">shavings or</text><text x="695" y="198" font-size="18" text-anchor="middle">shredded paper</text><text x="695" y="258" font-size="17" text-anchor="middle">and soap, close by</text>')
    out.append('</svg>')
    return "".join(out)

def backfeed(w=820, h=330):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<text x="20" y="28" font-size="20" font-weight="bold">Never: plugged into a wall outlet</text>')
    for x, wd, t in ((20, 130, "generator"), (220, 130, "house wiring"), (420, 130, "transformer")):
        out.append('<rect x="%d" y="50" width="%d" height="60" fill="%s" stroke="#000" stroke-width="3"/><text x="%d" y="86" font-size="18" text-anchor="middle">%s</text>' % (x, wd, "#ddd" if t == "generator" else "#fff", x + wd / 2, t))
    for x in (152, 352):
        out.append('<path d="M%d 80 h62 m-13 -8 l13 8 l-13 8" fill="none" stroke="#000" stroke-width="3"/>' % x)
    out.append('<path d="M552 80 h62 m-13 -8 l13 8 l-13 8" fill="none" stroke="#000" stroke-width="7"/>')
    out.append('<text x="626" y="72" font-size="18">7,000 volts or so</text><text x="626" y="96" font-size="18">on a line somebody</text><text x="626" y="120" font-size="18">thinks is dead</text>')
    out.append('<line x1="20" y1="150" x2="800" y2="150" stroke="#777" stroke-width="2"/>')
    out.append('<text x="20" y="184" font-size="20" font-weight="bold">Fine: cords, or a transfer switch</text>')
    out.append('<rect x="20" y="205" width="130" height="60" fill="#ddd" stroke="#000" stroke-width="3"/><text x="85" y="241" font-size="18" text-anchor="middle">generator</text>')
    out.append('<path d="M152 235 h118 m-13 -8 l13 8 l-13 8" fill="none" stroke="#000" stroke-width="3"/><text x="210" y="224" font-size="16" text-anchor="middle">heavy cord</text>')
    out.append('<rect x="272" y="205" width="150" height="60" fill="#fff" stroke="#000" stroke-width="3"/><text x="347" y="241" font-size="18" text-anchor="middle">refrigerator</text>')
    out.append('<text x="450" y="224" font-size="17">A transfer switch joins the house</text><text x="450" y="247" font-size="17">to the street or the generator,</text><text x="450" y="270" font-size="17">and can&#8217;t join it to both.</text>')
    out.append('<text x="20" y="312" font-size="18">Either way: outdoors, 20 feet or more from the house, exhaust pointing away.</text></svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Two things nobody puts in the brochure. One's what to do when the toilet won't flush. The other is how to run a generator without hurting the man on the pole.",
 "stories": [
  {"id": "bucket", "label": "How-to · Portland's Regional Disaster Preparedness Organization, Oregon State Extension, City of Wilsonville, via search summaries; numbers by staff",
   "headline": "When the toilet won't flush: two buckets, some sawdust, and the subject everyone skips",
   "condensed": """Much of Kyiv woke up this morning without water. People think first of **drinking**. By noon they think of the other thing.

**First, check whether you're really stuck.** If the water's off but the **sewer's all right**, your toilet still works. Pour a bucket of water into the **bowl**, quickly, about a gallon and a half. It'll flush by itself. Bathwater, melted snow, pond water, anything will do. **Stop** if you've been told the sewer's damaged, or if it's draining slowly or coming up somewhere else.

**If the sewer's out too,** the emergency planners in **Portland, Oregon**, have the best answer I know: **two buckets**.

- Get two five- or six-gallon buckets and a seat that snaps on. Label them **PEE** and **POO**. No, really. Label them.
- **Pee bucket:** a little water in the bottom. Empty it daily, thinned with water where you can, onto soil or lawn, well away from any well or stream.
- **Poo bucket:** line it with a stout bag. Afterward, **cover it completely** with sawdust, wood shavings, shredded paper or peat moss. Every time.
- When it's **half full**, tie the bag, put it in a second one, and store it away from food, water, pets and flies until the authorities say where it goes.
- **Wash your hands.** This is the one that saves lives.""",

   "art": [(buckets(), "Keep them apart and neither is much trouble. Staff drawing after the Portland design.")],
   "full": [
    ("Why two? The chemistry of a bad smell", """Everybody's first idea is one bucket. Anybody who's tried it never does it again.

Urine by itself is mostly water and salt, with some **urea**. It has almost no smell when it's fresh, and it carries few germs from a healthy person. Feces by themselves dry out and settle down if you cover them. **Together** they're a small factory. Bacteria in the one hold an enzyme that breaks up the urea in the other, and it gives off **ammonia**. The wet keeps everything from drying. There's no air in it, so it rots instead of composting.

Now look at quantities. A grown person makes perhaps a **quart and a half** of urine a day and only about a **quarter to a third of a pound** of the other. So nearly all the volume is the harmless part, and it can go on the lawn. For a family of four that's about a gallon and a half a day you don't have to store. What's left fits in a bag."""),
    ("What the sawdust is for", """It does three jobs. It soaks up **moisture**. It lets a little **air** in. And it's a lid. A fly that can't land can't take off again and walk on your sandwich.

It should be dry and fine. Shavings sold for pet bedding are perfect, and a big compressed bale costs little and keeps for years in the garage. Avoid sawdust from treated lumber. In a pinch, shred the newspaper. Not this one, it's on a screen."""),
    ("The arithmetic of handwashing", """After a big disaster in a place without working drains, it's often **diarrhea** that does the second round of killing. It takes only a few germs for some of those bugs, and there are millions on a hand that looks clean.

You don't need a running tap. Hang a jug with a small hole near the bottom, plugged by a golf tee. Pull the tee and you get a thin stream that'll wash two hands in about a **cup** of water. Put soap on a string beside it. Rub for twenty seconds, for it's the **rubbing** that lifts things off, and rinse. Hand gel is all right for a clean-looking hand, but it does poorly against some of the stomach bugs. Soap wins.

Put it right **next to the bucket**. If it's in another room it won't get used at three in the morning."""),
    ("What to put away this week", """Two buckets with lids, one snap-on seat, a box of heavy bags, a bale of shavings, a bar of soap, toilet paper, a jug with a golf tee, and a marker. It all nests into the two buckets. You'll never be glad you bought it until the one day you're very glad indeed."""),
   ],
   "watch": "Rules differ on where the bags may finally go. Ask the health department and don't bury them near water.",
   "sources": ["Regional Disaster Preparedness Organization (Portland), Emergency Toilet Guidebook; Oregon State University Extension EM 9334; City of Wilsonville, 'Two-Bucket Toilet Solution'; via search summaries", "Bucket-flushing, daily quantities, urea chemistry and handwashing: general public-health background (staff)"]},

  {"id": "generator", "label": "How-to · CPSC guidance and Minnesota Power, via search summaries; sizing arithmetic by staff",
   "headline": "How to size a generator, and the one cord you must never make",
   "condensed": """There's a big storm being talked about for next week, so here's what to know **before** you're standing in the store.

**The three rules that matter more than the machine:**

- **Outdoors, at least 20 feet from the house**, with the exhaust pointing away. Not in the garage with the door up. Tests found that even 15 feet wasn't always enough.
- **Never plug it into a wall outlet.** A cord with prongs on both ends is sold for that, and the safety commission calls the practice reckless and dangerous. It can kill a **line worker** down the street.
- **Let it cool before you refuel.** Gasoline on a hot muffler is a fire.

**How big?** Add up what you'll run at once, then find the biggest **motor** on the list and leave room for it to **start**. A motor starting up can draw several times what it uses when running.

**A refrigerator** runs on something like 100 to 200 watts and may want 600 to 1,200 for a moment. **A gas furnace's blower** takes about 400 to 800, and more to start. **A few lights and phone chargers** hardly count. Those are ballpark figures, so read the plate on the back of yours.

**For many homes** about **2,000 watts** will hold the fridge, a lamp and the phones. Add the furnace and you'll want more like **3,000 to 4,000**.""",
   "art": [(backfeed(), "The top one works, which is exactly what's wrong with it. Staff drawing.")],
   "full": [
    ("How your house can kill a man a mile away", """The gray can on the pole outside is a **transformer**. It takes about 7,000 volts from the street and turns it into 240 for you. It has no idea which way it's meant to run. Feed 240 into the house side and it'll put **7,000** on the street side.

So you plug your generator into the dryer outlet, and the lights come on, and you're pleased. If the main breaker's closed, you've also just lit up the line. The crew two streets over has been told it's dead.

People say, "I'll just remember to turn off the main." Most of them would. The trouble is the night it's your nephew, in the dark, in a hurry, with the neighbors calling. A **transfer switch** is a mechanical arrangement that can't be in both positions. You don't have to be careful with it. That's worth paying an electrician for."""),
    ("What the altitude takes", """An engine burns fuel by weight of **air**, and up here there's less of it. The usual rule is that a small engine loses about **3.5 percent** of its power for each thousand feet. Sparks is at about 4,400. So take off some **15 percent**.

A generator stamped 3,500 watts is good for about **3,000** in your driveway. It'll run rich and smoky too, unless it's fuel-injected or you've had the high-altitude jet put in. Buy for the number you'll get and not for the one on the box."""),
    ("Why a thin cord cooks a compressor", """Copper has resistance, and a long, thin cord has a good deal of it. A 100-foot cord means **200 feet** of wire, out and back.

In the common orange kind, **16 gauge**, that's about 0.8 ohms. Pull 12 amps and you lose nearly **10 volts** along the way. That's a nuisance. But for the half second when a refrigerator motor's starting it may want 30 amps, and then you lose about **24**. The motor's getting 96 volts where it wants 120. It groans, it doesn't come up to speed, it draws still more, and it gets hot.

Use **12 gauge**, and as short as you can. At 12 amps the same run loses under **4 volts**. The low number's the thick one. I don't know who thought of that either."""),
    ("Fuel, and the quiet hours", """A gallon of gasoline holds about 33 kilowatt-hours of heat. A small generator turns perhaps **15 to 20 percent** of it into electricity. So count on **5 or 6 kilowatt-hours a gallon** when it's well loaded, and much less when it's idling to feed one lamp.

A fridge needs one or two a **day**. So don't run the thing around the clock. Run it an hour or two in the morning and again in the evening, chill the fridge hard, charge everything, heat the house, then shut it off and let the cold keep itself. You'll use a quarter of the gas. The neighbors will still be speaking to you, too.

Start it once a **month**, with a load on it, and run the carburetor dry afterward. Most generators that won't start in a storm were killed by last year's gasoline."""),
   ],
   "watch": "A battery-powered carbon monoxide alarm, inside, near where people sleep. Put one in before you put gas in.",
   "sources": ["CPSC guidance and NIST finding as reported by Consumer Reports, SlashGear and Minnesota Power, via search summaries", "Appliance watts are rough typical ranges (staff); check nameplates", "Wire: 16 AWG about 4.0 ohms per 1,000 ft, 12 AWG about 1.6; 3.5 percent per 1,000 ft derating; gasoline about 33 kWh a gallon: standard references. Arithmetic by staff"]},
 ]}
