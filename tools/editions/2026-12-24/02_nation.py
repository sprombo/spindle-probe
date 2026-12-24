# Nation and World, Thu Dec 24, 2026. Written from web-search summaries of wire
# and newspaper reports (news sites are not reachable directly from this run).

def truce_windows(w=820, h=150):
    """Three 48-hour truce windows, Dec 23 to Jan 8."""
    left = 30
    pw = w - 60
    d0, d1 = 23.0, 40.0  # Dec 23 .. Jan 9 (Dec has 31 days; Jan 1 = 32)
    X = lambda d: left + pw * (d - d0) / (d1 - d0)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="%d" y1="80" x2="%d" y2="80" stroke="#000" stroke-width="3"/>' % (left, w - 30))
    for a, b, l1, l2, f in ((23.96, 25.96, "Christmas", "now", "#333"), (30.96, 32.96, "New Year", "Dec 30 - Jan 1", "#bbb"), (36.96, 38.96, "Orthodox Christmas", "Jan 5 - 7", "#bbb")):
        out.append('<rect x="%.1f" y="60" width="%.1f" height="40" fill="%s" stroke="#000" stroke-width="2"/>' % (X(a), X(b) - X(a), f))
        out.append('<text x="%.1f" y="46" font-size="18" text-anchor="middle">%s</text>' % ((X(a) + X(b)) / 2, l1))
        out.append('<text x="%.1f" y="126" font-size="17" font-style="italic" text-anchor="middle">%s</text>' % ((X(a) + X(b)) / 2, l2))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Nation and World", "writer": "Hollis Wirestone",
 "intro": "Two truces got the news this morning, one with guns and one with tariffs. Neither is a peace. Both are better than what came before them.",
 "stories": [
  {"id": "truce", "label": "Reported · CBS, AP, Al Jazeera, via search summaries; violation claims unverified",
   "headline": "The guns are quieter in Ukraine. The truce began on time, and so did the accusations",
   "condensed": """**What's true so far:** the US-brokered Christmas ceasefire took effect at **11:01 p.m. Kyiv time** on Wednesday, 1:01 in the afternoon here. Both governments say they're observing it. It runs **48 hours**, until **1:01 p.m. Pacific on Friday**.

**What each says about the other:** Russia's defense ministry says Ukrainian forces kept attacking its positions. Ukraine's air force reported **a few drones** over the Zaporizhzhia region after the start, and officials in **Kramatorsk** reported a strike on critical infrastructure. I found no independent check of any of these.

**What I didn't find:** any report of a large missile barrage since it began. Yesterday I said that would be the sign to look for, because big missiles fly only on orders from the top. So far, so good.

**What it followed:** the barrage in the last hours before the pause killed **17 people**, by the latest count, wounded dozens and closed a key bridge in Kyiv.

**What's next:** two more 48-hour pauses are planned, over **New Year's** and **Orthodox Christmas**. President Trump called this one "an important step forward toward PEACE." Ukraine and its European allies want it extended.""",
   "art": [(truce_windows(), "Three pauses on the calendar, with fighting allowed in between. The dates are as reported by wire services this morning. Staff drawing.")],
   "full": [
    ("Why the plan has holes in it on purpose", """Three separate 48-hour windows is an odd shape for a ceasefire. It looks less like a peace than like a series of dares. But there's a logic to it.

A long truce asks each side to risk a lot at once. If the other cheats, using the quiet to move guns forward, you may not find out until it's too late. A **short** truce caps the damage. You can lose only two days. And because there's another one next week, cheating on this one has a price: you lose the next.

People who study cooperation have a name for this, the **shadow of the future**. Two parties who'll never meet again have every reason to grab what they can. Two who know they'll meet again next Wednesday tend to behave a little better this Wednesday. A string of small, dated pauses is a way of making next Wednesday visible.

It can fail just as easily. A single commander who shoots, or a drone that wanders, gives either side an excuse. That's why the **size** of the violations matters more than their existence. A few drones is noise. A barrage is a decision."""),
    ("What to do with a claim you can't check", """All day you'll see "Russia says" and "Ukraine says." Neither government is a neutral witness, and both have reasons to be first with the word "violation."

I sort them this way. A claim that's **specific** (a town, an hour, a type of weapon) can be checked later by reporters or satellites, and someone who makes it is taking a small risk. A claim that's **general** ("continued to attack our positions") costs nothing to make. This morning Ukraine's claims are the more specific and Russia's the more general. That's a reason to weigh them differently. It isn't proof of either."""),
   ],
   "watch": "The hour after the truce ends, 1:01 p.m. Friday our time. An extension would be the best news of the holiday.",
   "sources": ["CBS News, AP via US News and ClickOnDetroit, Al Jazeera and The Defense Post, Dec 24, 2026, via search summaries", "Some reports give different end times for the first window; I've used the 48-hour figure and CBS's timing", "Time conversion and commentary: staff"]},

  {"id": "trade", "label": "Confirmed by both governments · AP, NPR, Yahoo Finance, via search summaries",
   "headline": "Washington and Beijing buy six more months of trade peace, with a chip bill ticking underneath it",
   "condensed": """**What happened:** the United States and China agreed to extend their **trade truce to July 10, 2027**. Treasury Secretary **Scott Bessent** announced it on Wednesday and China's commerce ministry confirmed it. It had been due to expire on **January 10.**

**What it keeps in place:** lower tariffs than either side threatened at the height of the fight, and, on China's side, **easier exports of rare earths**, the metals used in magnets, motors and missiles.

**The official reason:** Bessent and trade representative Jamieson Greer said it "avoids unnecessary disruption to the economy, while we intensify our efforts to restore critical industries."

**The loose thread:** the same week, Congress sent the president an export-control bill meant to **cut China off from advanced chips**. Beijing has warned of countermeasures. So the truce on goods now rests partly on a signature about chips, and President Trump hasn't said whether he'll give it. Ada has more in The Machine Age.""",
   "full": [
    ("Why rare earths are such a good lever", """The seventeen rare earths aren't very rare. What's scarce is the ability to **separate** them. In the ground they come mixed together, and chemically they're near-twins: same outer electrons, almost the same size. To pull neodymium away from its neighbor you dissolve the lot in acid and shake it with an oily solvent that prefers one very slightly over the other. Then you do it again. A separation plant repeats that step **hundreds of times** in long rows of tanks.

It's slow, messy and not very profitable, so for three decades most of the world let China do it. That gave Beijing a strong hand. A new mine helps little without a separation plant, and a separation plant takes years.

"Intensify our efforts to restore critical industries" is Washington's way of saying it needs time to build those plants. Six months doesn't build one. But each extension buys a little more runway, on both sides. China, for its part, is using the time to make its own chips. A truce like this is really a race with the starting gun hidden."""),
   ],
   "watch": "Beijing's reaction if the chip bill becomes law, with or without a signature.",
   "sources": ["AP via NPR, Local 10 and the Washington Times, Dec 23-24, 2026, via search summaries", "Yahoo Finance on the Bessent and Greer statement, Dec 23, 2026, via search summary", "Rare-earth separation: standard chemistry background (staff)"]},

  {"id": "iran", "label": "Reported · Newsquawk, Engine Online, CBS, The Media Line, via search summaries; mine claims unverified",
   "headline": "Oil slips to about $90 as Trump waits on Iran. Tehran says still more tankers have hit mines, and shows no proof",
   "condensed": """**The price tells the story.** Brent crude, the world's benchmark, fell almost **4 percent** on Wednesday and was near **$90** a barrel this morning. Traders took President Trump at his word that he has **no immediate plan** to strike Iran. A surprise rise in US oil stockpiles helped too.

**The claims from Tehran:** Iran's army says **four more tankers** caught fire after hitting mines east of the Strait of Hormuz, and that the strait is closed to ships that don't follow its rules. Iran makes such claims nearly every day and **rarely offers evidence.** On Sunday, US Central Command said that **no** vessel had struck a mine in the international shipping lanes.

**One that has a second source:** a British maritime agency reported that an unidentified **projectile** set a tanker on fire off Oman. That's an attack, though not a mine, and nobody has said whose it was.

**The posture:** Trump says Iran is at "the end of the line," and also that he isn't seeking a deal. Several senior advisers are reported to be urging caution.""",
   "full": [
    ("Why a mine is a weapon even when it isn't there", """A sea mine is among the cheapest ways to stop a ship. It's also one of the few weapons that works as a **rumor**.

Suppose a captain hears that there may be ten mines in a channel. There may be none. He can't see them. His insurer can't either, and the insurer sets the price of the voyage. So premiums rise, some owners turn back, and the channel is partly closed by a press release.

To reopen it you have to prove a negative. A minehunting ship crawls along with sonar, looking at every lump on the seabed: a rock, a refrigerator, an old anchor. Each suspicious one gets a diver or a small robot. The Pentagon says it has cleared a lane along the Omani side and has been escorting ships down it for weeks. Iran's claims are aimed at the confidence in that lane.

That's why evidence matters more than usual here. A burning tanker is visible from space. If eleven had burned in two days, as Iran claimed this week, someone other than Iran should be able to show us one."""),
   ],
   "watch": "Independent pictures of any tanker damage, and insurance rates for the strait.",
   "sources": ["Newsquawk market notes and Daily US Opening News, Engine Online, Mettis Global and Squawk News, Dec 24, 2026, via search summaries", "CBS News live updates, The Media Line and Unbiased Headlines, Dec 23, 2026, via search summaries", "Mine warfare background: staff"]},

  {"id": "somali", "label": "Reported · PBS, Star Tribune, KTTC, via search summaries",
   "headline": "A judge pauses the plan to deport some 4,400 Somali refugees, until January 8",
   "condensed": """**The order:** US District Judge **Myong Joun** in Boston on Wednesday put a temporary hold on the administration's plan to remove Somali refugees who haven't become permanent residents. The hold is **nationwide** and lasts through **January 8**.

**What it stops:** Secretary of State Marco Rubio's decision last Friday that these refugees can be deported. Homeland Security had given them until **February 15** to leave with a free flight and $3,000, or face removal. Estimates run from "more than 4,000" to **4,400** people. Up to **3,000** live around Minneapolis and St. Paul.

**The argument against:** groups that sued on Tuesday say the policy singles people out **solely by national origin**, which would violate equal protection, and skipped the steps the law requires.

**The argument for:** the administration says these refugees' cases raise security concerns and that the secretary of state has the power to decide. The State Department hadn't responded to the order.

**What this kind of order is:** an "administrative stay." It freezes things while a judge reads the papers. It isn't a ruling on who's right.""",
   "full": [],
   "watch": "The hearing schedule before January 8.",
   "sources": ["PBS NewsHour, Star Tribune, KTTC and MS NOW, Dec 23, 2026, via search summaries", "Our Dec 20 report on Rubio's decision", "The administration's position is summarized from earlier coverage; I haven't read its court filing"]},

  {"id": "nation-briefs", "label": "In brief · via search summaries",
   "headline": "In brief: a farm bill becomes law, a funeral is bombed in Pakistan, and the UN gets a caretaker",
   "condensed": """**The farm bill:** President Trump signed it at Mar-a-Lago on Wednesday, the first full farm bill since **2018**. It's worth nearly **$1.4 trillion** and runs through fiscal 2031. It raises crop price supports for the first time in more than a decade, allows **E15** gasoline all year nationwide, and renews food stamps while putting off to **October 2029** the rule that states share the cost. One you may notice at the store: retailers will have to say what **country** some beef came from. The Senate vote was 88-9 and the House 376-43. The White House fact sheet, naturally, mentions no drawbacks.

**Pakistan:** a suicide bomber struck a **funeral** in the Bara area of Khyber district, near the Afghan border. The toll rose through the day from 15 to at least **27**. The mourners had come to bury two men shot the day before. Police blamed the Pakistani Taliban, who denied it and condemned the attack.

**The United Nations:** **Catherine Pollard** has been named interim secretary-general.

**France** has moved the date of its **2027 presidential election**. I have only a headline on that one, so I'll come back to it.

**Closings:** the lands bill for Northern Nevada and the chip bill were both still waiting for a presidential pen as of this morning's search.""",
   "full": [],
   "sources": ["White House fact sheet, USDA, Reuters via The Tribune, US News and Yahoo on the farm bill, Dec 23, 2026, via search summaries", "ABC (Australia), Al-Monitor/Reuters, National Herald and others on Khyber, Dec 24, 2026, via search summaries; toll may change", "Morning headline digests on the UN and France, via search summary; not checked further"]},
 ]}
