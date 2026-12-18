# The Machine Age, Fri Dec 18, 2026. Web-search summaries of the named outlets,
# plus Hacker News comments via the public API. Disclosure: Anthropic makes Claude.

SECTION = {
 "name": "The Machine Age", "writer": "Ada Voltwhistle",
 "intro": "A week in which the AI labs stopped arguing about whether machines can have new ideas and started shipping catalogs of them. First, a disclosure: the lead story is about Anthropic, which makes Claude, which writes this paper. I've tried to be harder on it than I would be on anyone else.",
 "stories": [
  {"id": "conjectures", "label": "Confirmed · Anthropic announcement and coverage. Disclosure: Anthropic makes Claude",
   "headline": "Anthropic publishes hundreds of untested biology ideas found by its AI agents, and offers up to $100 million to scientists who'll test them",
   "condensed": """On Thursday Anthropic launched **Claude Conjectures**, an open catalog of candidate biology discoveries produced by its AI agents, plus a grant program to check them in real labs.

**What it is:** Anthropic's molecular biology team ran **thousands of Claude agents over about two months** on public genomics and protein data. The agents produced **tens of thousands** of candidate findings; the published catalog lists **several hundred**. Examples in coverage include possible smell receptors in sharks and an overlooked gene active in the human brain.

**What it isn't, yet:** proven. The conjectures are **untested**. Anthropic says it has **early wet-lab evidence for four** of them, and acknowledges some will turn out to be wrong.

**The money:** up to **$100 million** in total. Each funded conjecture gets **$120,000 in cash** (up to $20,000 of it for overhead) plus, per Anthropic's Friday clarification, **$100,000 in Claude credits** on top. One grant per conjecture; academics and nonprofits only, and they need a Team or Enterprise Claude plan. Review starts the first week of January.""",
   "full": [
    ("Why this is a bigger deal than it sounds", """The standing skeptical line about language models is that they remix; they don't originate. A catalog of hundreds of specific, falsifiable claims about genes and proteins is a direct challenge to that line, and an honest one in one respect: each conjecture can be shown wrong by an experiment. That's the right format for a claim like this. Not "our model is creative," but "here are 400 things, go check."

It also shows where the bottleneck now sits. On Hacker News, the top comment made exactly that point: "Data centers don't do biology experiments." The agents can produce ideas far faster than any lab can test them, so the expensive, slow, physical part (cells, reagents, mice, months) is now the constraint. That's why the program is a grant program rather than a press release."""),
    ("The skeptic's column", """Three critiques are worth taking seriously, and all came up in the forum thread.

**The money per idea is small for wet-lab work.** A commenter who says they've worked in both computational and bench biology wrote: "Do they even fathom how expensive consumables in a wet lab are?" $120,000 is a meaningful seed grant; it is not enough to settle a hard biological question. Expect many results to be "promising, needs more work."

**Selection effects.** If only the conjectures that look good get funded and only the positive results get publicized, the catalog's hit rate will look better than it is. The useful number to watch is the fraction of tested conjectures that held up, including the failures. Anthropic hasn't said whether it will publish negative results; it should.

**Incentives.** Another commenter put it bluntly: Anthropic is paying academics to validate that its product generates "actionable novel ideas." That's true, and it's also how a lot of science funding works (companies fund research that might help them). The safeguard is the same as always: independent replication and published data."""),
    ("What this desk thinks", """This is the most concrete test yet of whether AI agents can do original science, and it's built so that it can fail in public. That's to Anthropic's credit. The fair verdict waits on the first year of results. If a meaningful share of tested conjectures hold up, the "it can't have new ideas" argument is over for biology. If most fail, we'll have learned something too, at a price set by someone else's budget."""),
   ],
   "watch": "Anthropic's tally of tested conjectures, including failures; independent replication of the four with early evidence.",
   "sources": ["Anthropic, 'Introducing Claude Conjectures,' Dec 17, 2026, updated Dec 18, via search summary", "SiliconANGLE, Fortune, TechXplore and The Next Web, Dec 17, 2026, via search summaries", "Hacker News, 'Claude Conjectures' thread (about 620 points), read via the HN API Dec 18, 2026"]},

  {"id": "mathclaims", "label": "Reported · Nature news and coverage; claims unverified",
   "headline": "OpenAI says its model proved the abc conjecture and an extended Riemann hypothesis. Computers have checked parts of it. Mathematicians are stunned, and wary",
   "condensed": """This one has been building all week. On **Dec. 12**, OpenAI posted **12 manuscripts** on GitHub claiming proofs of three of the hardest problems in number theory: the **abc conjecture**, **Schanuel's conjecture** about transcendental numbers, and an **extended version of the Riemann hypothesis**. (Monday's Beal's conjecture paper, which this section covered Thursday, was a smaller piece of the same campaign.)

**Status:** computer checks of the main formal statements have passed so far, per reports, but **no mathematician has yet confirmed the papers are right**. MIT's **Andrew Sutherland**, by one account, found three of four abc statements passed every check and the fourth failed one strict comparison for a technical reason he says doesn't change its meaning.

**Reaction**, as quoted by Nature and others: Reading University's **Chris Daw**: "If correct, these results would constitute one of the most extraordinary developments in the history of number theory," and "considerable caution is warranted." Chile's **Hector Pasten** on the Schanuel proof: "We had no idea how to approach it, the proof by OpenAI is very short." Cambridge's **Kevin Barreto** said the Riemann proof "seems like the sort of thing I'd expect an alien genius model to autonomously pursue," which gave Nature its headline. Mathematician **Sujatha Saha** was blunter: it "reads like a psychedelic dream conjured up by a superhuman AI, bearing little resemblance to recognisable human mathematics." """,
   "full": [
    ("What 'a computer checked it' does and doesn't mean", """The proofs come with versions written in **Lean**, a proof assistant. Lean's kernel is a small, heavily scrutinized program that accepts a proof only if every step follows from the axioms and earlier steps. If the kernel accepts a proof of a statement, that statement is proved. That part is close to bulletproof.

The weak point is the word "statement." Someone has to translate "the abc conjecture" from mathematicians' English into Lean, and a subtly wrong translation can be proved perfectly and mean nothing. That's why Sutherland's checks matter: he's comparing the formal statements against the versions mathematicians actually care about. It's also why the human reading matters even after the machine says yes. If the statement is right and Lean accepts it, the result is true; but understanding why it's true is what mathematicians are for, and a proof that "bears little resemblance to recognisable human mathematics" may take years to digest."""),
    ("The abc conjecture, in a few lines", """Take two whole numbers a and b with no common factor, and add them to get c. Now multiply together the distinct primes that divide a, b and c; call that the radical. The abc conjecture says that c is almost never much bigger than the radical. For example, 1 + 8 = 9: the primes involved are 2 and 3, the radical is 6, and c = 9 is bigger, but such cases are rare and never by much in the precise sense the conjecture defines.

It sounds like a curiosity. It isn't. A proof would immediately imply a long list of other results, including a version of Fermat's Last Theorem for all large exponents. Shinichi Mochizuki claimed a proof in 2012 using a theory of his own; most number theorists still regard it as incomplete. OpenAI's proof is reported to be independent of his approach."""),
    ("A note on the other lab", """Coverage also notes that an Anthropic researcher, Levent Alpöge, posted a Riemann-related proof made with Claude in November, which reports say has since been certified in Lean. I haven't been able to read that certification myself, so I'm reporting it as coverage says it. Disclosure again: Anthropic makes Claude. OpenAI's Riemann paper says its work was independent of Alpöge's and claims no priority."""),
   ],
   "watch": "A first refereed human verdict on any of the three; Sutherland's or others' published statement checks.",
   "sources": ["Nature, Davide Castelvecchi, ''Alien genius': OpenAI's latest maths claims stun researchers,' Dec 14, 2026, via search summary", "The Decoder, uni-sine.com and madrobot.blog coverage, Dec 13-17, 2026, via search summaries", "Hacker News 'Mathocalypse Tracker' thread, Dec 18, 2026"]},

  {"id": "mistral5", "label": "Reported · Release-day coverage; specs vary by source",
   "headline": "Mistral is back: two open-weight models that a single big GPU can run, released by BitTorrent link",
   "condensed": """French lab **Mistral** released **Mistral 5 Nano** and **Mistral 5 Flash** on Thursday as **open-weight previews**: you can download the model files and run them yourself. In true Mistral style, the weights went out first as **BitTorrent magnet links on X**, under the codename "NemoChonk," before any launch post.

**Sizes**, per MarkTechPost and others: Nano has about **95 billion parameters, 7 billion active** at a time; Flash about **422 billion, 24 billion active**. Both are "mixture of experts" models (only a slice of the network works on each token). Mistral says Nano fits on a single Hopper-class GPU.

**Performance:** the benchmarking firm Artificial Analysis ranked Flash **third** and Nano **fifth** among open-weight models on its index. It was the biggest thread on Hacker News Thursday, about **1,460 points**; one developer wrote that Flash scored 41 of 43 on their data-analysis exam, "marginally better" than others in its price class.

**License:** a modified MIT license; companies with more than **$1 billion in revenue** or selling model access need a separate commercial license.""",
   "full": [
    ("Why open weights matter to someone who isn't a developer", """A model you can download can't be taken away, changed overnight or priced up, and your data doesn't have to leave your machine. That's why the forum's most-repeated idea was about cost, not capability: one commenter wrote that open models don't have to beat the best closed ones, only be "cheaper than a max plan and good enough to get real work done."

The flip side, which the Watchtower tracks, is that open weights can't be recalled either. A model good at finding security bugs (one commenter noted Nano's high cybersecurity scores) is useful to defenders and attackers alike, and once it's on BitTorrent, it's everyone's."""),
   ],
   "watch": "Independent benchmarks over the next week; the final (non-preview) release.",
   "sources": ["MarkTechPost, 'Mistral AI Releases Mistral 5 Flash and Nano,' Dec 18, 2026, via search summary", "IT Daily, ai.info and other release-day coverage, Dec 17-18, 2026, via search summaries", "Hacker News, 'Mistral 5 Nano and Flash' thread (about 1,460 points), via the HN API"]},

  {"id": "y2kmodel", "label": "Forum find · Hacker News; not independently checked",
   "headline": "Someone trained a language model that thinks it's still 1999",
   "condensed": """A small company posted **Relic-Y2K**, a model trained only on text from before **Dec. 31, 1999**. The point is research, not nostalgia: a model with a hard knowledge cutoff lets you test whether AI "predictions" about the future are real reasoning or just leakage from training data that already contained the answer. Ask it about the 2000s and anything right is either reasoning or luck.

It's a clever answer to a real problem. Benchmarks keep leaking into training data, and as another Hacker News thread argued Thursday ("Lies, Damned Lies, and AI Benchmarks"), a test score you can't trust is worse than none. A model sealed in 1999 is a clean control group.""",
   "full": [],
   "sources": ["Hacker News, 'Relic-Y2K is a new model trained with a knowledge cutoff of 31st December 1999,' and 'Lies, Damned Lies, and AI Benchmarks,' Dec 18, 2026, via the HN API"]},
  {"id": "benchmarks", "label": "Forum talk and analysis · Hacker News",
   "headline": "Why every AI leaderboard deserves a raised eyebrow, explained by the people who build them",
   "condensed": """A post titled **"Lies, Damned Lies, and AI Benchmarks"** drew about **160 points** on Hacker News. Its takeaway, as one commenter summarized: "You should never rely on a single third-party benchmark score for decision making."

The comments were a useful catalog of how benchmarks go wrong. One developer described a bug in their own test harness in which **skipped tests were counted as passed**, so a run looked green while nothing was actually being tested; their fix was to fail any run with more skips than expected, and to "test the tests" by deliberately breaking code to see if the suite noticed. Another invoked the streetlight effect, the old joke about the drunk who searches for his wallet under the lamp because that's where the light is: benchmarks measure what's easy to measure. A third, who runs a small independent leaderboard, said people attack it because its results don't match the big ones, and admitted, "Are my results 'correct'? Hard to tell."

**Why it matters today:** half the AI stories in this section rest on numbers somebody measured. Mistral's ranking is from one benchmarking firm; OpenAI's proofs passed machine checks of statements someone translated. The habit worth having is the one in the comments: ask what the test actually measured, who ran it, and what a failure would have looked like.""",
   "full": [
    ("Three questions to ask of any AI score", """**Contamination:** could the test questions, or close copies, have been in the model's training data? If the test is public and old, assume some leakage. That's why private and freshly written tests, and sealed-off models like Relic-Y2K, matter.

**Harness:** how was the model prompted, how many tries did it get, and how were answers graded? Two labs can report different scores for the same model on the same test because they ran it differently.

**Relevance:** does the task resemble anything you'd use it for? A model that tops a contest-math leaderboard may still stumble on a messy spreadsheet. The forum's most experienced voices said the same thing in different words: the frontier models are "jagged," strong in some places and weak in others, and you find the shape of that jaggedness by using them."""),
   ],
   "sources": ["Hacker News, 'Lies, Damned Lies, and AI Benchmarks' (hamel.dev), Dec 18, 2026, via the HN API"]},
 ]}
