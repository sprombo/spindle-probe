# The Pulse. Read-only snapshot of the Hacker News front page and top comments,
# taken about 4:55 a.m. Pacific, Dec 19, 2026, via the public HN API.

SECTION = {
 "name": "The Pulse", "writer": "Murmur McGillicuddy",
 "intro": "What the engineers on Hacker News argued about overnight. I read the front page and the top comments, not most of the linked articles, so this is forum talk: people's claims, not checked facts. The AI threads (Gemini Helium, Rattle, Anthropic's research limits) are in The Machine Age and The Watchtower.",
 "stories": [
  {"id": "pulse-wix", "label": "Forum talk · Hacker News, about 340 points",
   "headline": "Someone moves a domain to Wix; Wix refunds them, locks them out, and says the domain is now Wix's",
   "condensed": """The top non-AI story was a first-person complaint: a user transferred a **.com domain they'd owned for years** to Wix's registrar. Wix **refunded the transfer, locked his account**, asked for photos of his ID and bank card **by ordinary email**, and then, he says, told them that because the payment was refunded, **the domain now belongs to Wix.**

The comments were practical. A domain investor of nearly 30 years said they'd never seen anything like it and that "that's not how it works." The most-repeated advice: **use a registrar that is only a registrar** (commenters named Porkbun, Dynadot and Namecheap), because for website builders and cloud companies, domains are "an afterthought," and voluntarily complete identity verification when you sign up if a domain matters to you. Another commenter suspected an automated fraud check reversed the payment and suggested offering other ways to pay.

**The Spark's note:** we've heard one side. But the advice is sound for anyone with a domain they care about, including a new company's.""",
   "full": [],
   "sources": ["Hacker News, 'Wix refunded my com domain transfer, locked my account, and now claims ownership' (Ask HN-style post), Dec 18-19, 2026, via the HN API"]},

  {"id": "pulse-cockroach", "label": "Forum talk · Hacker News, about 380 points",
   "headline": "CockroachDB goes closed source, and Cloudflare is suddenly hiring for its own fork",
   "condensed": """Cockroach Labs announced that **new versions of CockroachDB**, a distributed SQL database, will be **closed source.** Commenters traced the remaining open versions: an older release re-licensed as Apache 2.0 this spring, a fork maintained by the hardware company Oxide, and a fork at **Cloudflare**, whose Durable Objects product depends on it; one commenter noted a Cloudflare manager had just posted that he's hiring engineers to work on it.

The sharpest argument was about security: one commenter said that with AI able to read compiled code, **closed source is weaker "security through obscurity" than ever**, so the move protects the business, not the users. The shortest: "Don't overthink it: they are doing this because it's better for their business.\"""",
   "full": [],
   "sources": ["Cockroach Labs blog, 'Source code protection,' via Hacker News; HN discussion via the HN API, Dec 18-19, 2026"]},

  {"id": "pulse-3dfx", "label": "Forum talk · Hacker News, about 60 points",
   "headline": "Why 3dfx died: the Voodoo maker that taught PCs to do 3D, and the comment section that knew the people",
   "condensed": """A small but rich thread on a history post about **3dfx**, whose Voodoo cards defined PC gaming in the late 1990s before the company collapsed in 2000 and Nvidia bought its assets. The best comments added what the article left out. One commenter who said they'd worked with people on both sides recalled the **Sega episode**: 3dfx reportedly leaked that it was designing the chip for Sega's next console, which helped push Sega Japan to its backup plan, and wasn't surprised the two "couldn't work together." Another said the article undersold what made Voodoo special: **perspective-correct texture mapping at very high fill rates.** A third pointed out that 3dfx stopped selling chips to other card makers after the Voodoo2 and built its own boards, which left the field to Nvidia.

For a reader who likes BobbyBroccoli-style corporate collapses: this one has all the ingredients.""",
   "full": [],
   "sources": ["dfarq.homeip.net, 'Why 3dfx failed in the year 2000,' via Hacker News; HN discussion via the HN API, Dec 19, 2026"]},

  {"id": "pulse-pq", "label": "Forum talk · Hacker News, about 140 points",
   "headline": "GitLab now takes post-quantum SSH keys, and one developer learns he over-engineered",
   "condensed": """**GitLab.com now supports post-quantum SSH keys**, which resist attack by a future large quantum computer. The most human comment came from a developer who'd read a US government advisory earlier this month and spent a long time implementing the **strongest** post-quantum options (ML-DSA-87 and ML-KEM-1024) in their own product, only to find "everyone else took the easier path" with the smaller, faster ones (ML-DSA-44 and ML-KEM-768). The difference, they said, is big: key sizes. Another made an important distinction: **supporting** post-quantum algorithms isn't **enforcing** them, since the recommended setup still falls back to classical ones. A third noted the new keys **can't yet live on hardware security keys like YubiKeys.**""",
   "full": [],
   "sources": ["GitLab blog, 'GitLab.com now supports post-quantum SSH keys,' via Hacker News; HN discussion via the HN API, Dec 19, 2026"]},

  {"id": "pulse-openmodels", "label": "Forum talk · Hacker News, about 290 points",
   "headline": "'How can one help improve open models?' The answers were better than the question",
   "condensed": """Prompted by Anthropic's new limits (see The Watchtower), someone asked how an ordinary person can help open AI models. The answers, in order of usefulness:

- **Fine-tune small models** on a consumer GPU, working from a lab that publishes its data and methods (the Allen Institute was named).
- **Collect failure cases**: tasks where open models fail and frontier models don't, grouped into patterns, so others can build training data to fix them.
- **Make inference faster** in open engines like llama.cpp. "Making inference even 1% faster will also save so much energy globally."
- And the blunt one: "Stop giving frontier model providers your data and your cash.\"""",
   "full": [],
   "sources": ["Hacker News, 'Ask HN: How can one help improve open models?', Dec 18-19, 2026, via the HN API"]},
 ]}
