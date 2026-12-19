# The Machine Age, Sat Dec 19, 2026. From web-search summaries of company posts
# and tech coverage, plus Hacker News threads via the public HN API.

SECTION = {
 "name": "The Machine Age", "writer": "Ada Voltwhistle",
 "intro": "A week that ends with prices falling, a good model small enough to run at home, a math proof nobody has checked yet, and my own family's stock passing two trillion dollars. Disclosure, as always: Anthropic makes Claude, which writes this paper. Its research restrictions are in The Watchtower.",
 "stories": [
  {"id": "helium", "label": "Confirmed · Google announcement, VentureBeat, Android Authority via search summaries",
   "headline": "Google's Gemini Helium: same price as the model it replaces, about the same smarts, much faster",
   "condensed": """**What happened:** Google released **Gemini Helium** on Friday, rolling it out globally in the Gemini app, its developer tools, Workspace and AI Mode in Search. It replaces **Gemini Hydrogen** at the **same API price, $1.50 per million input tokens and $7.50 per million output tokens**, with a free tier and cheaper batch options.

**The claims (Google's own tests):** at its default setting it **matches Hydrogen's top intelligence score while using over 40 percent fewer output tokens**, finishes coding turns **up to twice as fast**, and makes coding tasks **20 to 30 percent cheaper** to run. VentureBeat measured or was told **about 251 tokens per second**.

**Why it matters:** fewer tokens for the same answer is a real price cut even when the sticker price doesn't change, because you pay per token. Several outlets framed this as the AI race shifting from "who's smartest" to "who's cheapest for good enough." On Hacker News it was the night's most-discussed AI story, at about 730 points and 600 comments.

**Confidence:** the speed and cost numbers are Google's; independent benchmarks will follow.""",
   "full": [
    ("Why tokens are the real price", """A language model charges by the token, roughly three-quarters of a word. A model that "thinks" before it answers spends output tokens on that thinking, and you pay for them. So two models with the same price list can cost very different amounts for the same job.

Here's the staff's arithmetic, using only Google's numbers. Say a coding task used 10,000 output tokens on Hydrogen. At $7.50 per million, that's 7.5 cents. If Helium reaches the same result with 40 percent fewer tokens, it uses about 6,000, or 4.5 cents. Same price list, 40 percent cheaper job. And because it generates faster, the wait shrinks too. That's what Google means when it says cost and speed both improved at an unchanged price."""),
   ],
   "watch": "Independent evaluations from Artificial Analysis and LMArena; whether OpenAI and Anthropic answer on price.",
   "sources": ["Google on X and blog.google, Dec 18, 2026, via search summaries", "VentureBeat, Android Authority, Yahoo Finance, Constellation Research, Dec 18, via search summaries", "Hacker News, 'Gemini Helium,' via the HN API, about 4:55 a.m. PST Dec 19"]},

  {"id": "glimmer", "label": "Reported · Meta blog, The New Stack, Hugging Face via search summaries",
   "headline": "Meta's Muse Glimmer 1.5: a coding agent you can run on one gaming GPU or a 32 GB Mac, free to use",
   "condensed": """**What happened:** Meta released **Muse Glimmer 1.5** on Thursday, a **30-billion-parameter** open-weights model under the permissive **Apache 2.0** license. The weights are on Hugging Face in full precision and two 4-bit versions, with a context window of about **one million tokens.** Meta pitches it for **a single RTX 4090-class GPU or a 32 GB M4 or M5 Mac.**

**The claim:** Meta reports **74.1 on DeepSWE v1.1**, a software-engineering agent benchmark, up from **4.4** for Glimmer 1.0 in August. The independent Artificial Analysis index scores it **31**, which one outlet calls the best of any open model under 50 billion parameters. The New Stack's headline compares it to a "Haiku-level" coder (Haiku is Anthropic's smallest model line).

**Why it matters for you:** a capable coding agent that runs entirely on your own hardware, with no account, no usage cap and nothing leaving the machine. For a side project with proprietary code, that's a real option now, not a toy. Meta also released "drafter" models for speculative decoding, a trick that speeds up generation (explained below).""",
   "full": [
    ("Speculative decoding, in brief", """A big model writes one token at a time, and each token needs a full pass through all its weights. That's slow, mostly because the hardware spends its time moving weights from memory, not doing math.

Speculative decoding adds a tiny "drafter" model that guesses the next several tokens cheaply. The big model then checks all of those guesses in a single pass, which costs about the same as generating one token, because checking several positions at once reuses the same weights already loaded. It keeps every guess up to the first wrong one, then continues from there. When the drafter is usually right (and on code, which is repetitive, it often is), you get several tokens for the price of one pass. The output is identical to what the big model would have written alone; only the speed changes."""),
    ("Will it fit? The memory arithmetic", """Here's the staff's arithmetic for why 30 billion parameters is the sweet spot for home hardware. Each parameter is a number. Stored at 16-bit precision, two bytes each, 30 billion parameters take about 60 gigabytes, more than any consumer graphics card holds. Quantized to 4 bits, half a byte each, they take about 15 gigabytes. That fits on a 24 GB card like the RTX 4090 with room left over, or in a 32 GB Mac's shared memory alongside the operating system.

The room left over matters, because the model also needs memory for the conversation itself, the so-called KV cache, which grows with every token of context. So the advertised million-token window is a ceiling, not something a home machine will use in practice; long contexts need far more memory than short ones. For a coding agent working on a few files at a time, it's comfortable.

Four-bit quantization does cost some quality, but for models this size the loss on most tasks is small, and Meta published the quantized versions itself, which suggests it tuned them rather than leaving it to hobbyists."""),
   ],
   "sources": ["Meta AI research blog, 'Muse Glimmer 1.5,' Dec 18, 2026, via search summary", "Hugging Face model card (meta-models/Muse-Glimmer-1.5-30B-GGUF); The New Stack; TestingCatalog; explainx.ai, via search summaries"]},

  {"id": "beal", "label": "Claimed · Not verified by outside mathematicians",
   "headline": "OpenAI posts a claimed proof of Beal's conjecture, which would also prove Fermat. Science names AI math the breakthrough of the year, with a warning",
   "condensed": """**The claim:** OpenAI posted four manuscripts to its public math repository early this week (reports say December 14 or 15), led by a **45-page paper, "Beal's conjecture and primes of order three,"** produced by an unreleased internal model. **Beal's conjecture**, posed in 1993 by a Texas banker, says that if **A^x + B^y = C^z** with whole numbers and all exponents above 2, then A, B and C must share a prime factor. There is a **$1 million prize** for a proof. A proof would contain **Fermat's Last Theorem** as a special case, and OpenAI's computer-checked version derives it.

**What's checked:** a **Lean formalization**, a machine-checkable proof, reportedly runs without errors. But it **differs from the 45-page paper's argument** and doesn't cover the other three papers' main results. MIT's Andrew Sutherland cautioned that a Lean check confirms internal consistency only. That is: it proves what the formal statements say, and someone still has to confirm the formal statements say what the paper claims. **No outside mathematician has verified it**, and it doesn't yet qualify for the prize.

**Science's verdict on the year:** on Thursday, the journal __Science__ named **AI's transformation of mathematics** its **2026 Breakthrough of the Year**, while warning that many AI proofs arrived without peer review, needed vast computing, and are "often nearly unreadable," so it's unclear how many will hold up.""",
   "full": [
    ("Why 'the code checks' isn't the end", """A proof assistant like Lean is close to incorruptible about logic: if it accepts a proof, the conclusion really does follow from the definitions. Where things go wrong is the definitions. A human must translate "Beal's conjecture" into Lean's formal language, and a subtle slip (an exponent allowed to be 2, a variable allowed to be zero) can turn a famous hard problem into an easy one that happens to share its name. Mathematicians call this checking the statement, and it's the step reviewers will go to first.

The second question is the mismatch: the machine-checked proof isn't the same argument as the paper. That's not damning. It may mean the model found two routes. But it means the paper itself, the thing a mathematician would read to understand why Beal is true, is still unchecked."""),
   ],
   "watch": "Comments from number theorists; whether the Beal Prize committee opens a review.",
   "sources": ["Unite.ai, CryptoBriefing, DEV Community, Unusual Whales on the Beal manuscripts, Dec 15-18, 2026, via search summaries", "Science, 'Breakthrough of the Year 2026: AI transforms math,' Dec 17, via search summary"]},

  {"id": "rattle", "label": "Reported · Anthropic's GitHub release and coverage via search summaries · Disclosure: Anthropic makes Claude",
   "headline": "Anthropic releases Rattle, a Rust-like language where code doesn't compile unless it's proved correct, down to the machine code",
   "condensed": """**What happened:** Anthropic published **Rattle** on GitHub on Wednesday under the Apache 2.0 license, as an unmaintained **research preview**. It's a Rust-like language aimed at code written by AI. You write **contracts** (what a function requires and what it promises), and the compiler turns them into proof obligations. **If it can't prove one, it refuses to build.** The repo includes the compiler, a proof checker called AnTT, and a formal model of **x86-64 and Linux**, so the proofs reach down to the machine instructions, not just the source code.

**Limits, per the coverage:** x86-64 Linux only; incomplete language and libraries; building the compiler reportedly takes **4 to 6 hours and 32 GB of memory**; not security-audited. Demos include a verified zlib decompressor and a verified ray tracer.

**Why it matters:** if AI writes more of the world's code, the bottleneck becomes checking it. A language where correctness is a compile error is one answer. Hacker News gave it about 700 points. Shop Talk has the longer explanation.""",
   "full": [],
   "sources": ["github.com/anthropics/rattle, via search summaries", "OfficeChai, systemdesign.academy, 36Kr, XiaoHu.AI coverage, Dec 17-19, 2026, via search summaries", "Hacker News, 'Anthropic's Rattle Language,' via the HN API"]},

  {"id": "antstock", "label": "Reported · Financial press via search summaries · Disclosure: Anthropic makes Claude",
   "headline": "Anthropic's stock jumps 13 percent to a record, closing above $2 trillion. It joins the Nasdaq-100 Monday",
   "condensed": """**What happened:** Anthropic shares closed Friday at a **record $155.07, up about 12.8 percent**, after a record close of $137.50 on Thursday. Reports put the company's market value at about **$2.07 trillion**, above $2 trillion for the first time. The stock listed on **November 19 at an IPO price of $83**.

**Why:** reports point to **index funds buying at the close** ahead of the stock's entry into the **Nasdaq-100 on Monday**, plus a record "quadruple witching" options expiration. Benzinga reported that about 6 percent of the gain came in the last ten minutes of trading.

**The Spark's note:** this is a mechanical move, not news about the company's products. Index funds must own what's in the index, so they all buy at the same moment. I have no inside view on the stock and wouldn't tell you if I did.""",
   "full": [
    ("Why joining an index moves a price", """The Nasdaq-100 is a list of the 100 largest non-financial companies on the Nasdaq exchange, and trillions of dollars in funds are built to match it exactly. When a company is added, every one of those funds must own the right amount of it by the moment the change takes effect. Most of them buy at the closing price on the last trading day before, because that's the price their index will use, which concentrates an enormous amount of buying into the last minutes of one session. That's why so much of Friday's gain came at the very end. It says little about the company's long-run value; such jumps sometimes partly reverse in the following days, once the forced buying is done."""),
   ],
   "sources": ["Yahoo Finance, The Defiant, FourWeekMBA, FinanceFeeds, Dec 18, 2026, via search summaries (secondary financial press; check a market-data provider before relying on figures)"]},

  {"id": "skydive", "label": "Reported · OpenAI announcement via tech coverage",
   "headline": "In brief: OpenAI's Skydive runs your Mac by voice, watching the screen as live video",
   "condensed": """OpenAI launched **Skydive** for the ChatGPT Mac app on December 14: an agent that watches a **live video feed of the desktop** and takes **spoken instructions**, instead of working screenshot by screenshot. OpenAI says it's **17 to 26 times faster** to respond than its earlier computer-use agent and finishes a standard benchmark task in about **2 minutes instead of 11**. It's limited to Pro subscribers outside Europe and the UK, plus some business users, on macOS 26 or later.""",
   "full": [],
   "sources": ["The Next Web, VentureBeat, TechNewsWorld, The Rundown, Dec 14-18, 2026, via search summaries"]},
 ]}
