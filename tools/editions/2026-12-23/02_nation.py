# Nation and World, Wed Dec 23, 2026. Written from web-search summaries of wire
# and newspaper reports (news sites are not reachable directly from this run).

def truce_clock(w=820, h=170):
    """When the Christmas truce starts, in three time zones."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, (city, t, d) in enumerate((("Moscow", "12:01 a.m.", "Thursday"), ("Kyiv", "11:01 p.m.", "Wednesday"), ("Sparks", "1:01 p.m.", "Wednesday (today)"))):
        x = 20 + i * 265
        out.append('<rect x="%d" y="14" width="250" height="136" fill="%s" stroke="#000" stroke-width="3"/>' % (x, "#fff" if i == 2 else "#eee"))
        out.append('<text x="%d" y="48" font-size="20" text-anchor="middle">%s</text>' % (x + 125, city))
        out.append('<text x="%d" y="94" font-size="34" font-weight="bold" text-anchor="middle">%s</text>' % (x + 125, t))
        out.append('<text x="%d" y="130" font-size="18" font-style="italic" text-anchor="middle">%s</text>' % (x + 125, d))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Nation and World", "writer": "Hollis Wirestone",
 "intro": "A truce begins this afternoon, after a night that made it harder to believe in. A meeting in Florida ends without a war. And a rocket came home in both halves.",
 "stories": [
  {"id": "truce", "label": "Reported · AP, Meduza, Reuters and AFP counts via search summaries; toll still changing",
   "headline": "Russian missiles hit Kyiv hours before the Christmas truce. It's due to start at 1:01 this afternoon, our time",
   "condensed": """**What happened:** ballistic missiles struck **Kyiv** and other Ukrainian cities overnight and this morning. In the capital, Ukraine's national police count **two dead and 20 injured**, including an 8-year-old. Apartment blocks, private homes, a school and a preschool were hit. Mayor Vitali Klitschko says power, heat and water are disrupted on the city's **left bank** and in other districts.

**The national toll is uncertain.** AP counted at least **nine** dead in Kyiv and Zaporizhzhia, AFP at least **10**, and Reuters at least **14**, including Dnipropetrovsk and this morning's strikes. They cover different places and hours, and the Ukrainian government hadn't issued a single figure.

**What each side says:** Russia's defense ministry says it aimed at Ukraine's **military industry**. President Zelenskyy called the attack **"utterly asinine evil."**

**The truce:** the US-mediated Christmas ceasefire is due to begin at **12:01 a.m. Thursday, Moscow time**. As of this writing it hasn't started, and I found no report that either side has pulled out.""",
   "art": [(truce_clock(), "The same minute in three places. Kyiv is one hour behind Moscow in winter; Pacific Standard Time is eleven behind. Staff drawing.")],
   "full": [
    ("How to watch the first day", """Yesterday I wrote that both sides often fight hardest just before a pause. Last night was a grim example. It doesn't tell you whether the truce will hold, but it does tell you what it will be up against.

Expect accusations within hours. Almost every ceasefire has early violations, some deliberate, some from a unit that didn't get the word. Three signs matter more than any single shot. **Do the big weapons stop?** A long-range missile is fired on orders from the top, so its absence means something. **Do repair crews go out?** Kyiv's left bank needs heat, and crews won't climb poles if they think they'll be shot at. And **does the prisoner exchange go ahead?** Another stage, of about 700 people, is planned before the year ends."""),
    ("Why heat is the target that lasts", """Much of Kyiv is heated from central plants that send hot water through buried pipes to whole districts. It's efficient, and it's fragile. If the pumps stop in freezing weather, crews may have to **drain** the pipes and radiators to keep them from bursting, and refilling a building is slow work even after the power is back. That's why an outage of hours can become days without heat. A quiet week would let them catch up, which may be the truce's most concrete gift."""),
   ],
   "watch": "The first six hours after 1:01 p.m. Pacific, and whether long-range strikes stop.",
   "sources": ["AP via US News and ClickOnDetroit, 'Russian missile barrages kill civilians in Ukrainian cities on eve of Christmas ceasefire,' Dec 23, 2026, via search summaries", "Meduza and Yahoo on the Kyiv toll and outages, Dec 23, 2026, via search summaries", "Storm Media comparison of AP, AFP and Reuters counts, via search summary", "District heating background and time conversion: staff"]},

  {"id": "iran", "label": "Reported · Axios, Al Jazeera, Washington Post, JPost, i24 via search summaries; some claims unverified",
   "headline": "Trump says he has 'no immediate plan' to strike Iran. Meanwhile someone is killing people on the edges of the war",
   "condensed": """**The meeting:** after talks with Israeli Prime Minister **Gadi Eisenkot** at Mar-a-Lago on Tuesday, President Trump said he had **no immediate plan** for new strikes on Iran. He also said Iran had "better behave" and that the US would decide what to do if Tehran doesn't "virtually surrender." He has said before that he'll decide in **January**.

**What they agreed:** Eisenkot announced a **joint strategic team** to coordinate on Iran. He said both men see Iran's **chemical** and other non-conventional weapons as a threat to be dealt with. That's a different emphasis from the nuclear program, and new to these pages.

**The killings:** Axios, citing three sources, says a scientist killed by a car explosion west of Tehran had led **Iran's chemical weapons project**. Separately, a drone strike in southern Iraq killed **three Iranians**, whom regional officials call Revolutionary Guards, and a militia commander. Iran blames the US for the strike. **No one has claimed either.**

**Iran's answer:** its security chief, **Mohsen Rezaei**, promised **"painful revenge,"** without saying where. Iranian state media say four tankers were burning near the Strait of Hormuz. I found no independent confirmation of that.""",
   "full": [
    ("The space between war and peace", """Officially nothing new began on Tuesday. That's worth a small amount of relief: the two men who could order a large air campaign met, and neither announced one.

What's left is what analysts call a shadow war: deniable killings, ships hit by nobody in particular, a blockade that stops short of battle. It's cheaper than open war and has its own danger. Each side must guess who did what, and a guess made in anger can start something neither had planned. Rezaei's statement named no target. He may not have chosen one, or he may be telling us that he has."""),
    ("What I'd be careful with", """A single outlet reports that Iran struck a US missile battery at an air base in **Kuwait**. That would be a serious escalation, and I found it in only one place this morning, so I'm noting it and not building on it. The chemical weapons claim also deserves care. It comes from unnamed sources, at a moment when it's useful to the people who'd know. That doesn't make it false. It means the evidence matters, and we haven't been shown it."""),
   ],
   "watch": "Any Iranian action over the holiday; who is named to the joint team; oil prices.",
   "sources": ["Axios, 'Trump says no immediate plan for Iran strikes after meeting Eisenkot,' Dec 23, 2026, via search summary", "Al Jazeera, Washington Post, JNS and JPost, Dec 22-23, 2026, via search summaries", "Reuters, i24NEWS, Just the News and Azernews on the killings and Rezaei, via search summaries", "Iranian state media tanker claims, via Palestine Chronicle and New Arab search summaries; unconfirmed"]},

  {"id": "starship", "label": "Confirmed · Space.com, Gizmodo, The Next Web, SpaceX via search summaries; HN",
   "headline": "They caught the ship. For the first time, an entire orbital rocket came home in one piece, or rather two",
   "condensed": """**What happened:** at about **11:45 a.m. our time** on Tuesday, the launch tower at Starbase, Texas, closed its arms around **Ship 43**, back from **14 orbits** and about **22.5 hours** in space. The same site had caught the booster on Monday. No one had ever recovered **both** stages of an orbital rocket from one flight.

**The job it did:** released all **24** Starlink satellites. So this was a working trip that also came home.

**How it held up:** SpaceX says **two** heat shield tiles were missing, out of nearly **19,000**. That's the company's own count. On Monday, one of the booster's three center engines failed to relight for the landing burn, and the flight computer made up for it.

**What's next:** Elon Musk says both vehicles are in good shape and **will fly again**, with no date given. The first Starship launch from **Florida** is reported for early 2027.

**What it isn't yet:** rapid reuse. That will be shown the day one of these flies a second time, and more clearly the day nobody bothers to report it.""",
   "full": [
    ("Why the second half was the hard half", """Boosters have been coming home since December 2015. A booster turns back early, at a fraction of orbital speed. The upper stage goes all the way, so it has to shed roughly **25 times** as much energy per pound as something moving a fifth as fast. (Staff arithmetic: energy goes with the square of speed.) It does it with a heat shield it has to carry both ways.

For sixty years the usual answer was to throw that stage away. The Space Shuttle brought its orbiter back, but it dropped its big orange tank on every flight, and its solid boosters were fished out of the ocean and rebuilt."""),
    ("What it could mean for cost, honestly", """The top comment threads on Hacker News did the sum everyone does: the methane and oxygen for a full launch cost something like **a million dollars**, so if the hardware came back ready to go, the price per pound could fall enormously. As a floor, that's right.

But fuel is rarely what makes a machine expensive to run. One commenter offered the airliner as a guide, saying fuel there is some **20 to 30 percent** of a ticket. The Shuttle was reusable too, and each orbiter needed months of work between flights. So the number to wait for is **hours of labor between landing and launch.** SpaceX hasn't published one.

Still, allow yourself a moment. An engineer who'd worked on Mercury and Apollo, one reader recalled, was asked in 2016 what he thought of rockets landing. He got a faraway look and said it was amazing. He died in 2024. He'd have liked Tuesday."""),
   ],
   "watch": "Which vehicle flies again first, and how long it takes.",
   "sources": ["Space.com live coverage, Gizmodo, The Next Web and Teslarati, Dec 21-22, 2026, via search summaries", "Tile count: SpaceX's Dan Huot, via search summary", "Hacker News item 51012156 and comments, read directly; fuel cost and airline share are commenters' figures", "Energy comparison: staff arithmetic"]},

  {"id": "eastwood", "label": "Obituary · Washington Post, NPR, NBC News, Rolling Stone via search summaries",
   "headline": "Clint Eastwood, 1930-2026. He spent the first half of his career building a legend and the second half questioning it",
   "condensed": """**Clint Eastwood** died Tuesday at his ranch in **Carmel, California**, of natural causes, a spokesperson said. He was **96**. He acted in more than **70** films and directed more than **40**.

He came up through television, on *Rawhide*, and became famous as the nearly silent stranger in Sergio Leone's Westerns, shot cheaply in Spain in the 1960s. Then came *Dirty Harry*, and a public argument about violence and the law that never quite ended. He served a term as mayor of Carmel in the 1980s.

The film to watch this week is *Unforgiven* (1992), which won him Oscars for best picture and best director. He plays an old killer who's asked to do it once more. It takes everything the earlier films made look easy and shows what it costs. He won both awards again for *Million Dollar Baby* (2004).

He was known for working fast: few takes, small crews, finished early. Actors said he'd often begin a scene with a quiet word instead of shouting "Action." The story he told was that on *Rawhide*, the shouting used to spook the horses.""",
   "full": [],
   "sources": ["Washington Post, NPR, NBC News and Rolling Stone obituaries, Dec 22, 2026, via search summaries", "Career facts (Rawhide, Leone, the mayoralty, Academy Awards): established record", "The horses: Eastwood's own often-told story, as recalled on Hacker News item 51017091"]},

  {"id": "nation-briefs", "label": "In brief · via search summaries",
   "headline": "In brief: two mine accidents in India, and a chip bill without a signature",
   "condensed": """**India, two mines:** at the **Chinakuri** colliery in West Bengal, where an explosion on December 13 has killed **42** workers, crews still haven't reached **19** others, and officials call the chance of survival remote. No one has been recovered since December 18. In neighboring Jharkhand, an exploding **electrical cable** filled the **Moonidih** mine near Dhanbad with smoke; **26** miners were treated and I found no reported deaths. One agency said some workers were still being searched for, and others didn't repeat it.

**Chip controls:** asked whether he'll sign the export bill that passed the House 331-0, President Trump said **"we'll see."** Ada has the rest in The Machine Age.

**The lands bill:** Northern Nevada's public lands act is also still unsigned, as far as I can find. Marigold explains the clock in Home Front.""",
   "full": [],
   "sources": ["The Statesman, ANI, NDTV and others on Moonidih and Chinakuri, Dec 23, 2026, via search summaries", "ABC News and CNBC on the chip bill, Dec 22, 2026, via search summaries"]},
 ]}
