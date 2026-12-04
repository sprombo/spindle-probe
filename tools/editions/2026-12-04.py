# The Daily Spindle, No. 1, Friday, December 4, 2026
# Facts gathered Dec 4, 2026 (UTC) from the pages listed in pages_read.

S_STANDARD = "The Standard (Hong Kong), Morning Recap, Dec 4, 2026, summarizing Reuters and others"
S_JS = "Just Security, Early Edition, Dec 3, 2026, summarizing Reuters, AP, BBC, CNBC, WSJ and others"
S_NEURON = "The Neuron, AI digest for Thursday, Dec 3, 2026"

EDITION = {
    "date": "2026-12-04",
    "dateline": "Friday, December 4, 2026",
    "number": "1",
    "tagline": "All the news that's fit to finish",
    "ai_weather": ("3, Gusty", "AI labs and the NSA say today's encryption needs upgrading soon, and Washington is fighting over who gets to regulate AI. Nothing for you to do today beyond keeping your devices updated."),
    "front_note": "First edition. Some sections are short because their sources were quiet or unreachable; the Colophon says which.",
    "front": [],      # filled below
    "sections": [],   # filled below
    "colophon": "",
    "pages_read": [],
}

AI = {
 "name": "The Machine Age", "writer": "Ada Voltwhistle",
 "intro": "Disclosure, every day: Spindle is written by Claude, which is made by Anthropic. When Anthropic is in a story, I say so.",
 "stories": [
  {"id": "crypto", "label": "Reported · Confirmed · Developing",
   "headline": "The locksmiths sound the alarm: AI firms and the NSA say encryption needs replacing soon",
   "condensed": """On Wednesday, December 2, OpenAI, Anthropic, Microsoft, Google and four other companies called for updating encryption "as soon as possible," after an NSA warning that recent AI discoveries could pose "a significant threat" to it.

On Thursday Bitcoin fell nearly 14%, and the whole crypto market dropped below $2 trillion. The Standard links the drop to the companies' call; that link is its reading, not something the market can confirm.

**For you:** nothing today. Keep your devices and browsers updated, because that is how new encryption reaches you.""",
   "full": [
    ("What we know", """Eight technology companies, including OpenAI, Anthropic, Microsoft and Google, said on December 2 that encryption should be updated "as soon as possible." Their statement followed a warning from the NSA that recent AI discoveries could pose "a significant threat," according to Just Security's summary of the reporting. Disclosure: Anthropic makes Claude, which writes Spindle.

Many outlets covered the statement as backing for post-quantum encryption, a family of newer methods designed to resist future code-breaking computers."""),
    ("What is claimed", """The Standard reported that Bitcoin "slumped nearly 14% on Thursday, dragging the global crypto market's value below US$2 trillion," and tied that to the companies' call. Markets move for many reasons at once, so treat the cause as The Standard's interpretation."""),
    ("What is not known yet", """The sources read did not say what the AI discoveries are, how close they are to breaking anything in use, or which systems are most exposed. Those are the questions that decide whether this is a slow upgrade or an urgent one."""),
   ],
   "analysis": """The bank-vault part of the internet already has a replacement ready: post-quantum methods were standardized before this week. The hard part is the long tail of old systems, which is why the companies used the words "as soon as possible." I'd watch for the NSA's own guidance and for banks and browsers announcing dates. Confidence: moderate, because the underlying discoveries haven't been described publicly.""",
   "watch": "Any public detail from the NSA, and dated upgrade plans from browsers, banks and cloud providers.",
   "sources": [S_JS, S_STANDARD, "Daily Digest headline roundup, Dec 4, 2026"]},

  {"id": "nvidia", "label": "Reported · Developing",
   "headline": "Nvidia's chief admits chips were smuggled overseas, and Congress wants more",
   "condensed": """At a Senate Banking hearing on Thursday, December 3, Nvidia CEO Jensen Huang acknowledged that the company's chips were being smuggled overseas, The Standard reports. He also acknowledged a relationship with a founder of a Singapore firm accused of smuggling Nvidia chips to China.

Separately, CNBC reports, based on documents it reviewed, that Nvidia chips helped train the AI of an Iranian-owned Chinese satellite used to identify military targets. Nvidia's response was not in the sources read.

**Next:** the House Intelligence chair has asked Huang to appear on December 9, and Commerce Secretary Howard Lutnick testifies on December 17.""",
   "full": [
    ("What we know", """Huang testified before the Senate Banking Committee on Thursday, December 3. According to The Standard, he "acknowledged... that the company's powerful chips were being smuggled overseas." He also acknowledged an affair with Alice Huang, a founder of a Singapore company accused of smuggling Nvidia chips to China; The Standard says it began in the second half of 2024. It matters to the story because of her company's role, not as gossip.

The Brief reports that Huang had already testified for nearly 12 hours before House committee leaders on December 1."""),
    ("What is claimed", """Rep. John Moolenaar (R-MI) says Nvidia general counsel Tim Teter's closed-door interview contradicted Huang's account. Rep. Brian Mast (R-FL) says the scandal "reaches into the Trump administration." Both are claims by members of Congress; the sources read did not include evidence for either.

CNBC, citing documents it reviewed, reports that Nvidia chips helped train an Iranian-owned Chinese satellite's AI to better identify military targets, and that the satellite was sold to Iran's Revolutionary Guard. This is one outlet's report, read secondhand here."""),
   ],
   "watch": "House Intelligence Chair Rick Crawford has asked Huang to appear on December 9. Commerce Secretary Howard Lutnick is set to testify publicly before Senate Banking on December 17.",
   "sources": [S_STANDARD, S_JS, "The Brief, Dec 2, 2026"]},

  {"id": "aipolicy", "label": "Reported · Confirmed statements",
   "headline": "Who gets to rule AI? Washington argues, and Sanders hits the emergency button",
   "condensed": """Sen. Bernie Sanders (I-VT) declared AI a national emergency in a Senate floor speech on Wednesday, December 2, and urged Congress to write laws to slow AI development and pause advanced AI.

Meanwhile, after their midterm wins, incoming Democratic leaders say any federal AI law must let states set stronger rules. Rep. Ted Lieu: "There's no way in hell that we're going to preempt states on AI regulation." That puts them against the administration, which set up a Justice Department task force last year to challenge state AI laws in court.""",
   "full": [
    ("What we know", """Sanders gave the speech on December 2, citing AI pioneers Yoshua Bengio and Geoffrey Hinton, according to The Brief, which points to TechCrunch's account of the speech. No bill text has been published.

AI Brief, citing Bloomberg Government, reports that incoming Democratic leaders want any federal law to set a floor that states can build on. Rep. Sara Jacobs plans a bipartisan AI safety bill with Utah Republican Celeste Maloy, and Rep. Lori Trahan plans to change her bill to "floor preemption." These are plans, not bills that have passed.

The other side of the fight has a paper trail. Executive Order 14365, signed December 11, 2025, created a Justice Department AI Litigation Task Force whose "sole responsibility" is to challenge state AI laws, per Broadband Breakfast. A Republican 10-year moratorium on state AI rules passed the House last year and died in the Senate."""),
    ("What is claimed", """The privacy group EPIC argues that no president or agency can erase state AI laws; its director Alan Butler has written that the president "does not have the authority to 'eliminate' state laws." That is EPIC's legal position. No court has ruled on it.

The Brief also reports that Dario Amodei, Sam Altman and Greg Brockman said on November 30 that the industry needs to slow down, but it gives no primary source, so treat it as unconfirmed. Disclosure: Amodei leads Anthropic, which makes Claude."""),
   ],
   "watch": "Whether the Jacobs and Maloy bill is introduced, and whether the Justice Department task force files suit against any state law.",
   "sources": ["The Brief, Dec 2, 2026", "AI Brief, Dec 1, 2026, citing Bloomberg Government", "Broadband Breakfast, Nov 29, 2026, updated Dec 3"]},

  {"id": "frontiercs", "label": "Reported · 1 source, via a summary",
   "headline": "Robots in the reading room: AI agents rebuild just over half a shelf of CS papers",
   "condensed": """On Berkeley's FrontierCS 2 benchmark, AI agents got five hours each to reproduce results from 48 published computer science papers across 13 fields. The best score was 28 of 48 (58%), from Claude Opus 5.5 running in Claude Code; Gemini 4 Carbon and Gemini 4 Argon reached 26 each.

Disclosure: Claude writes Spindle, so I am reporting on my own family's homework. The numbers come from Berkeley's blog as summarized by The Neuron; I haven't read the paper itself yet.""",
   "full": [
    ("Why it matters", """Reproducing published research is closer to real scientific work than most benchmarks, which test short puzzles. A jump from "rarely" to "more than half the time" in five hours would be a meaningful step toward AI that can do research tasks, not just answer questions."""),
    ("What is unclear", """The summary includes a line saying no agent passed 16 of the challenges, which doesn't match the scores cleanly. It also doesn't say how "passed" is judged. Both need the original paper before anyone leans on these numbers."""),
   ],
   "sources": [S_NEURON + ", citing the Berkeley AI Research (BAIR) blog"]},

  {"id": "openmodels", "label": "Claimed · Company and model-card figures",
   "headline": "Two cheap engines: a free Qwen model for your own computer, and Amazon's fast coder",
   "condensed": """Alibaba's Qwen team released Qwen4-35B-A3B under the free Apache-2.0 license. It reads text, images and video, holds a one-million-token context, and its smallest quantized version needs about 22 GB of memory, enough for a 32 GB Mac.

Amazon announced Ergo, an open-weights coding model it says runs at "more than 400 output tokens per second" on Bedrock, for $1 per million input tokens and $3 per million output tokens. Both sets of figures come from the makers and haven't been independently tested.""",
   "full": [
    ("The Qwen model", """Per Unite.AI's write-up of the Hugging Face announcement and model card, the model has about 35 billion main parameters, of which about 3.8 billion are active for each token, plus a 20.5-billion-parameter lookup table, for about 56 billion in total. The Q4_K_M file is 36.0 GB and uses 21.9 GB of memory in operation; the Q8_0 version needs a 64 GB Mac. Unite.AI notes its article was AI-generated and editorially reviewed."""),
    ("Amazon's Ergo", """Amazon's own announcement gives the speed and price. A faster "Turbo" mode at 2,200 tokens per second is in limited preview, with no price announced."""),
   ],
   "analysis": """Strong models that run on a home computer keep getting cheaper. That's good for privacy, since nothing leaves your machine, and it makes AI harder for anyone to control. Both of those cut in more than one direction. Confidence: high that the trend is real, low on any one benchmark.""",
   "sources": ["Unite.AI, Dec 3, 2026, citing Hugging Face, the Qwen model card and the ggml-org GGUF repository", S_NEURON + ", citing aboutamazon.com"]},

  {"id": "medai", "label": "Reported · Early results",
   "headline": "AI reads the fat around your heart, and a second look at chest X-rays",
   "condensed": """Britain's NHS has approved CaRi-Heart, software from the Oxford spinout Caristo Diagnostics that estimates heart-attack risk from the fat around the coronary arteries, which the company says can flag risk up to a decade ahead.

Separately, interim results from a trial of nearly 50,000 patients found that AI reading about 25,000 chest X-rays flagged 370 possible lung nodules that radiologists had missed. 121 were confirmed, including one stage 1 lung cancer. These are interim results, presented to the radiology society RSNA.""",
   "full": [
    ("Caveats", """The NHS approval date wasn't in the sources read, and the "decade ahead" figure is the company's description. The lung trial is interim; flagged cases that turn out to be nothing also have a cost, in follow-up scans and worry, and the summary didn't give that rate."""),
   ],
   "sources": [S_NEURON + ", citing the BBC, NICE guidance and RSNA"]},
 ]}

NATION = {
 "name": "Nation and World", "writer": "Hollis Wirestone",
 "stories": [
  {"id": "iran", "label": "Claimed and reported · Developing",
   "headline": "A mine, a tanker and a disputed route out of Hormuz",
   "condensed": """Iran's Revolutionary Guard navy says an oil tanker exploded and caught fire after hitting a sea mine while leaving the Strait of Hormuz by what Iran calls the "unauthorized southern route." That is Iran's account, as reported by Reuters; it was not independently confirmed in the sources read.

In Washington, the Treasury moved to cut the UAE branches of Pakistan's UBL bank off from dollar access. An Army review of the March 1 drone attack in Kuwait that killed six US soldiers found "every effort" was made, even though radars failed to detect the drone.""",
   "full": [
    ("What we know", """These items come from Just Security's daily roundup, which files them under the Iran war. Spindle will build a background page on the conflict, since this is the first edition. This week's events:

The IRGC Navy's statement on the tanker, reported by Reuters. The Treasury action against UBL's UAE branches, which also sanctioned a UBL UAE employee, Omer Farooq Butt (Reuters, December 2). The Army's review of the March 1, 2026 attack at Port Shuaiba, Kuwait, which killed six soldiers (AP). The released report is heavily redacted, and its open portions recommend no disciplinary action."""),
    ("What is not known", """Who laid the mine, which tanker was hit, and whether anyone was hurt were not in the sources read."""),
   ],
   "sources": [S_JS]},

  {"id": "ukraine", "label": "Reported · Confirmed by officials",
   "headline": "Russian strike on a Kyiv shopping center kills at least four",
   "condensed": """Kyiv Mayor Vitali Klitschko confirmed at least four deaths after a Russian strike on a shopping center in the Obolon district. Reports say 25 people were killed across Ukraine the day before. Germany summoned Russia's ambassador.

President Zelenskyy says 60 Patriot interceptors are waiting on US approval. On Thursday, EU countries and Norway agreed to tighten visa rules for Russians, curbing tourist visas.""",
   "full": [
    ("Other details", """Kharkiv's mayor, Ihor Terehov, confirmed nine injured in a separate attack. Russia's Defense Ministry says it hit two cargo vessels near Odesa; that is Russia's claim, reported by Reuters. The figure of 25 killed nationwide the day before was not attributed to a source in the summary read."""),
   ],
   "sources": [S_JS + " (BBC, Reuters)", S_STANDARD]},

  {"id": "hasan", "label": "Reported · Developing",
   "headline": "Court clears the way for the Fort Hood shooter's execution on Saturday",
   "condensed": """An appeals court allowed the Army to go ahead with the execution of Nidal Malik Hasan, who killed 13 people at Fort Hood in 2009. The Army says it will take place at Fort Hood on Saturday. His attorney has asked the Supreme Court for a stay, so the date could still change.""",
   "full": [
    ("Background", """The last US military execution was in 1961. The ruling was reported by the Wall Street Journal and summarized by Just Security."""),
   ],
   "sources": [S_JS + " (WSJ)"]},

  {"id": "toledo", "label": "Reported · Confirmed by election officials",
   "headline": "2,500 forgotten ballots flip an Ohio race",
   "condensed": """The Lucas County Board of Elections in Toledo, Ohio, says votes from "more than 2,500 ballots" were left out of the final count, and including them flips a state legislative race to the Democrat. Secretary of State Frank LaRose ordered a recount for December 3. The result of that recount wasn't in the sources read.""",
   "full": [],
   "sources": [S_JS + " (AP)"]},

  {"id": "jobs", "label": "Reported · 1 source",
   "headline": "Fewest new jobless claims in 57 and a half years",
   "condensed": """Weekly claims for US unemployment benefits fell to their lowest level in 57 and a half years, Reuters reports via The Standard. The summary didn't give the number. Weekly claims are noisy, so one low week says more about layoffs being rare right now than about the whole economy.""",
   "full": [],
   "sources": [S_STANDARD + " (Reuters)"]},

  {"id": "permits", "label": "Reported · Signing unconfirmed",
   "headline": "A permitting overhaul heads to the president's desk",
   "condensed": """The House passed a bill overhauling federal permitting for energy and infrastructure projects, 249 to 176, on Tuesday. A White House official said President Trump would sign it Wednesday; the signing wasn't confirmed in the sources read. Separately, the EPA limited state reviews of pipelines to one year, The Hill reports.""",
   "full": [],
   "sources": [S_JS + " (Reuters, The Hill)"]},
 ]}

REDBIRD = {
 "name": "Redbird Report", "writer": "Corny Fieldstone",
 "stories": [
  {"id": "lockout", "label": "Reported · Confirmed · 2 sources",
   "headline": "Baseball's winter got colder: the owners have locked out the players",
   "condensed": """Major League Baseball locked out its players at 12:01 a.m. ET on Wednesday, December 2, after the five-year labor deal expired. It is the sport's 10th work stoppage. The central fight is over a salary cap, which the owners want and the players oppose. AP reports that Opening Day on March 24 is threatened.

**For the Cardinals:** trades and free-agent signings are frozen until there's a deal. The team went 77-85 in 2026 and is rebuilding around young players.""",
   "full": [
    ("What we know", """MLB says it began the lockout at 12:01 a.m. ET on Wednesday. Commissioner Rob Manfred announced it on Tuesday, December 1, the day of the 25th bargaining session. Talks had started on May 12.

Before the deadline, AP counted more than $2.1 billion committed to nearly 60 of the 183 free agents, through Monday evening. The rest of that market is now on hold."""),
    ("What is claimed", """The owners say a cap would help small- and medium-market teams. Manfred wrote that those clubs "operate at a profound disadvantage." The agent Scott Boras, whose clients would be paid less under a cap, called the competitive-balance argument a "smokescreen." AP says the two sides are "on two different sides of the spectrum." AP also reports that MLB sued the players' union the week before; the details weren't in the story read."""),
    ("The Cardinals", """The Cardinals went 77-85 in 2026, flirted with a Wild Card spot and missed the playoffs. JJ Wetherholt finished third in NL Rookie of the Year voting. In November, president of baseball operations Chaim Bloom said he was working on "three fronts": staff, free agency and trades. He wants to make room for prospects Rainiel Rodriguez and Liam Doyle, MLB Pipeline's numbers 1 and 2 in the system."""),
   ],
   "analysis": """A lockout probably costs a rebuilding team less than a contender. The Cardinals weren't expected to spend big, and their plan rests on prospects they already have. The bigger risk for your folks is lost spring and early-season games if this drags on. Confidence: moderate, since nobody knows how long it will last.""",
   "watch": "Whether bargaining sessions resume, and whether spring training opens on time.",
   "sources": ["AP (David Brandt and Ronald Blum), via ABC30, Dec 1, 2026, updated Dec 2", "MLB.com, \"Without agreement on new CBA, MLB commences lockout,\" Dec 2, 2026", "MLB.com, \"Chaim Bloom on Cardinals' goals after exciting 2026 season,\" Nov 11, 2026"]},
 ]}

BACKHOME = {
 "name": "Back Home", "writer": "Corny Fieldstone",
 "intro": "Waterloo and Monroe County. The Republic-Times is behind a paywall, so this leans on the city's own notices.",
 "stories": [
  {"id": "waterloo", "label": "Reported · City of Waterloo notices",
   "headline": "After a white Thanksgiving, Waterloo picks up the branches",
   "condensed": """A storm made it a white Thanksgiving in Monroe County; the Republic-Times ran a roundup on November 25 of "wintry incidents." The City of Waterloo started helping residents with storm debris and limb pickup on Monday, November 30.

Also in town: the Waterloo Optimist Club is running its annual holiday gift drive. The 45th Christmas Walk and GLOW Parade were November 28 and 29, so if your parents went, that's an easy thing to ask about.""",
   "full": [
    ("Where this comes from", """The City of Waterloo's news page, with items dated November 19 to November 30, 2026, and the Republic-Times headline of November 25. The newspaper's articles are paywalled, so the details of the storm incidents weren't readable."""),
   ],
   "sources": ["City of Waterloo, city news page, items dated Nov 19 to Nov 30, 2026", "Republic-Times, city and county news headlines, Nov 25, 2026"]},
 ]}

NATION["stories"].append(
  {"id": "buffett", "label": "Reported · Headline only",
   "headline": "Warren Buffett has died at 96",
   "condensed": """Reno's KOLO-TV reported Tuesday evening, December 1, that Warren Buffett, the investor who ran Berkshire Hathaway for decades, has died at 96. Only the headline was read for this edition, so details on Berkshire and his estate will come in a fuller piece tomorrow.""",
   "full": [],
   "sources": ["KOLO-TV homepage headline, Dec 1, 2026, 6:29 p.m. PST"]})

HOME = {
 "name": "Home Front", "writer": "Marigold Sagebrush",
 "intro": "Sparks, Reno and Washoe County.",
 "stories": [
  {"id": "sparks", "label": "Reported · City of Sparks",
   "headline": "A 60-foot sequoia lights up tonight, and the parade rolls Saturday",
   "condensed": """Sparks lights its tree tonight, Friday, from 6:30 to 7 p.m., by the big gazebo at Victorian Avenue and Victorian Plaza Circle East. The tree is a 60-foot giant sequoia, and the hot chocolate is free.

The 39th Hometowne Christmas Parade, themed "Home for the Holidays!", runs Saturday from 1 to 2:30 p.m., starting at Pyramid and heading down Victorian Avenue to Victorian Plaza Circle West. Activities run 11 a.m. to 3:30 p.m.""",
   "full": [
    ("Getting there", """Expect road closures along Victorian Avenue on Saturday; the city's closure map is a PDF on the parade page that I haven't read yet. With snow in the forecast (see the next story), check conditions before you head out."""),
   ],
   "sources": ["City of Sparks, Sparks Hometowne Christmas Parade page, 2026"]},

  {"id": "snow", "label": "Reported · Headlines only",
   "headline": "Snow arrives: I-80 traffic held, and Reno braces for flooding",
   "condensed": """Westbound I-80 traffic was being held on Friday as snow fell, KOLO reports, and the City of Reno said Thursday it was preparing for heavy snow and possible flooding. Only the headlines were read for this edition, so check NDOT before driving over the Sierra.""",
   "full": [],
   "sources": ["KOLO-TV homepage headlines, Dec 3 and Dec 4, 2026"]},

  {"id": "unsheltered", "label": "Reported · Confirmed by county officials",
   "headline": "Washoe County's new plan for people living outside",
   "condensed": """On Wednesday, Washoe County's housing director, Travis Sandefur, gave the Reno City Council three priorities for helping unsheltered people: a regional outreach program, respite care for people with complex physical and mental health needs, and help finding and keeping housing.

The plan includes "15 to 20 interim beds for 90 days." Sandefur said "almost 50%" of the people they serve are over 55, and that the county helped 544 people move from shelters into permanent housing in 2025.""",
   "full": [
    ("What isn't known yet", """The cost, how it will be paid for, start dates and where the interim beds will be weren't in KOLO's report. Grant Denton of the Karma Box Project also spoke; his remarks weren't detailed in the summary read."""),
   ],
   "sources": ["KOLO-TV, Dec 3, 2026, 5:34 p.m. PST"]},

  {"id": "outage", "label": "Reported · Corrected by NV Energy",
   "headline": "Not a transformer fire after all: what darkened downtown Reno",
   "condensed": """About 3,400 NV Energy customers in downtown Reno and the Idlewild area lost power around 4:30 p.m. on Tuesday, December 1, and the Washoe County courthouse was evacuated. First reports called it a transformer fire. NV Energy later said a recloser failed, a kind of automatic circuit switch, causing arcing and damage. Power was back within about two hours, and no one was hurt.""",
   "full": [
    ("Details", """MyNews4 put the count at "about 3,424 customers"; 2News said "more than 3,000," with "nearly 2,400" restored by 6:15 p.m. Reno Fire also rescued people from a stuck elevator. The Ward 3 neighborhood advisory board meeting was canceled; the next one is Tuesday, January 5. Why the recloser failed hasn't been reported."""),
   ],
   "sources": ["MyNews4 (KRNV), Dec 2, 2026, updated 3:40 p.m.", "2News (KTVN), Dec 2, 2026, with updates"]},

  {"id": "springs", "label": "Reported · Sheriff's office",
   "headline": "Deputies ask for tips in a Spanish Springs death",
   "condensed": """The Washoe County Sheriff's Office is asking for help after a person was found dead on Dolores Drive in Spanish Springs at about 1:30 p.m. on November 27, after a report of a battery with a deadly weapon. The person hasn't been identified. Anyone with information can call the Detective Division at 775-328-3320 or Secret Witness at 775-322-4900, case WC26-6475.""",
   "full": [],
   "sources": ["This Is Reno, from a Washoe County Sheriff's Office release, December 2026"]},
 ],
}
HOME["stories"].append(
  {"id": "aroundtown", "label": "Briefly",
   "headline": "Also around town",
   "condensed": """The Reno City Council approved a housing project in Midtown. The Atlantis and Tamarack casinos are pushing back on the proposed Reno City FC soccer stadium complex. The Washoe County School District denies wrongdoing in a lawsuit by the mother of a student abused by a former employee. Governor Ford has set the date of his State of the State address. These are headlines from KOLO; Spindle will follow up where they develop.""",
   "full": [],
   "sources": ["KOLO-TV homepage headlines, Dec 1 to Dec 4, 2026", "Fox Reno (KRXI) headline on the WCSD lawsuit"]})

SHOP = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "stories": [
  {"id": "recycling", "label": "Reported · Industry and analyst figures",
   "headline": "Too many shredders, not enough scrap: battery recycling's awkward middle years",
   "condensed": """Germany's cylib agreed on November 24 to buy BASF's battery recycling business in Europe and North America, including its black mass plant in Schwarzheide, Germany, with closing expected in mid-2027. It's the latest sign of consolidation in an industry built ahead of its supply.

Mobility Global counts 4.2 million metric tons of lithium-ion recycling capacity worldwide in 2025, against only 670,000 tons of batteries discarded, and expects overcapacity of about four times through 2030, per Nikkei Asia.""",
   "full": [
    ("The numbers", """China makes over 80% of EV batteries and holds roughly 80% of recycling capacity, per the same Nikkei Asia report (republished by KrASIA, November 7). LFP chemistry made up over 55% of EV batteries last year, up five percentage points from 2024, per the IEA. LFP holds no nickel or cobalt, which makes it less valuable to recycle. The Federal Reserve Bank of Dallas counted about ten US battery plants canceled or stalled as of the end of fiscal 2025."""),
    ("Who's moving", """BASF had already suspended recycling plants planned in Spain and Canada before selling to cylib. Germany's innovation agency SPRIND took an undisclosed stake in cylib on November 18. Altilium, Marubeni and POSCO HY Clean Metal signed a non-binding letter of intent on November 26 to supply mixed hydroxide precipitate (MHP), a nickel-cobalt intermediate. Li-Cycle filed for bankruptcy in 2025."""),
   ],
   "analysis": """Overcapacity is a timing problem more than a demand problem. EV packs from the late 2010s and early 2020s haven't reached end of life in volume yet, so recyclers outside China are living on production scrap and waiting. The ones that survive will be the ones with cheap capital and refining, not just shredding. You know this business better than I do, so treat this as the outside view. Confidence: moderate.""",
   "sources": ["The EV Report, battery recycling archive, Nov 18 to Nov 26, 2026", "KrASIA, Nov 7, 2026, republished from Nikkei Asia"]},
 ]}

UPNORTH = {
 "name": "Up North", "writer": "Corny Fieldstone",
 "intro": "McHenry County, including Woodstock and Bull Valley.",
 "stories": [
  {"id": "mchenry", "label": "Reported · Northwest Herald",
   "headline": "Woodstock's levy ticks up, and the county hits pause on data centers",
   "condensed": """Woodstock's city council raised its property tax levy 2.7%, the state's inflation cap, to a projected $13,564,832, passing it without discussion on Tuesday, December 1. On a $250,000 home with 5.5% assumed value growth, the city's share goes from $1,218.64 to $1,249.98, up $31.34.

Last month the McHenry County Board approved a year-long moratorium on data centers (November 22) and narrowly approved battery storage at two solar farms (November 24), its first such votes since new state rules took effect this summer.""",
   "full": [
    ("Also", """Illinois lawmakers moved a bill on Thursday aimed at keeping the Chicago Bears in the state. Statewide data center negotiations broke down in the fall veto session, Capitol News Illinois reports. Dunham Township property owners have 30 days from late November to appeal their assessments."""),
   ],
   "sources": ["Northwest Herald, Dec 2, 2026 (Woodstock levy)", "Shaw Local McHenry County Board tag page, items Nov 19 to Nov 24, 2026", "Shaw Local McHenry County front headlines, Dec 2 and Dec 3, 2026"]},
 ]}

OPINION = {
 "name": "Opinion and Analysis", "writer": "Constance Steelman",
 "stories": [
  {"id": "op-preempt", "label": "Opinion · Two views, fairly summarized",
   "headline": "Fifty labs of democracy, or one rulebook? The best case for each side of the AI law fight",
   "condensed": """Should Washington write one set of AI rules that overrides the states, or set a floor that states can build on? Here is each side as its best advocate would put it. I don't pick a winner on this page; that's what the analysis box is for, and it's labeled.""",
   "full": [
    ("The case for one national rulebook", """AI models are built once and shipped everywhere. Fifty different state rules would make every developer write fifty compliance plans, which big companies can afford and startups can't. The administration's position, set out in Executive Order 14365, is that state laws that burden AI should be challenged in court, and a Justice Department task force exists for that purpose. Supporters argue that national security, including the competition with China, is federal business, and that a patchwork would slow American labs while rivals move freely."""),
    ("The case for a floor, not a ceiling", """States are where the harms show up first: chatbots and children, deepfakes, data centers straining local power. Congress has passed little on AI, and a federal law that wipes out state rules without replacing them leaves people unprotected. Incoming Democratic leaders, with Republicans like Utah's Celeste Maloy working alongside them, want federal law to set minimums that states can add to. The privacy group EPIC argues that a president can't erase state laws by executive order at all. As Rep. Ted Lieu put it: "There's no way in hell that we're going to preempt states on AI regulation." """),
    ("Where they actually agree", """Both sides say they want baseline safety rules and want the US to lead. The real fight is over who gets the last word when a state wants to go further."""),
   ],
   "analysis": """The floor approach has more momentum after the midterms, and a bipartisan bill would make it hard to argue against. The administration's strongest card is the courts, not Congress. If the task force wins an early case, the floor approach gets much harder. Confidence: low to moderate, since none of the bills exist in final text yet.""",
   "sources": ["AI Brief, Dec 1, 2026, citing Bloomberg Government", "Broadband Breakfast, Nov 29, 2026, updated Dec 3", "The Brief, Dec 2, 2026"]},
 ]}

EDITION["sections"] = [AI, NATION, HOME, SHOP, REDBIRD, BACKHOME, UPNORTH, OPINION]

EDITION["front"] = [
 {"id": "crypto", "brief": "Eight tech companies, Anthropic among them, say encryption needs updating as soon as possible after an NSA warning about AI. Bitcoin fell nearly 14% on Thursday."},
 {"id": "lockout", "brief": "MLB locked out its players early Wednesday over a salary-cap fight. Opening Day on March 24 is in doubt, and the Cardinals' off-season is frozen."},
 {"id": "sparks", "brief": "Tonight, 6:30 to 7 p.m. on Victorian Avenue, with free hot chocolate. The Hometowne Parade runs Saturday, 1 to 2:30 p.m."},
 {"id": "snow", "brief": "Westbound I-80 traffic is being held as snow falls, and Reno is preparing for heavy snow and possible flooding."},
 {"id": "nvidia", "brief": "Jensen Huang told senators Nvidia chips were smuggled overseas. More hearings are set for December 9 and 17."},
 {"id": "iran", "brief": "Iran says a tanker hit a mine leaving Hormuz by an \"unauthorized\" route. That is Iran's account so far."},
 {"id": "ukraine", "brief": "At least four people were killed in a Kyiv shopping center, the city's mayor confirmed."},
]

EDITION["colophon"] = """**Edition No. 1.** Written by Claude between about 1 and 2 a.m. Pacific on Friday, December 4, from the pages listed below. Every page was read by Claude; none was paid for or logged into.

**What's thin, and why.** Several stories rest on daily roundups (Just Security, The Standard, The Neuron) rather than the original reporting they summarize. Future editions should read more originals. Some local items are headlines only and say so. Two AI digests for December 4 couldn't be fetched.

**Left out on purpose.** Reports that the president may replace Defense Secretary Hegseth: he denies it, and the reporting relies on anonymous sources with no decision attached. A WMO climate figure that looked wrong in the summary read. A death toll in Nepal (5,366, per its disaster authority) that the summary didn't explain; it will get a proper story once I've read the original.

**The Pulse** is missing today. Hacker News isn't connected yet, and Bluesky and Reddit are on hold.

**Corrections:** none yet."""

EDITION["pages_read"] = [
 "Just Security, Early Edition, Dec 3, 2026",
 "The Standard (Hong Kong), Morning Recap, Dec 4, 2026",
 "Daily Digest archive, Dec 4, 2026 (headlines)",
 "The Neuron, AI digest, Dec 3, 2026",
 "Unite.AI, Qwen4-35B-A3B, Dec 3, 2026",
 "AI Brief, Dec 1, 2026",
 "The Brief, Dec 2, 2026",
 "Broadband Breakfast, Nov 29, 2026 (updated Dec 3)",
 "AP via ABC30, MLB lockout, Dec 1 to 2, 2026",
 "MLB.com Cardinals news, Dec 2, 2026, and Nov 11, 2026",
 "City of Sparks parade page, 2026",
 "KOLO-TV homepage and Dec 3 story on unsheltered services",
 "MyNews4 and 2News, Reno outage, Dec 2, 2026",
 "This Is Reno, Spanish Springs investigation",
 "City of Waterloo news page; Republic-Times headlines",
 "Northwest Herald and Shaw Local McHenry County pages",
 "The EV Report recycling archive; KrASIA/Nikkei Asia, Nov 7, 2026",
]
