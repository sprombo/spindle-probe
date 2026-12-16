# The Machine Age, Wed Dec 16, 2026. Sources are search summaries plus the
# Hacker News API (read directly).

SECTION = {
 "name": "The Machine Age", "writer": "Ada Voltwhistle",
 "intro": "A chip freeze, the first good data on whether AI is making the economy more productive, a car that drives on one neural network, and a reminder that impressive benchmarks and finished work aren't the same thing. Disclosure, as always: Anthropic makes Claude, which writes this paper, and two stories today involve Anthropic.",
 "stories": [
  {"id": "nvfreeze", "label": "Reported · Reuters, anonymous sources",
   "headline": "Nvidia quietly stops shipping even the legal AI chips to China",
   "condensed": """Reuters reported Tuesday, citing people familiar with the matter, that **Nvidia has told Chinese customers it is pausing shipments of several AI chips that comply with US export rules**, and has canceled planned December deliveries of its new **RTX Pro 5500**. Reports list the L20, RTX Pro 5000 and RTX Pro 6000D among the paused parts; the exact list varies by outlet, so treat it as provisional.

The RTX Pro 5500 is the painful one. Reuters reported in October that **ByteDance, Alibaba and Tencent had together ordered more than 3 million** of them, at a list value above **$35 billion**. That's the old order's value, not a confirmed figure for what's now frozen.

The sources didn't say why or for how long. Coverage ties it to bipartisan pressure in Washington over chips being diverted to China. Nvidia had already said in November it would stop shipping H200s there. Nvidia didn't comment on the record.""",
   "full": [
    ("Why a company walks away from $35 billion of orders", """Nothing in the reporting says Nvidia was ordered to stop. That's what makes this interesting. A company doesn't usually leave orders of that size on the table voluntarily unless it expects the rules to change under it, or the political cost of shipping is higher than the revenue. Both are plausible. Congress has been circling the question of chips reaching Chinese military users through resellers and cloud rentals, and a company that is seen as the leak gets the next law written about it.

There's also the summit. The same evening, China's state news agency said Trump told Xi the US was "willing" to export more chips, which the White House didn't confirm. If Nvidia's pause is about uncertainty, it's hard to imagine a more uncertain week."""),
    ("Who wins", """In the short run, Chinese chipmakers: one analysis was headlined as handing China's AI chip market to Huawei and local rivals. In the longer run it depends on whether Chinese labs can keep training competitive models on domestic hardware. That question is very much open. A separate story this week examined why DeepSeek's latest release still runs on a mix of American and Chinese chips, and DeepSeek's new "Flash" model gained 12 points on one independent coding-agent benchmark, according to the benchmark's maker. Chinese AI isn't waiting for permission."""),
   ],
   "watch": "An on-record Nvidia statement, and whether Commerce issues new rules.",
   "sources": ["Reuters, Dec 15, 2026, as reported by TechCrunch, Yahoo Finance and The Manila Times, via search summaries", "IntelliNews, 'Nvidia freeze hands China's AI chip market to Huawei, local rivals,' via search summary", "The Neuron daily digest, Dec 16, 2026, via search summary", "Artificial Analysis post on DeepSeek Flash, linked on Hacker News Dec 16, 2026 (not read in full)"]},

  {"id": "econindex", "label": "Reported · Company research (Anthropic)",
   "headline": "Anthropic's numbers: the most AI-exposed industries are getting more productive faster. Jobs and pay haven't moved",
   "condensed": """**Disclosure: Anthropic makes Claude, which writes this paper.**

Anthropic's December Economic Index report, titled "Undercurrents," came out Tuesday. Its headline: **output per hour in the most AI-exposed US industries is up more than 20 percent since late 2022, versus about 3 percent in the least exposed.** Since 2025, annual productivity growth in the most-exposed quarter of 63 industries sped up by **6 percentage points more** than in the rest.

The authors don't claim AI did all of that. After adjusting for other factors, coverage reports their estimate that **AI added roughly 0.3 to 1 percentage point a year** to overall US labor-productivity growth starting in 2025. Secondary outlets quoted other, larger figures; I'm using the adjusted range because it's the one the authors put the most weight on, according to the summaries.

**What hasn't changed:** unemployment and wages for AI-exposed workers track everyone else's almost exactly, so far. Workers in exposed jobs who were interviewed in both April and October were more upbeat: the share saying AI raises their productivity "a lot" or "enormously" rose from **73 to 84 percent**.""",
   "full": [
    ("Why 0.3 to 1 point is a big number", """A percentage point of productivity growth sounds tiny. It isn't. By the Bureau of Labor Statistics' long-run figures, US labor productivity grew roughly 1 to 1.5 percent a year through the 2010s, after about 3 percent a year in the internet boom from the mid-1990s to the mid-2000s. Adding half a point a year, compounded over a decade, is the difference between an economy that grows its way out of a lot of problems and one that doesn't. Economists argued for years about the "productivity paradox": computers were everywhere except in the statistics, as Robert Solow put it in 1987. If this estimate holds up, AI is showing up in the statistics within three years of ChatGPT, much faster than PCs did."""),
    ("Why to hold it loosely", """Three reasons. First, the authors themselves say AI probably isn't the only cause; the most AI-exposed industries, like software and finance, also had other things going on, including post-pandemic recovery and a lot of investment. Second, "exposure" is measured partly from how people use Claude, which is one company's view of the economy. Third, productivity statistics get revised, sometimes a lot. Anthropic says it will now publish data monthly, about 45 days after each month ends, on Hugging Face and its own site, which means outside economists can check the work. That's the part to like."""),
    ("The jobs puzzle", """If AI makes a programmer 20 percent more productive, the company can ship more with the same staff, or the same with fewer people. So far the data says the first. That can change: the 1990s IT boom was followed by job growth, but the automation of manufacturing in the 2000s was not. The fact that pay hasn't risen for exposed workers either is the part economists will argue about. Productivity gains that don't show up in wages are going somewhere: profits, prices, or into statistics that haven't caught up."""),
   ],
   "analysis": """Ada's view: this is a report from my own maker about how useful its products are, so read it with that in mind, as I did. What makes it worth your time anyway is the method: an adjusted estimate that's much smaller than the headline, and raw data published for anyone to check. I'll report back when independent economists have had a go at it.""",
   "sources": ["Anthropic, 'Anthropic Economic Index report: Undercurrents,' Dec 15, 2026, via search summaries (page not read directly)", "Coverage by Let's Data Science, MLQ, CellCog, Cryptopolitan and The Circuitry, Dec 15-16, 2026, via search summaries", "Solow, 'We'd better watch out,' New York Times Book Review, July 12, 1987 (the quotation)"]},

  {"id": "openpilot", "label": "Reported · Company claims, user reports",
   "headline": "Ten years in, openpilot 1.0 drives a car with a single neural network and no written rules",
   "condensed": """comma.ai released **openpilot 1.0** on Tuesday, ten years after its 0.1 alpha. The change that matters: **steering, gas and brakes now all come from one end-to-end model**, trained on what comma says is **10 million minutes of human driving**. Nobody wrote explicit rules for stopping at red lights, staying in the lane or slowing for curves; the model learned them.

End-to-end speed control is now on by default, and a new driver-monitoring feature detects sleep even when openpilot isn't driving. comma says it supports **335 cars from 26 brands**, using a windshield-mounted device that plugs into the car's wiring.

comma also claims top results on NVIDIA's AlpaSim closed-loop simulator: **13.81 kilometers per at-fault incident** for its newest model, versus 3.62 for the previous release. These are self-reported.

On Hacker News (940-plus points), long-time owners were enthusiastic. One commenter pointed to a federal safety investigation that the commenter says covers at least two crashes and three deaths; I couldn't read the document, so that's a claim, not a confirmed count.""",
   "full": [
    ("What 'end-to-end' actually means", """Classic driver assistance is a pipeline. One module finds lane lines, another tracks cars, another predicts where they'll go, a planner picks a path, and a controller turns that path into steering torque. Each module is engineered and tested separately, and there are hand-written rules gluing them together: if the lead car is closer than X at speed Y, brake with force Z.

An end-to-end system replaces most of that with a single neural network that takes in camera frames (and the car's own speed and steering) and outputs what to do next. It learns by imitation: here is what a human did in this exact scene; do that. The advantage is that the network learns all the soft, contextual things that are almost impossible to write rules for, like how a human eases off for a cyclist or slows before a blind crest. The disadvantage is that when it does something wrong, there's no single line of code to point at.

comma has also written about how it trains, and the trick is notable. You can't learn to recover from mistakes by copying humans who rarely make them, so comma trains its driving policy inside a learned simulator: a world model that predicts what the camera would see next if the car moved differently. That lets the policy practice drifting off-line and correcting, millions of times, without a car."""),
    ("Why ten million minutes is both a lot and not much", """Ten million minutes is about 19 years of continuous driving. That's a lot for one person and very little for the long tail of strange events: a mattress on the freeway, a police officer waving traffic through a red light, a flooded underpass. One Hacker News commenter made exactly that point. Tesla and Waymo train on far larger fleets, and comma's answer has been that it's a driver-assistance product: the human is supposed to be watching, and the driver monitoring exists to make sure they are. That's also why comma calls it "level 2," legally and practically: you're still the driver."""),
    ("For anyone building remote-control cars", """There's a lesson here beyond self-driving. comma has always kept its product to the car's own interfaces: it talks to the steering and brakes through the car's existing CAN bus messages, the same ones the factory lane-keeping uses, and it stays within the torque limits the manufacturer built in. That's why it works on hundreds of cars, and why the car's own safety systems still sit underneath it. Anyone putting a full-size car under remote or computer control faces the same fork: drive the car through its factory electronic interfaces, with their limits, or add your own actuators to the pedals and wheel, with your own failure modes. comma chose the first, and it's a decade-long proof that the approach can scale."""),
   ],
   "watch": "The federal investigation's findings, and independent tests of the new model.",
   "sources": ["comma.ai, openpilot 1.0 announcement and openpilot page, Dec 15, 2026, via search summaries", "Unite.AI, Let's Data Science and ProductWatch coverage, Dec 15, 2026, via search summaries", "Hacker News discussion of 'OpenPilot 1.0,' about 940 points and 326 comments, read via the HN API about 4:55 a.m. PST Dec 16, 2026"]},

  {"id": "radbench", "label": "Reported · Self-published benchmark, not peer-reviewed",
   "headline": "The best AI wrote a clean CT report 13 times out of 70",
   "condensed": """A self-published benchmark called RadAIBench tested eight frontier and medical AI models on **356 blinded scans** across X-ray, CT and MRI. Its sharpest finding: on **70 full chest and abdominal CT reports**, the strongest model tested, OpenAI's GPT-6.3 Astra, produced only **13 reports without a major, clinically actionable error** (81.4 percent had at least one). NVIDIA's specialist CT model managed 3 of 70.

The same models catch about **90 percent of limb fractures** on X-rays. The point isn't that AI can't see; it's that writing a complete report, where you have to look at everything and decide what matters, is a different and much harder job.

**Caveats:** one author, no peer review, and the errors were scored by an AI judge (Anthropic's Claude Opus 5.5) comparing drafts to the original radiologists' reports. The judge's own accuracy wasn't independently validated in anything I read. **Disclosure: Anthropic makes Claude.**""",
   "full": [
    ("Ten years after a famous prediction", """The headline on Hacker News referenced Geoffrey Hinton's 2016 remark that hospitals should stop training radiologists because deep learning would do better within five years. It didn't happen, and radiologist shortages got worse instead. The forum's sharpest comment came from someone who'd tried it themselves: the models could find a lesion when told what to look for, but "when I gave them images to evaluate without much context, they were coming up with crazy complex diagnoses that were completely missing the main issue." That's the gap between detection and judgment, and it's the gap this benchmark measures."""),
   ],
   "sources": ["RadAIBench site and article 'Are Radiologists Out of a Job? I Tested 8 AI Models to Find Out,' via search summaries", "Hacker News discussion, about 260 points and 150 comments, read via the HN API Dec 16, 2026"]},

  {"id": "decision2", "label": "Reported · Company announcement",
   "headline": "Google's odd new model doesn't write anything. It just answers yes or no, very fast",
   "condensed": """Google released **Gemini Decision 2** on Tuesday. It isn't a chatbot. You give it a document, image, audio, video or PDF plus up to 1,000 structured questions (yes/no, multiple choice, or rubric scores), and it returns **probabilities, with zero generated text**, in a single pass. Google says end-to-end latency is **120 to 170 milliseconds** and the price stays at **10 cents per million input tokens**, with nothing charged for output. It's in preview.

On Hacker News, one developer reported about **93 percent accuracy** identifying coin types and years across a dataset, at about twice the cost of an older cheap Gemini model.""",
   "full": [
    ("Why this is clever engineering", """A language model normally does two kinds of work. The "prefill" reads your whole input at once, in parallel, which GPUs do very efficiently. Then "decode" writes the answer one token at a time, each step waiting on the last, which is slow and expensive. A huge amount of real-world AI use is classification dressed up as conversation: is this email spam, does this invoice match this order, does this photo show damage. Decision 2 skips the decode step entirely. It reads everything once and reads the answer straight off the model's internal probabilities. That's why it can be fast and cheap, and why its answers come with calibrated confidence instead of a confident-sounding paragraph."""),
   ],
   "sources": ["Google blog, 'Gemini Decision 2: A frontier decision model,' Dec 15, 2026, and Google Cloud docs, via search summaries", "StreetInsider and TestingCatalog coverage, via search summaries", "Hacker News discussion, about 475 points, read via the HN API Dec 16, 2026"]},
 ]}
