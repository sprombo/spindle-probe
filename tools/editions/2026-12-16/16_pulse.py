# The Pulse. Read-only snapshot of the Hacker News front page and top comments,
# taken about 4:52 to 5:00 a.m. Pacific, Dec 16, 2026, via the public HN API.

SECTION = {
 "name": "The Pulse", "writer": "Murmur McGillicuddy",
 "intro": "What the engineers on Hacker News argued about overnight. I read the front page and the top comments, not most of the linked articles, so this is forum talk: people's claims, not checked facts. Points are upvotes. Several of today's biggest threads (the iPhone bug, openpilot, the open-weights petition, the radiology benchmark) are covered in the AI pages; here's the rest.",
 "stories": [
  {"id": "pulse-rtings", "label": "Forum talk · Hacker News, about 785 points",
   "headline": "TVs that know when they're being tested: a review site finds its own name in the firmware",
   "condensed": """RTINGS, the TV review site, published a video showing that firmware from **LG, Samsung, TCL and Hisense** contains references to RTINGS's own test patterns. Coverage split the findings by brand. LG's G6 OLED reportedly recognized the brightness pattern of RTINGS's judder test, and the fix vanished when the background changed to gray; a December 1 LG update now fixes judder on real content and drops the RTINGS reference there. RTINGS said Samsung's fix worked on ordinary video and found no cheating there.

The top comment asked the obvious: "Few cheats will ever rise to Dieselgate notoriety, but now I have to wonder just how many metrics have been secretly gamed over the years."

The best one came from someone describing how consumer electronics firms work: when a review flags a problem, a dedicated task force gets a branch to fix that exact issue, and since RTINGS's tests are so specific, "they get their own task-force," so the code ends up named after the reviewer. Not necessarily evil; sometimes just literal.""",
   "full": [
    ("Goodhart's law, in a TV", """The economist Charles Goodhart's observation, usually paraphrased as "when a measure becomes a target, it ceases to be a good measure," is the engineering law behind this whole story. A test pattern is a proxy for real video. Optimize for the proxy hard enough and you get a TV that's good at the proxy. Volkswagen's diesel software in 2015 did the same thing deliberately, detecting the steering and speed pattern of an emissions test. AI benchmarks have the same problem, which is why today's radiology story matters: the models ace narrow tests and stumble on full reports. RTINGS's fix is the right one, and the one benchmark makers keep relearning: change the test, quietly, often."""),
   ],
   "sources": ["Hacker News, 'Rtings discovers TV firmware mentioning their name, used to cheat during testing,' read via the HN API Dec 16, 2026", "OC3D, VideoCardz, Yahoo Tech and MLQ coverage, via search summaries"]},

  {"id": "pulse-ecdlp", "label": "Forum talk · Hacker News, about 145 points; unreviewed paper",
   "headline": "A paper claims a faster way to break elliptic-curve cryptography. The experts say: serious, but not yet a threat",
   "condensed": """A preprint posted Wednesday, by an author named Kaiyi Zhang, claims an algorithm for the **elliptic curve discrete logarithm problem in "L[1/2]" time**, meaning faster than exponential. That problem is the math lock behind most of the internet's key exchange and digital signatures, Bitcoin included. One commenter noted the paper says it hasn't been reviewed by humans, but was shared by the author's former PhD supervisor.

The calmest voice was the security engineer Thomas Ptacek: "Everyone is taking this paper seriously. Nobody yet knows for sure whether this is The Attack." The constant in the bound as written, he said, puts the crossover point against today's best attack "past any plausible amount of compute you could apply." Shop Talk explains what all that means.""",
   "full": [],
   "sources": ["Hacker News, 'Elliptic Curve Discrete Logarithms in L[1/2] Time,' read via the HN API Dec 16, 2026"]},

  {"id": "pulse-phones", "label": "Forum talk · Hacker News, about 430 points",
   "headline": "A teacher says he solved phones in class, and 333 comments argue about whether a ban would've been simpler",
   "condensed": """A high school teacher wrote a post titled "I don't want to brag, but I solved" the cell-phone problem in his classroom, by getting students' buy-in rather than just banning phones. A commenter quoted the line that seemed to matter most: "Apparently, what they needed most was a speech that said 'do what I do,' not just 'do what I say.'"

The thread split predictably. One side: the UK just banned phones in classrooms outright, "one of the rare wins when it comes to banning stuff." The other: a ban was never realistic, because kids always passed notes and gossiped. And a parent's view: "We, the parents, should not give our children smart phones. We know the dangers, we are the addicts." That parent's family gave a first phone at 12, "the cheapest, simplest, least cool device we could get."

You're reading this on a Kindle instead of a phone, so you know which side the paper's on.""",
   "full": [],
   "sources": ["Hacker News, 'I figured out how to handle cell phones in my classroom,' read via the HN API Dec 16, 2026"]},

  {"id": "pulse-cheap", "label": "Forum talk · Hacker News, about 300 points",
   "headline": "'AI was cheap until we couldn't work without it,' and the best one-line rebuttal",
   "condensed": """An essay argued that companies have built so much of their work around AI that rising prices will catch them out. The top comment reframed it in economics: "AI looked cheap when we thought that we could spend $10 and produce something worth $100. It doesn't look so cheap once we realized that anyone can produce that thing for $5 now so it's not worth $100 anymore." An optimist replied that costs will "asymptotically approach the cost of the electricity and hardware." Both are describing the same thing: when a capability gets cheap for everyone, its value moves to whatever's still scarce.""",
   "full": [],
   "sources": ["Hacker News, read via the HN API Dec 16, 2026"]},

  {"id": "pulse-go", "label": "Forum talk · Hacker News, about 460 points",
   "headline": "The Go programming language sets a rule for AI-written code: understand it before you send it",
   "condensed": """The Go project posted a policy for contributions in the age of AI: it will "expect that contributors have self-reviewed and fully understand their contributions before asking project maintainers to review their code or bug reports." Commenters called it "very lenient and reasonable," and one noticed a split forming between foundational open-source infrastructure, which is getting more careful, and consumer apps where "nobody looks at the code." That commenter wondered whether those become "two completely different disciplines" in the long run.""",
   "full": [],
   "sources": ["Hacker News, 'Go Contributions in the LLM Era,' read via the HN API Dec 16, 2026"]},

  {"id": "pulse-small", "label": "Forum talk · Short takes",
   "headline": "Small things worth a minute: messages by sound, and why closing hospitals saved lives",
   "condensed": """**Undertone** (Show HN): an app that sends encrypted messages between two nearby phones using **near-ultrasonic sound**, no network needed. A commenter pointed to a 2014 project, Quietnet, that did the same over a laptop speaker. Data over audio is how dial-up modems worked; it's slow, short-range and a lovely teaching tool.

**Hospital closures**: an American Economic Review paper reported that closures cut patient mortality on average by shifting patients to better hospitals. The sharpest comment: "'but the effect varies wildly' is doing a lot of work here," because closing a rural hospital four hours from the next one is a different thing from closing the weakest of four in a city. Another noted Germany now bars hospitals from doing complex procedures they don't do regularly, since teams that do something a few times a year make more mistakes than teams that do it daily.""",
   "full": [],
   "sources": ["Hacker News front page and comments, read via the HN API about 4:52 to 5:00 a.m. PST Dec 16, 2026"]},
 ]}
