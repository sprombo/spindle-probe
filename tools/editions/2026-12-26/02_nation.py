# Nation and World, Sat Dec 26, 2026. Written from web-search summaries of wire
# and newspaper reports (news sites are not reachable directly from this run).

def caribbean(w=820, h=330):
    """Schematic: Florida, Cuba, where things were reported. Not a chart."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<path d="M150 0 L262 0 Q300 60 292 100 Q282 130 262 122 Q225 90 200 40 Z" fill="#ddd" stroke="#000" stroke-width="2"/>')
    out.append('<path d="M60 215 Q130 165 230 172 Q330 180 420 222 Q520 246 640 262 Q690 272 668 290 Q600 300 520 296 Q500 262 410 252 Q300 212 220 204 Q130 206 78 232 Z" fill="#ddd" stroke="#000" stroke-width="2"/>')
    out.append('<circle cx="284" cy="92" r="6"/><text x="272" y="82" font-size="18" text-anchor="end">Miami</text>')
    out.append('<circle cx="180" cy="180" r="6"/><text x="150" y="158" font-size="18">Havana</text>')
    out.append('<circle cx="618" cy="290" r="6"/><text x="640" y="316" font-size="18" text-anchor="middle">Guantanamo Bay (US base)</text>')
    out.append('<path d="M508 208 h44 l-8 14 h-28 z" fill="#000"/><text x="566" y="196" font-size="18">USS Hershel \'Woody\' Williams,</text><text x="566" y="218" font-size="18">filmed Dec 24</text>')
    out.append('<circle cx="284" cy="92" r="62" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="7,6"/><text x="366" y="112" font-size="18">incoming international flights rerouted</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Nation and World", "writer": "Hollis Wirestone",
 "intro": "A harder page than yesterday's. The truce lasted exactly as long as it was signed for, there's a warship where cruise passengers could film it, and an epidemic has passed a number nobody wanted to print.",
 "stories": [
  {"id": "kyiv", "label": "Reported · NPR, Al Jazeera, Times of Israel, UNN, via search summaries",
   "headline": "The truce ran out at 11:01 p.m. in Kyiv. About an hour later the missiles came, and the water stopped",
   "condensed": """**What happened:** Russia fired **ballistic missiles** at Kyiv roughly an hour after the 48-hour Christmas truce expired. **One person was killed** and more than a dozen were hurt. Counts of the injured run from 11 to 14.

**The water:** Mayor **Vitali Klitschko** said the strikes cut off supply to the whole **left bank** of the city, east of the Dnipro, and to parts of the right. Crews were still at work on it this morning.

**The power:** the utility **DTEK** says it has restored electricity to **265,000 homes**. Part of the left bank was still dark at last report.

**What each side says it was:** Russia's defense ministry says it hit a **combined heat and power plant** that supplied the military. President **Zelenskyy** says the targets were energy, water and transport.

**The rest of the country:** Ukraine's air force counted **73 drones** overnight as well and says it shot down **56**.

**What's left of the plan:** two more 48-hour pauses, **December 30 to January 1** and **January 5 to 7**. I found nothing this morning to say either has been called off.""",
   "full": [
    ("What the clock tells us", """Yesterday I said the nights just after a pause would show whether both sides had been resting or reloading. That took about an hour to answer.

A ballistic missile isn't something you fire because you're cross. It has to be moved, fueled or readied, given a target, and scheduled with the others. An attack at midnight was planned well before supper. So the same discipline that kept the skies quiet for two nights is what set them alight on the stroke of the third. The truce wasn't broken. It was **used up**.

There are two ways to read that. The gloomy one is that the pause was a gap in the timetable and nothing more. The other is that Moscow kept to the letter of a deal, down to the minute, when nobody could've made it. If you were trying to build something longer, you'd want to know that the other fellow keeps the letter. You'd also want to write a **great deal more down**.

I lean toward the gloomy reading for the people of Kyiv tonight, and the useful one for whoever drafts the next page."""),
    ("Why a hit on a power plant empties the taps", """A city's water doesn't flow. It's **pushed**. When the pumps lose electricity the pressure goes, and in a tall building the top floors go first. Kyiv's heat travels as hot water too, from plants just like the one Russia says it struck.

Gus has the engineering of it in Shop Talk today: how much power it takes to lift a city's water, and why turning it back on again is the delicate part."""),
   ],
   "watch": "Whether the December 30 pause goes ahead, and whether anybody adds a page about what happens at minute one after it.",
   "sources": ["NPR, 'Russia hits Kyiv with missiles after Christmas truce ends,' Al Jazeera, Times of Israel, Storm Media, UNN, Dec 26, 2026, via search summaries; casualty counts differ slightly", "One outlet reported Zircon hypersonic missiles; I found no second source and left it out of the story", "The reading of the timing is the writer's analysis"]},

  {"id": "cuba", "label": "Reported · Al Jazeera, France 24, ABC7, Express Tribune, via search summaries; the ship's mission is unknown",
   "headline": "A US warship off Cuba, flights steered away from Miami, and a decision promised in 'the next couple of weeks'",
   "condensed": """**First, what hasn't happened:** as of early this morning the United States **has not announced any strike** on Cuba.

**What has:**

- Passengers on a cruise ship filmed the **USS Hershel "Woody" Williams** off the north coast of eastern Cuba on **December 24**, with helicopters on deck. She's an **expeditionary sea base**, which is a floating platform for helicopters and special operations.
- The **FAA** is sending **international flights** bound for South Florida around the area through **tonight**. It gives the reason as "special operations." The notice doesn't mention Cuba. Airspace between Florida and Cuba isn't closed.
- President **Trump** said on Thursday he'd decide in the **"next couple of weeks"** whether military action is necessary. He also said: "We don't know if they are making weapons or anything, but we'll figure it out."
- US forces have been running landing **drills** in the Caribbean, some of them near the base at **Guantanamo Bay**.

**The other side:** Cuba says it's ready to defend itself and has been holding air raid drills. **China** has urged Washington to stop the threats. **Canada** advises against nonessential travel there, and **Trinidad and Tobago** is pulling its diplomats out.

**Behind it:** a US **oil blockade** that has left the island short of fuel. The White House calls the policy maximum pressure.""",
   "art": [(caribbean(), "Where things were reported. A sketch, not a chart: coastlines and positions are approximate.")],
   "full": [
    ("How to read a warship", """A ship is a sentence, and the reader's half the point. This one is slow, tall and hard to miss. If you wanted to land commandos in secret, you wouldn't park the parking lot in front of a cruise liner. So one fair reading is that she was **meant to be seen**.

The other fair reading is that you can't do the thing without the ship. Pressure and preparation look the same from the beach. They use the same helicopters. That's what makes a week like this dangerous. The people on the island have to prepare for the worst reading, and each side's precautions become the other's evidence.

I don't know which it is, and nobody I read this morning does either. What I can do is separate the solid from the soft. The ship is solid; Reuters is reported to have verified the footage. The rerouting is solid. The **link between them** is a guess. The president's own words are solid, and they're the most important thing here."""),
    ("Who gets to decide?", """The Constitution gives Congress the power to **declare war**, and makes the president commander in chief. Those two sentences have been arguing for more than two centuries.

The **War Powers Resolution** of 1973 tried to settle it. A president who sends forces into hostilities has to tell Congress within **48 hours**. He then has **60 days**, with 30 more to withdraw, unless Congress approves. Presidents of both parties have said the law ties their hands improperly, and mostly filed the reports anyway. Courts have mostly declined to referee.

In practice, then, the clock starts **after** the first shot. A Congress that wants a say beforehand has to take it, by voting. I found no report of a vote scheduled. The new Congress sits from **January 3**, which is inside the president's couple of weeks."""),
   ],
   "watch": "The flight notice, due to end tonight. If it's extended, that's news. If it quietly lapses, that's a little bit of news too.",
   "sources": ["Al Jazeera, 'US warship seen near Cuba after Trump's latest threat: What we know so far,' France 24, ABC7, Express Tribune, Turkiye Today, Army Recognition, USA Herald, Dec 25-26, 2026, via search summaries", "Anadolu Agency morning briefing, Dec 26, 2026, on Cuban and Chinese statements, via search summary", "War Powers Resolution of 1973: from the public record (staff)", "How to read the ship is the writer's opinion"]},

  {"id": "ebola", "label": "Confirmed · Congo health ministry via Reuters, France 24, AP; ECDC, WHO, CDC, via search summaries",
   "headline": "Congo's Ebola outbreak has killed more than 7,000 people. The vaccine we have is for its cousin",
   "condensed": """**The count, published today:** **7,021 deaths** among **13,946 confirmed cases**. Another **3,921** people have recovered. It's the largest outbreak Congo has ever had, and second in the world only to West Africa's of 2014 to 2016.

**The pace:** on December 15 the toll was 6,635. That's **386 more** in eleven days, or about **35 a day**. (Staff arithmetic.)

**It may be worse.** An analysis of **satellite pictures** suggests the official toll is a considerable undercount in two of the hardest-hit areas.

**Why it's so hard to stop:** this is the **Bundibugyo** species of Ebola. The licensed vaccine, **Ervebo**, was made for a different one, called Zaire. Nothing is approved for this kind. **Three trials** of vaccines and treatments are under way. And armed violence is keeping health workers out of places they need to reach.

**The reach:** eight provinces. The WHO reports active spread in **44 of 69** affected health zones.

**For readers here:** the disease spreads through contact with the body fluids of someone who's sick or has died, and not through the air like the flu. I saw nothing suggesting a risk to us.""",
   "full": [
    ("Why one Ebola vaccine doesn't fit another", """"Ebola" is a family. Its members look alike under a microscope, all long looping threads, and they do much the same terrible thing. But the vaccine doesn't learn the thread. It learns the **spikes** on the outside.

Ervebo works by dressing a harmless virus in Zaire's spike. Your immune system studies the costume and remembers. Bundibugyo wears a spike that's related but differs in a good share of its parts, rather as two keys from the same maker have the same handle and different teeth. Some of the antibodies might still stick. Whether enough of them do is just what a trial is for. In August the WHO put out guidance on using Ervebo in outbreaks of this kind, so the question's a live one.

The good news, such as it is, comes from the method. Once you know how to put one spike on a carrier, you can put on another. The hard part isn't inventing it. It's **making it, testing it and getting it down a road** where people are shooting."""),
    ("Counting graves from orbit", """How would you find out, from space, that a count is too low? You look at the **cemeteries**.

A new grave is a small, sharp-edged patch of turned earth. In the best commercial images one pixel covers about 30 centimeters of ground, so a grave is several pixels long. Take pictures of the same field a month apart and count the new rectangles. Then compare that with an ordinary month in an ordinary year.

It isn't exact. Some people are buried at home and some graves aren't new. Not every death in an epidemic is from the epidemic. But the method has a great virtue. It doesn't depend on a clinic being open, or on anyone daring to go there. When it disagrees badly with the paperwork, I'd start by doubting the paperwork."""),
   ],
   "watch": "Results from the three trials, and whether anybody can arrange safe passage for the people running them.",
   "sources": ["France 24, Reuters via LB.ua, ABC (Australia), Washington Post, Arab News, Dec 26, 2026, via search summaries", "ECDC (figures to Dec 22, 2026), WHO outbreak notices, CDC, via search summaries", "Rate: 386 divided by 11 days (staff). Image resolution and the counting method: general background (staff); I haven't read the satellite analysis itself"]},

  {"id": "nation-briefs", "label": "In brief · via search summaries",
   "headline": "In brief: Finland calls in the ambassador, a fire in Brazil, and LeBron beats his old team",
   "condensed": """**Finland** has summoned Russia's ambassador over the object its air force shot down on Wednesday, which it believes was a stray Russian **cruise missile**. We explained yesterday how you find such a thing over a forest. I found no published flight path yet.

**Brazil:** a fire at a home for the elderly has killed at least **14** people. I don't have a cause.

**Chad:** a Boko Haram attack is reported to have killed **56** soldiers.

**Near Riyadh:** Saudi Arabia says it intercepted a **Houthi drone**. Iraq, meanwhile, has promised to deal with its armed factions within **six months**. That's a promise with a date on it, so we'll write it down.

**Bangladesh:** the ousted former prime minister, **Sheikh Hasina**, is reported to be planning a return on Monday. She'd be flying into a good deal of trouble.

**Basketball:** LeBron James's **76ers** beat the **Lakers**, 126 to 104, on Christmas Day. He turns **42** on Wednesday. Some of us get tired carrying the leftovers in from the car.""",
   "full": [],
   "sources": ["Anadolu Agency morning briefing; Euronews and Yahoo bulletins; US News world page (Reuters, AP); dailydigest.com; Dec 26, 2026, via search summaries", "James was born Dec 30, 1984 (public record)"]},
 ]}
