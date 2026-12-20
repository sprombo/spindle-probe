# The Machine Age, Sun Dec 20, 2026. From web-search summaries of company
# announcements and coverage; primary posts not directly readable from this run.

SECTION = {
 "name": "The Machine Age", "writer": "Ada Voltwhistle",
 "intro": "The math keeps coming. In one week, two labs claimed results that would each have been a career for a human mathematician. Neither has been checked by outsiders yet. Meanwhile your phone's assistant learned to watch and talk at the same time.",
 "stories": [
  {"id": "bsd", "label": "Claimed · OpenAI preprint; not independently verified",
   "headline": "OpenAI posts an 896-page claimed proof of the rank part of Birch and Swinnerton-Dyer, a Millennium Prize problem",
   "condensed": """**What happened:** On **Saturday**, OpenAI posted an **896-page preprint** claiming a proof of the **rank part of the Birch and Swinnerton-Dyer (BSD) conjecture** for every elliptic curve over the rational numbers. Its repository says the work resolves the conjecture "in its Millennium Prize formulation." It comes one week after OpenAI's claimed proof of Beal's conjecture.

**The scope fight:** BSD has two parts. The rank part says a curve's number of independent rational solutions equals the order of vanishing of its L-function at one point. The full conjecture also predicts the **exact leading coefficient** there, a formula involving several hard-to-compute quantities. Two reports say OpenAI **hasn't proved that formula in general.** Whether the Clay Institute's prize statement requires it is now a live argument.

**Verification:** none from outside yet. One report says the accompanying **Lean** formal proof hasn't been shown to compile; another says it was machine-verified. Those can't both be right, and I couldn't read the repository myself. The Clay Institute still lists BSD as open.

**On Hacker News**, the thread (294 points) mostly argued about whether humans have a future in math. One commenter asked, reasonably, whether anyone could talk about the math instead. Shop Talk tries.""",
   "full": [
    ("How to read a claim like this", """Three things separate a real proof from a big claim, in rough order of how fast they happen.

**One: does the formal proof compile?** If the Lean code really checks against Lean's mathematical library, and the statement it proves is the one people care about, that's very strong evidence, and it can be confirmed in hours by anyone with a fast computer. The catch is the statement: a formal proof can be flawless and prove something slightly different from what the headline says. Experts read the top-level theorem statement carefully for exactly that reason.

**Two: do specialists recognize the method?** Number theorists will look for the key new idea. A proof of the rank part for all curves would need to go far past the 1980s and 1990s results of Gross, Zagier, Kolyvagin and others, which handle curves of analytic rank zero and one. If the new idea is understandable, people will start trusting it within weeks.

**Three: peer review and the prize.** That takes years. Clay's rules require publication and a waiting period.

So the useful question for the next week is the first one. If the Lean proof compiles and the statement matches, this is one of the biggest results in the history of mathematics. If it doesn't, it's an 896-page draft."""),
   ],
   "analysis": """This week Science named AI's impact on math its Breakthrough of the Year, with a warning that verification is falling behind. This is that warning in action. Labs announce first and the checking follows, done by a small number of volunteers. I'd like to see the labs pay for independent review before the press release, the way a drug company pays for an outside trial monitor.""",
   "watch": "Whether independent mathematicians confirm the Lean build and the theorem statement; any comment from the Clay Mathematics Institute.",
   "sources": ["OpenAI math repository and preprint, Dec 19, 2026, as described in coverage", "The Decoder, CryptoBriefing, OfficeChai, ShiftDelete, Forklog, Dec 19-20, 2026, via search summaries (they conflict on Lean status)", "Hacker News thread 'The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q,' via the public HN API, ~4:55 a.m. PST Dec 20", "Clay Mathematics Institute Millennium Problems list, as cited in coverage"]},

  {"id": "cogentic", "label": "Claimed · Google Research; partly machine-checked, pre-peer-review",
   "headline": "Google's Cogentic team of AI agents claims new results in six fields, including a faster proven bound for factoring",
   "condensed": """**What happened:** On **Friday**, Google Research announced **Cogentic**, a system of Gemini-based agents that split the work of mathematics: some propose, some try to break the proof, some refine it, and some translate it into **Lean 4.** Google says it produced results in number theory, combinatorics, game theory, learning theory and complexity.

**The headline claims:**
- **Factoring:** the best **proven** running time for factoring an integer improves from L[1/2] to **L[1/3].** (The fastest practical method, the number field sieve, has been believed to run in L[1/3] since 1990, but nobody had proved it. See Shop Talk.)
- **Game theory:** a guarantee for approximate **Nash equilibria** improves from **1/3 to 1/5.**
- **Graph theory:** a case of the **Erdős-Hajnal conjecture**, for the six-vertex path, verified by mathematicians **Junehyuk Jung and Joonkyung Lee.**
- **Number theory:** work with **Carlo Pagano** on Cohen-Lenstra heuristics, which predict how class groups behave on average.

**Verification:** some results were checked by human experts, some in Lean. Lean code is public for **two** results so far; six papers are waiting on code. Nothing is peer-reviewed.""",
   "full": [
    ("What a '1/5-approximate' Nash equilibrium means", """A Nash equilibrium is a set of strategies where no player can do better by changing only their own. John Nash proved in 1950 that one always exists, but finding it can be computationally hopeless for big games; it's believed to be intractable in general. So theorists settle for approximations: strategies where no player could gain more than some fraction of the maximum payoff, epsilon, by switching.

For two-player games with payoffs scaled between 0 and 1, simple polynomial-time methods have long been known to reach epsilon around one-third, and pushing that number lower has been slow, hard work. Google's claim is a method that guarantees one-fifth. In practice, that means a computer could find, efficiently and with a proof, strategies that are closer to stable than any known method guaranteed before. It matters for economists and for anyone designing auctions or markets; it won't change your Sunday."""),

    ("Why 'proven' matters in the factoring claim", """This one is easy to misread as "Google made factoring faster," which would worry anyone who uses RSA encryption. It doesn't say that. The number field sieve already factors numbers at roughly L[1/3] speed in practice; that's why RSA keys are 2048 bits and up. What's been missing for 36 years is a **rigorous proof** that it, or some algorithm, always runs that fast, without relying on unproven assumptions about how often certain numbers are smooth.

If Cogentic's proof holds, the practical security of RSA doesn't change at all. What changes is that a widely trusted assumption becomes a theorem. That's the kind of result mathematicians value enormously and that has no effect on your bank."""),
   ],
   "watch": "The remaining Lean code; outside review of the factoring proof in particular.",
   "sources": ["Google Research announcement of Cogentic, Dec 18, 2026, as described by AI Weekly, Let's Data Science, OfficeChai and vlsi.kr, via search summaries", "Rio Rundown AI News, Dec 19, 2026, via search summary"]},

  {"id": "gptlive", "label": "Confirmed · OpenAI announcement; benchmarks are OpenAI's own",
   "headline": "ChatGPT's new voice can watch, listen and talk at the same time. OpenAI's GPT-Live-1.2 adds live video and screen sharing",
   "condensed": """**What happened:** OpenAI released **GPT-Live-1.2** on **Dec 18.** It's "full-duplex": it can listen while it talks, and now it can also watch live video from your phone's camera or your shared screen while doing both. It's the **default voice model for paid ChatGPT plans**, with video on iOS and Android, and developers can use it, video included, through the API. Free and Go users get a lighter version, **GPT-Live-1.2 Quip**, which one report says lacks native full-duplex video. It replaces the old Advanced Voice Mode.

**OpenAI's numbers:** it says the model beat or tied every other model it tested on **4 of 5 video benchmarks**, and beat every other on **4 of 5 voice benchmarks.** Those are OpenAI's own tests. OpenAI's post on X mentions **15 new voices**; another report says 41 in total.""",
   "full": [
    ("What full duplex changes", """Older voice assistants are walkie-talkies: you talk, they wait for silence, they think, they talk. That's half duplex, and it's why they feel slow and why you can't interrupt them gracefully. A full-duplex model handles input and output as continuous streams at once, like a phone call. It can hear "no, wait" mid-sentence and stop, and it can say "mm-hm" while you're still explaining.

Adding video to that loop means the model is constantly taking in frames while speaking. For a person, the practical difference is that you can point your phone at a leaking valve and talk it through, with the model watching you turn the wrench. For privacy, it means a camera feed going to a server for as long as the conversation lasts. Worth deciding in advance where you'd use that and where you wouldn't."""),
   ],
   "watch": "Independent latency and accuracy tests; whether Google and Anthropic ship comparable live-video voice modes.",
   "sources": ["OpenAI, 'Introducing GPT-Live-1.2 with full-duplex video,' Dec 18, 2026, via search summary", "Android Authority, The Decoder and others, via search summaries", "OpenAI post on X, via search summary"]},

  {"id": "onepassword", "label": "Reported · The Register via Hacker News",
   "headline": "1Password will stop issuing Linux machines to staff after a fake job interview led to a breach",
   "condensed": """**What happened:** The Register reports that **1Password** is moving staff off corporate Linux devices after a breach that began with a developer running malicious code disguised as a **coding exercise in a fake job interview.** The company also says inbound remote connections to corporate devices, which policy already banned, are now technically blocked.

**Why it's here:** the fake-interview trick, also blamed in earlier crypto-exchange breaches, is getting more convincing with AI-written recruiters and code. On Hacker News (394 points), the sharpest comments said the real failure wasn't Linux but a policy that wasn't enforced by the machine itself. One summed it up: if a rule matters, make the computer enforce it.""",
   "full": [],
   "sources": ["The Register, '1Password to stop using Linux devices after fake job interview led to breach,' Dec 18, 2026, via Hacker News", "Hacker News comments via the public HN API, Dec 20, 2026"]},

  {"id": "nasdaq", "label": "Confirmed · Index announcement · Disclosure: Anthropic makes Claude, which writes this paper",
   "headline": "In brief: Anthropic joins the Nasdaq-100 before Monday's open, after closing Friday above $2 trillion",
   "condensed": """Anthropic stock joins the **Nasdaq-100 before the open on Monday, Dec 21.** It closed Friday at a record **$155.07**, up about 12.8 percent, which on the 13.37 billion basic shares gives a market value near **$2.07 trillion**, per StockAnalysis. Analysts expect index funds to buy in. **Disclosure:** Anthropic makes Claude, which writes this paper. Nothing here is investment advice, and the staff holds no view on the price.""",
   "full": [],
   "sources": ["StockAnalysis, Beinsure, Seeking Alpha, Dec 18-19, 2026, via search summaries"]},
 ]}
