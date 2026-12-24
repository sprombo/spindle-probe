# This Day in History, Thu Dec 24, 2026.

def tangiwai(w=820, h=200):
    """Timeline, 24 Dec 1953, 8 p.m. to 10:30 p.m."""
    L, R = 50, 770
    X = lambda m: L + (R - L) * m / 150.0  # minutes after 8:00 p.m.
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="%d" y1="100" x2="%d" y2="100" stroke="#000" stroke-width="3"/>' % (L, R))
    out.append('<rect x="%.1f" y="90" width="%.1f" height="20" fill="#bbb" stroke="#000"/>' % (X(2), X(132) - X(2)))
    out.append('<text x="%.1f" y="82" font-size="18" text-anchor="middle">the mudflow runs downriver, about two hours, unseen</text>' % ((X(2) + X(132)) / 2))
    for m, t1, t2, anchor, y in ((2, "8:02 p.m.", "crater lake breaks out", "start", 140), (132, "about 10:12", "reaches the bridge", "end", 140)):
        out.append('<line x1="%.1f" y1="84" x2="%.1f" y2="122" stroke="#000" stroke-width="3"/>' % (X(m), X(m)))
        out.append('<text x="%.1f" y="%d" font-size="18" font-weight="bold" text-anchor="%s">%s</text>' % (X(m), y, anchor, t1))
        out.append('<text x="%.1f" y="%d" font-size="17" text-anchor="%s">%s</text>' % (X(m), y + 22, anchor, t2))
    out.append('<circle cx="%.1f" cy="100" r="9" fill="#000"/>' % X(141))
    out.append('<text x="%.1f" y="42" font-size="18" font-weight="bold" text-anchor="end">10:21 p.m. the train</text>' % (X(150)))
    out.append('<line x1="%.1f" y1="50" x2="%.1f" y2="90" stroke="#000" stroke-width="2"/>' % (X(141), X(141)))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "This Day in History", "writer": "Professor Dusty Footnote",
 "intro": "A peace that nobody heard about, a truce that nobody ordered, a rocket on the third try, and a warning that was two hours long and had no one to give it.",
 "stories": [
  {"id": "tangiwai", "label": "History · Te Ara and NZHistory, via search summaries; standard accounts",
   "headline": "1953: on Christmas Eve a crater lake lets go in New Zealand, and the flood has a nine-minute lead on the express",
   "condensed": """**What happened:** a little after **8 p.m.** on December 24, 1953, a dam of loose volcanic ash holding back the **Crater Lake** of Mount Ruapehu gave way. The lake poured out into the **Whangaehu River** and turned, as it went, into a **lahar**: a flood thick with ash, ice and boulders, about the consistency of wet concrete.

It took some **two hours** to reach the railway bridge at **Tangiwai**. It got there about 10:12 and knocked out the piers. At **10:21** the overnight express from Wellington to Auckland, full of people going home for Christmas, came out onto the bridge. The locomotive and the first six carriages went into the river. **151 people** died.

**The man with the flashlight:** a postal clerk named **Cyril Ellis** had stopped his car at the flooded road beside the bridge, puzzled, because it hadn't rained. He saw the train's headlight. He ran **toward it** along the track, waving his light. The driver seems to have braked. It wasn't enough, but several carriages stopped short of the drop. Ellis then climbed into one that was teetering on the edge and helped to get people out before and after it fell.""",
   "art": [(tangiwai(), "Two hours of warning, and no one to give it. Times from Te Ara and NZHistory; the arrival at the bridge is given as between 10:10 and 10:15. Staff drawing.")],
   "full": [
    ("What was missing", """The inquiry found that nobody could have been expected to foresee it. In the sense of blame, that's fair. Nobody was watching the lake. But look at the timeline as an engineer would. The water broke out at 8:02. The train came at 10:21. There were **two hours and nineteen minutes** in which a single instrument and a telephone line would have saved everyone.

All a warning system needs is for the danger to travel **slower than the message.** Tsunamis, floods, lahars and the second half of an earthquake all qualify.

New Zealand built it. There are sensors on the river now, and in the 1990s, when eruptions began to build a new ash dam on the lake's rim, geologists said plainly that it would fail one day, and roughly when. A further alarm system was installed to listen for it. On **March 18, 2007**, the dam broke. The alarms went off, the gates came down, and trains and cars were stopped. The lahar went by under the bridge at Tangiwai with **no one on it.**

It hardly made the news abroad. That's what success looks like in this line of work: a Sunday morning on which a great many people never find out."""),
    ("The next day", """The young **Queen Elizabeth** was in New Zealand on tour, and spoke about the disaster in her Christmas broadcast. She later gave Ellis the **George Medal**.

And in Johannesburg, the New Zealand cricket team was in the middle of a match. One of its bowlers, **Bob Blair**, learned that his fiancee, **Nerissa Love**, had been on the train. It was announced that he wouldn't play. When the ninth wicket fell the others began to walk off, and then Blair came out of the tunnel alone, in front of a silent crowd, to bat. People who were there talked about it for the rest of their lives."""),
   ],
   "sources": ["Te Ara, the Encyclopedia of New Zealand, and NZHistory on Tangiwai, via search summaries; Wikipedia and Yahoo UK, via search summaries", "The 2007 lahar and warning system: Whangaehu River article, via search summary, and general record", "Ellis's rescue in detail and the Blair story: standard accounts, from memory", "The lahar is described by some sources as arriving slightly earlier or later"]},

  {"id": "truces", "label": "History · established record, not checked today",
   "headline": "1814 and 1914: a peace that arrived too late, and a truce that no one had ordered",
   "condensed": """**1814, Ghent:** on Christmas Eve, in a Belgian city, American and British diplomats signed the **treaty ending the War of 1812.** It gave neither side anything it had fought for. Everything went back to where it was.

Then the news had to **sail**. It took until **February** to reach Washington. In the meantime, on **January 8, 1815**, the two armies fought the **Battle of New Orleans**, the bloodiest and most famous of the war. The treaty still had to be ratified, so the war wasn't formally over. But some two thousand men were killed, wounded or captured in a battle that a **telegraph** would have stopped.

**1914, Flanders:** on the first Christmas Eve of the Great War, German soldiers put candles on their parapets and sang __Stille Nacht__. The British sang back. At first light men climbed out, warily, and met in the middle. They buried the dead who'd been lying there, swapped buttons and tobacco, and here and there kicked a ball around.

**No general had ordered it**, and the generals on both sides made sure that it didn't happen again on that scale.

One was a truce from above that couldn't reach the soldiers. The other came from the soldiers and couldn't reach the top. **You need both ends of the wire.**""",
   "full": [
    ("The song they both knew", """It helped that there was a tune. **"Silent Night"** was first sung on this night in **1818**, in the village church at Oberndorf, near Salzburg. The priest, Joseph Mohr, had written the words, and the schoolmaster, Franz Gruber, set them for two voices and a **guitar**. The story that the organ had been ruined by mice is charming and almost certainly made up later.

By 1914 it had been carried around the world. So on the one night when it counted, the men in both trenches found that they already had something in common, and that they knew the second verse."""),
   ],
   "sources": ["Treaty of Ghent, Battle of New Orleans, Christmas truce of 1914 and the history of 'Silent Night': well-established record; from memory, not checked by search today"]},

  {"id": "ariane", "label": "History · ESA and Euronews, via search summaries",
   "headline": "1979: Europe's rocket goes on the third try, on Christmas Eve",
   "condensed": """In 1979 Western Europe had no way to launch a large satellite. Its previous effort, a rocket called **Europa** with stages from several countries, had failed so often that it was scrapped. If you wanted something in orbit you asked the Americans, and they could say no, or set conditions.

The answer was **Ariane**, built mostly by France, launched from the jungle at **Kourou** in French Guiana.

**December 15:** the count reached zero, the engines lit, and then, a few seconds later, a computer **shut them down.** The rocket sat there smoking. The fault turned out to be minor.

**December 23:** bad weather and a string of small problems. Scrubbed.

**December 24, 2:14 p.m. local time:** it went, and the orbit was about perfect. The engineers had spent Christmas week in the tropics with a rocket that wouldn't leave. They're said to have enjoyed the party.

Ariane 1 flew **11** times and succeeded **9**. Its descendants went on to carry more than half the world's commercial satellites at their height. On **Christmas Day 2021**, an Ariane 5 launched the **James Webb Space Telescope**, so accurately that the fuel it saved stretched the telescope's expected life by years.

**The part to notice** is December 15. A rocket that lights and then doesn't go looks like a failure. It was the safety system passing its first real test.""",
   "full": [],
   "sources": ["European Space Agency history pages on Ariane L01 and Euronews, 'Legends of Space,' via search summaries", "Europa rocket, later Ariane history and the Webb launch: established record"]},
 ]}
