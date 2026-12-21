# Nation and World, Mon Dec 21, 2026. Written from web-search summaries of
# wire and newspaper reports (news sites are not reachable directly from this run).

def vote_chart(w=800, h=290):
    """Senate's final-night votes, from reported tallies."""
    rows = [("College sports (NIL)", 71, 27, "passed"), ("FISA 702, short-term", 73, 25, "passed"),
            ("Defense bill (to begin debate)", 56, 42, "failed; needed 60")]
    left, top = 290, 30
    pw = w - left - 30
    def x(v): return left + pw * v / 100.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#000" stroke-width="2" stroke-dasharray="6,4"/>' % (x(60), top - 10, x(60), h - 40))
    out.append('<text x="%.1f" y="%d" font-size="14" text-anchor="middle">60 votes</text>' % (x(60), h - 20))
    for i, (name, yes, no, note) in enumerate(rows):
        y = top + i * 70
        out.append('<text x="%d" y="%d" font-size="16" text-anchor="end">%s</text>' % (left - 10, y + 22, name))
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="32" fill="#333"/>' % (x(0), y, x(yes) - x(0)))
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="32" fill="#ccc" stroke="#000"/>' % (x(yes), y, x(yes + no) - x(yes)))
        out.append('<text x="%.1f" y="%d" font-size="15" fill="#fff">%d yes</text>' % (x(0) + 8, y + 22, yes))
        out.append('<text x="%.1f" y="%d" font-size="14" font-style="italic">%d no, %s</text>' % (x(0), y + 52, no, note))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Nation and World", "writer": "Hollis Wirestone",
 "intro": "The Senate went home at dawn having done a lot and missed the one thing it hasn't missed in 65 years. Abroad, a Christmas truce is on paper and the wars are not.",
 "stories": [
  {"id": "senate", "label": "Confirmed · votes reported by The Hill, CNN, Yahoo/AP and others",
   "headline": "The Senate's all-nighter: college sports, health care and spying powers pass. The defense bill fails for the first time in 65 years",
   "condensed": """**What happened:** in a marathon session that ended early Sunday (one report says the gavel fell at **4:25 a.m.** Eastern), the Senate cleared three bills for President Trump's signature and left without the annual defense policy bill.

**Passed:**
- The **Protect College Sports Act**, **71-27**, which sets national rules for how college athletes are paid for their name, image and likeness. Opposed by the National College Players Association, the NAACP and the AFL-CIO.
- The **Health Care Extenders and Improvement Act**, by voice vote, after the House passed it **358-6.** It includes some hospital price-transparency rules.
- A **short-term renewal of Section 702** of the foreign surveillance law, **73-25**, per CNN.
- Separately, by **unanimous consent**, a package of **AI chip export controls** aimed at China (The Machine Age has it). The House votes on its own versions today.

**Failed:** a motion to begin debate on the **National Defense Authorization Act** got **56 votes, four short of 60.** Democrats blocked it because it didn't bar the president from launching **new offensive military operations against Iran.** The Senate has no more scheduled session days this year, so the NDAA's **65-year streak** of passing on time is likely over.""",
   "art": [(vote_chart(), "Three of the night's recorded votes, as reported. The defense bill's vote was only to begin debate, which needs 60. Staff drawing.")],
   "full": [
    ("Why the defense bill matters, and why it might not, yet", """The NDAA is the bill that sets Pentagon policy and authorizes spending levels for the year. It isn't the money itself; appropriations bills do that. That's why missing it isn't an immediate shutdown of anything. But it carries military pay raises, programs, rules and, increasingly, unrelated riders that ride along because it always passes. This year's riders included the AI chip export language, which senators rescued by passing it separately the same night.

The fight was over Iran. With a US naval blockade of Iranian ports and tankers burning in the Strait of Hormuz (see Sunday's paper), Democrats wanted language requiring Congress to approve **new offensive operations.** The bill as written didn't include it, and the motion fell four votes short.

**What happens next:** Congress can still pass it early in the new year. Pay raises and some authorities may lapse or be delayed in the meantime; the reports I read didn't say which, and I won't guess."""),
    ("The college sports bill, in one paragraph", """Since 2021, college athletes have been allowed to earn money from their name, image and likeness, under a patchwork of state laws and NCAA rules. The bill passed early Sunday would replace that patchwork with **national rules.** Supporters say it gives schools and athletes predictability. The opponents named in the reports, including the **players' association**, the **NAACP** and the **AFL-CIO**, argue it limits athletes' bargaining power. The reports I could read didn't detail the provisions, so I'll leave the judgment for when I can read the text."""),
    ("Section 702, in plain English", """**Section 702** of the Foreign Intelligence Surveillance Act was added in **2008.** It lets US intelligence agencies, with approval of yearly rules by the secret FISA court rather than individual warrants, compel American internet and phone companies to hand over the communications of **foreigners reasonably believed to be outside the United States.** That's its stated purpose, and intelligence officials describe it as one of their most valuable tools against terrorism, espionage and cyberattacks.

**The controversy** is the Americans caught in the net. When a targeted foreigner talks to someone in the US, that American's side of the conversation is collected too, legally, as "incidental" collection. The FBI can then search the stored data using Americans' names or emails. Critics call those **"backdoor searches"** and want a warrant required; the FBI says a warrant rule would slow urgent investigations. Every reauthorization since 2012 has turned largely on that question, and the short-term renewal the Senate passed early Sunday means the fight continues next year.

I couldn't read the bill's text this morning, so I can't tell you how long the extension runs or whether it changed the search rules. Those are the two things to look for when it's published."""),
   ],
   "analysis": "Two things can be true. The Senate did real work on a weekend most people spent wrapping presents, and the one bill it couldn't pass is the one that turns on a war question nobody wants to vote on directly. Expect the Iran language to be the fight of January.",
   "watch": "Whether Trump signs all three bills before Christmas; whether the House adds anything to the chip package today; any early-January NDAA vote.",
   "sources": ["The Hill, 'Senate wraps up 2026 session with late-night votes,' Dec 20, 2026, via search summary", "Yahoo/AP, 'Senate passes college sports overhaul and extends surveillance powers as defense bill stalls,' via search summary", "CNN on the FISA vote, via search summary", "NewsCubby briefing on the 4:25 a.m. adjournment, via search summary"]},

  {"id": "storm-east", "label": "Reported · ABC News, NBC, AccuWeather, weather.com via search summaries",
   "headline": "A cross-country storm and the busiest holiday flying in 20 years are headed for the same two days",
   "condensed": """**The storm:** after knocking out power to **more than half a million customers** in the Pacific Northwest on Sunday (Weather Desk has the numbers), the system is forecast to cross the country, with **December 23 and 24** the worst travel days east of the Rockies. Expect heavy snow from the Plains to the Upper Midwest, lake-effect snow behind it, and rain with thunderstorms along the East Coast Wednesday night into Thursday.

**The crowd:** Transportation Secretary **Sean Duffy** said holiday air travel is the **"highest that we've seen in 20 years."** Weather.com warns of significant delays in the East.

**Christmas Day** looks blustery and much colder in the East, with lingering rain or wet snow in parts of New England.""",
   "full": [],
   "sources": ["ABC News and NBC News, Dec 20, 2026, via search summaries", "AccuWeather, 'Major Christmas week storm threatens travel,' via search summary", "weather.com Christmas travel forecast, Dec 20, 2026, via search summary"]},

  {"id": "truce", "label": "Reported · Fox News, France 24, SCMP, United24 via search summaries; durations differ",
   "headline": "Ukraine: a Christmas pause from December 24 to 26 is agreed on paper. Missiles fell on central Ukraine this weekend",
   "condensed": """**The truce:** Russia's defense ministry says its forces will pause from **12:01 a.m. Moscow time December 24 to 12:01 a.m. December 26**, added at President Trump's request to earlier truces for New Year's and Orthodox Christmas (**January 6 to 8**). **Zelenskyy said Ukraine supports** the Christmas pause. Russia said it would respond to any Ukrainian violation or strike inside Russia.

**A note on the numbers:** some reports call these three-day truces and others 48-hour ones. The Moscow-time window above, from the Russian ministry as reported, is 48 hours.

**Meanwhile:** a Russian missile and drone strike on **central Ukraine** killed one person and injured seven this weekend, per a European news bulletin.

**History says:** Russia has announced several short truces in this nearly five-year war; most were marred by accusations of violations from both sides. Ukraine's stated goal remains an unconditional permanent ceasefire.""",
   "full": [],
   "sources": ["Fox News, 'Russia agrees to Trump-urged Christmas ceasefire in Ukraine Dec 24-26,' via search summary", "France 24 and SCMP on the three holiday truces, Dec 14, 2026, via search summaries", "Euronews bulletin, Dec 20, 2026, via search summary"]},

  {"id": "world-briefs", "label": "Reported · news bulletins via search summaries; details thin",
   "headline": "In brief: a huge Hezbollah rally and a shooting in Beirut, 70,000 French police for protests, a deadly fire in Surat",
   "condensed": """**Lebanon:** a Hezbollah rally in Beirut drew a crowd that one report put at **around 200,000.** Shortly after a major rally, an unidentified shooter **killed one person and wounded several** in the capital. The reports I read didn't connect the two directly.

**France:** the government deployed **70,000 police** ahead of nationwide protests.

**Serbia:** the acting president, **Aleksandar Cupic**, said the country will seek **international help** investigating last weekend's deadly blast at an explosives factory.

**India:** **nine workers died** of smoke inhalation while asleep when a furniture warehouse caught fire in **Surat**, Gujarat, on Sunday morning. In the **Asansol** coal region, rescuers are still searching for miners a week after an explosion, with little hope of survivors.

**Congo:** WHO chief **Tedros** visited Ebola-affected eastern Congo and called for humanitarian truces so health workers can reach patients.""",
   "full": [],
   "sources": ["Euronews bulletins, Dec 20, 2026, and DT Next recap, via search summaries", "Daily Kos overnight digest, Dec 20, 2026, via search summary (used only for items confirmed by a second bulletin)"]},
 ]}
