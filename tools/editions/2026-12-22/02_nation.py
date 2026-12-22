# Nation and World, Tue Dec 22, 2026. Written from web-search summaries of wire
# and newspaper reports (news sites are not reachable directly from this run).

def starship_timeline(w=820, h=230):
    """Flight 16 as reported: launch, booster catch, coast, ship return (Pacific time)."""
    ev = [(60, "1:13 p.m. Mon", "launch"), (210, "about 6 min later", "booster caught"),
          (430, "about 14 orbits", "24 satellites out"), (690, "about 11:45 a.m. Tue", "ship catch attempt")]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="40" y1="190" x2="780" y2="190" stroke="#000" stroke-width="3"/>')
    out.append('<path d="M60 190 C 150 40, 260 40, 430 60 C 580 60, 640 90, 690 190" fill="none" stroke="#000" stroke-width="3"/>')
    out.append('<path d="M112 125 C 160 90, 200 130, 210 190" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="6,5"/>')
    for x, t, n in ev:
        y = 60 if x == 430 else 190
        out.append('<circle cx="%d" cy="%d" r="8" fill="%s" stroke="#000" stroke-width="2"/>' % (x, y, "#fff" if x == 690 else "#000"))
        ty = 30 if x == 430 else 212
        out.append('<text x="%d" y="%d" font-size="15" text-anchor="middle">%s</text>' % (x, ty - (0 if x != 430 else 8), t))
        out.append('<text x="%d" y="%d" font-size="15" font-style="italic" text-anchor="middle">%s</text>' % (x, ty + (15 if x != 430 else 10), n))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Nation and World", "writer": "Hollis Wirestone",
 "intro": "Congress has gone home, so the news has moved to a Florida resort, a bridge in Crimea and a launch tower in Texas.",
 "stories": [
  {"id": "iran", "label": "Reported · US News, Fox News, JTA, Times of Israel and others via search summaries",
   "headline": "Israel's new prime minister meets Trump at Mar-a-Lago today. He's expected to say Iran's government can't be bombed out of power",
   "condensed": """**What's happening:** President Trump hosts Israeli Prime Minister **Gadi Eisenkot** at **Mar-a-Lago** today, their first meeting since Eisenkot took office. It's reported for **5 p.m. Eastern**, starting one-on-one. Iran leads the agenda, with Gaza, Syria and Lebanon behind it.

**What Eisenkot is bringing:** his office says he'll tell Trump that the Iranian government **can't be toppled from the air.** He has also said Israel will make **"no compromises"** on keeping Iran from nuclear weapons, and reportedly told Trump by phone on November 30 that he **opposes Israel acting alone** against Iran.

**The argument at home:** his predecessor, **Benjamin Netanyahu**, accuses him of calling off a major operation against Iran. Eisenkot's party denies it. Netanyahu also says neither the US blockade nor a deal would be enough.

**At sea:** two more merchant ships were hit by projectiles in the **Strait of Hormuz** late Sunday, and both caught fire. US Central Command says its blockade of Iranian ports has turned away **174 vessels** and that Iran can't export oil by sea. An Iranian security official, Mohsen Rezaei, says steps to break the blockade have begun.

**Talks:** Iran's foreign ministry says there are **no negotiations** with the United States at present, though messages pass through go-betweens. Qatar, the UAE and Pakistan are trying to restart them.""",
   "full": [
    ("What to make of 'can't be toppled from the air'", """Eisenkot is a former chief of staff of Israel's military, so this is a professional judgment as well as a political one. It also has history behind it. Air campaigns have destroyed factories, air defenses and leaders. They have rarely changed a government on their own; where governments have fallen, there was usually a ground force, foreign or domestic, to take over.

Why say it out loud, before the meeting? One reading, and it's mine: it narrows the menu. If regime change from the air is off the table, what remains is some mix of pressure, inspection, and limited strikes on particular sites. That's a set of options Washington and Jerusalem can argue about in detail. "Topple the regime" isn't."""),
    ("How this connects to Sunday's failed defense bill", """The Senate blocked the annual defense bill on Sunday because it didn't restrict **new offensive operations against Iran.** The president isn't bound by a bill that failed. But the vote told him, and told Eisenkot, that at least 42 senators want a say before the war grows. It takes 60 votes to move most legislation, so that's a real constraint on anything that needs money or new authority next year."""),
   ],
   "watch": "Any joint statement this evening; whether either leader names a condition for easing the blockade; oil prices overnight.",
   "sources": ["US News/Reuters, Fox News, Arab News and JTA on the Mar-a-Lago meeting, Dec 21-22, 2026, via search summaries", "Times of Israel, 'Eisenkot to tell Trump Iranian regime can't be toppled from the air,' via search summary", "HNGN, Israel National News and IranWire on Hormuz, Dec 21, 2026, via search summaries"]},

  {"id": "truce", "label": "Reported · Censor.net, New Voice of Ukraine, TWZ, CBS News via search summaries; damage disputed",
   "headline": "Ukraine hit the Crimea bridge again. The Kremlin says Thursday's Christmas truce still stands",
   "condensed": """**The strike:** Ukraine's General Staff says it hit the **railway section** of the bridge between Russia and occupied Crimea with more than **20 impacts** and left it unusable. Russian officials say commuter trains are **already running again**, while long-distance passengers are being moved by ferry. Both can't be fully right, and I've seen no independent assessment.

**Why the rail line:** it's one of the main routes for heavy supplies, fuel and ammunition, to Russian forces in southern Ukraine. A road can be patched and trucks rerouted. Trains are harder to replace.

**The truce:** Kremlin spokesman **Dmitry Peskov** said today that **"the ceasefire is confirmed"** and that the strikes changed nothing. It's due to start at **12:01 a.m. Moscow time on Thursday, December 24**, which is **1:01 p.m. Wednesday** in Sparks. Further pauses are planned for New Year's and Orthodox Christmas.

**The prisoners:** the exchange that began last week brought home **3,404 people, 1,702 from each side.** Another stage, about **700**, is planned before the year ends.

**Zelenskyy** called the truces a **"good chance"** for something longer, and warned that Russia still isn't ready for sustained talks.""",
   "full": [
    ("Why both sides fight hardest just before a pause", """It looks contradictory to hit a major target two days before a truce. It's common. A ceasefire freezes things as they are, so each side has a reason to improve its position beforehand and to damage whatever the other side would use the quiet to restock. A supply bridge is precisely that kind of target.

The test of a short truce isn't whether it's perfect. It's whether each side treats the first violation as an accident or an excuse."""),
   ],
   "watch": "The first six hours after 1 p.m. Wednesday, Pacific time.",
   "sources": ["Censor.net and The New Voice of Ukraine quoting Peskov, Dec 22, 2026, via search summaries", "The War Zone, 'Ukraine makes another run at dropping Russia's Kerch Bridge rail span,' via search summary", "Around Prague and TLDR Daily News on damage claims and the exchange, via search summaries", "Time conversion: staff (Moscow is UTC+3, Pacific Standard Time is UTC-8)"]},

  {"id": "starship", "label": "Confirmed (launch and booster catch) · Space.com, Spaceflight Now, SpacePolicyOnline via search summaries; HN",
   "headline": "SpaceX caught the booster Monday. Around 11:45 this morning it tries to catch the ship, coming home from orbit",
   "condensed": """**Monday:** **Starship Flight 16** lifted off from Starbase, Texas, at **3:13 p.m. Central**, a day late because of a ground-side propellant leak. About six minutes later the launch tower's arms **caught the Super Heavy booster**: the **fourth** booster catch overall, the first since March 2025, and the first of the larger **Version 3.** (Some headlines called it the first catch ever. It isn't.) The upper stage, **Ship 43**, reached orbit and released all **24 Starlink V3 satellites.**

**Today:** after about **22.5 hours and 14 orbits**, Ship 43 is due back at the same tower. Most reports put the attempt around **2:30 to 2:45 p.m. Eastern**, or **11:30 to 11:45 a.m.** in Sparks. If engineers don't like what they see of the heat shield, they can skip it.

**Why it matters:** the ship was caught once before, on **Flight 15** in November, but that flight's booster wasn't. Success today would make this the **first time both stages of an orbital rocket have come back to the launch site** on one mission.

This paper went to press before the attempt. Shop Talk explains what the ship has to get rid of on the way down.""",
   "art": [(starship_timeline(), "Flight 16 as reported, in Pacific time. The open circle hadn't happened when this was written. Not to scale. Staff drawing.")],
   "full": [
    ("Eleven years to the day, almost", """On **December 21, 2015**, a Falcon 9 first stage flew back and stood itself up on a pad at Cape Canaveral, the first time an orbital rocket's booster had returned from a launch and landed intact. (By universal time it was already December 22, which is why This Day in History claims it.) Before that night, throwing the booster in the ocean was simply what rockets did.

What came after matters more than the landing. The company learned to **fly the same booster again**, then to do it without taking it apart. That's the test Starship hasn't passed yet. Catching a ship proves it survived. Flying it again within weeks would prove it survived **cheaply**, and I found no report yet on whether November's ship will fly again."""),
   ],
   "watch": "Whether the catch is attempted at all; close-up photos of the heat shield afterward; a date for flying either vehicle again.",
   "sources": ["Spaceflight Now, SpacePolicyOnline, Space.com and Teslarati on Flight 16, Dec 21-22, 2026, via search summaries", "Nacionale on the catch time, via search summary", "Hacker News item 50997451 and comments, read directly", "Falcon 9 landing, Dec 21, 2015: established record"]},

  {"id": "ecuador", "label": "Confirmed · France 24, Al Jazeera, Latin Times via search summaries",
   "headline": "Ecuador: a flash flood in a fishing town kills at least 19",
   "condensed": """**What happened:** hours of rain sent a flash flood and mudslide through **San Vicente**, a fishing town on Ecuador's Pacific coast. The death toll rose to **19** after rescuers recovered 10 more bodies, with **one person missing** and hundreds of families displaced. The armed forces lifted **55 people**, and their pets, out by helicopter. Three more people died in the nearby port of **Manta** on Friday, after 14 hours of rain.

**The larger number:** weather has killed **85 people** in Ecuador since late August, when the government declared a state of alert over **El Niño.**

**Why El Niño hits this coast:** normally, cold water wells up along western South America and keeps the shoreline dry. In an El Niño, warm water spreads east and covers it. Warm water feeds moisture into the air above, and hillsides that rarely see heavy rain get weeks of it.""",
   "full": [],
   "sources": ["France 24, 'Ecuador's El Niño-related flood death toll more than doubles to 19,' Dec 21, 2026, via search summary", "Al Jazeera, Yahoo/AP and Latin Times, Dec 19-21, 2026, via search summaries"]},

  {"id": "world-briefs", "label": "In brief · various, via search summaries",
   "headline": "In brief: bills waiting on a pen, a former prime minister arrested, strikes near Sanaa, and a very big wave",
   "condensed": """**Washington:** the weekend's bills were still unsigned in the latest reports I found. The White House says Trump will sign the **college sports** bill "in the near future." One detail I couldn't give you yesterday: the renewal of the **Section 702** surveillance power runs to about **mid-June 2027.**

**Markets:** the S&P 500 rose **0.66 percent** Monday to **7,349.16**, its fourth gain in a row. Chip-equipment stocks were falling this morning after the House's export vote (The Machine Age).

**Serbia:** police arrested former prime minister **Miloš Vučević** and eight others in a corruption case about land deals from his time as mayor of Novi Sad. Prosecutors allege property was bought at inflated prices. He's an ally of **Aleksandar Vučić**, who called the arrest political.

**Yemen:** the Houthis' health authorities say a Saudi strike on a gas station north of **Sanaa** killed **10** and injured **33** on Saturday. The Saudi-led coalition had promised a "firm response" to a drone attack on a gas depot in Jeddah. The casualty count comes from one side of the war.

**Spain:** Storm Diane hit the north coast with winds over **60 mph.** Two people died, by one report. Reported peak wave heights range from about **14 meters to 26**, depending on the instrument and whether it's an average or one wave, so distrust any headline with a single number.""",
   "full": [],
   "sources": ["Maryland Daily Record, Spokesman-Review and TLDR Daily News on pending bills, Dec 20-21, 2026, via search summaries", "CNBC and CEO Economy on Monday's close, via search summaries", "US News/Reuters, Washington Post and IntelliNews on Serbia, Dec 21, 2026, via search summaries", "Yahoo and Al Jazeera on Yemen, via search summaries", "Euronews, Nacionale and others on Storm Diane, via search summaries"]},
 ]}
