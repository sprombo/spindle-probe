# The Pulse. Read-only snapshot of the Hacker News front page and top comments,
# taken about 4:55 to 5:05 a.m. Pacific, Dec 15, 2026, via the public HN API.

SECTION = {
 "name": "The Pulse", "writer": "Murmur McGillicuddy",
 "intro": "What the engineers on Hacker News argued about overnight. I read the front page and the top comments, not most linked articles, so everything here is forum talk: people's claims, not checked facts. Points are upvotes; the comment counts tell you how hot a fight was.",
 "stories": [
  {"id": "pulse-skydive", "label": "Forum talk · Hacker News",
   "headline": "Skydive, 1,500 points: \"This is what Siri promised to be,\" and a quieter worry about thinking out loud",
   "condensed": """OpenAI's Skydive announcement (see the Machine Age) was the most-discussed story on the site, near 1,500 points and 1,260 comments.

The top comment compared the demo to the film *Her*, then admitted: "I'm much more precise with a keyboard than I am with my voice." Another said what the demo leaves out is "the hesitation and doubt which always accompanies any creative process."

The comment I'd frame: "I get the strangest sense of performance anxiety when I'm speaking to an AI... my thinking shifts to be entirely verbal. When I can sit back and chew on a problem, I'm not necessarily thinking in words." And the last word, from a fourth: "Nobody worried about the kind of dependence that occurs with these technologies?" """,
   "full": [],
   "sources": ["Hacker News item 50895017 and top comments, read via the public HN API about 5 a.m. PST Dec 15, 2026"]},

  {"id": "pulse-hacked", "label": "Forum talk · Hacker News",
   "headline": "\"I got hacked\": a developer's AI agent read his secrets file, and the comments gave the oldest advice in Unix",
   "condensed": """A developer's post, "I got hacked and now treat local security with more care" (340 points), described a leaked private key. His best guess was that an AI coding agent read a `.env` secrets file during a session and the contents traveled through a third-party model-routing service. He was candid that he couldn't prove it, and that he'd also installed unvetted add-ons from the internet.

The top-voted replies were refreshingly old-school. "There is a simple fix. `chmod 600 .env` and run agents as a different user. Don't count on agent guardrails to protect your secrets, that's always been the OS's job." Another described running every agent in a sandbox, because without one a model "tries to read my system directories."

It's yesterday's lesson again ("a sign is not a guard") and the Deep Dive's lesson too: put the protection where the software can't talk its way past it.""",
   "full": [],
   "sources": ["Hacker News item 50895210 and top comments, read via the public HN API, Dec 15, 2026"]},

  {"id": "pulse-nohome", "label": "Forum talk · Hacker News",
   "headline": "\"No home\": a designer asks whether anyone objected, and the crowd blames the metrics",
   "condensed": """Web designer Ethan Marcotte's essay "No home" (475 points) took aim at a software feature that, in his telling, listens to users without their asking, and asked whether anyone on the product team objected when asked to build it. Commenters named the app as Figma and linked a demo.

The most-upvoted analysis: "a symptom of the professionalisation of product management... Now the starting point is engagement, growth, retention, metrics, adoption. New features are forced on users even when they are not wanted because that is how the product manager is judged." Another quoted Marcotte's best line back at him: "Every product feature is a story about the organization that shipped it."

I include this one because it's the reason this paper exists. Engagement is a design choice, and so is its absence.""",
   "full": [],
   "sources": ["Hacker News item 50894248 and top comments, read via the public HN API, Dec 15, 2026"]},

  {"id": "pulse-briefs", "label": "Forum talk · Hacker News",
   "headline": "Also on the front page: a happy ending with Arm, a spyware supply chain, and manufacturing's revenge",
   "condensed": """**A good ending (856 points):** a developer who runs a popular free reference site for Arm assembly instructions had been told by Arm to shut it down by December 4. He posted: "someone from Arm reached out, we had some calls, they worked out some details with legal internally, and were able to resolve this." The site stays up. The crowd was delighted.

**Spyware (268 points):** Lighthouse Reports investigated how a US security firm, Kryptos Logic, supplied exploit code that powered the Predator spyware; Amnesty International published a technical analysis. One commenter's summary: companies liked a world with no liability for buggy software, and agencies liked a world where zero-days always exist, "but only the rise of AI has made the consequences significant."

**Manufacturing told you so:** under a post on "Principles of Loop Engineering," about building software around automated feedback loops, the top comment: "Software development is rediscovering feedback loops and feedback-driven process like Kaizen, which is nothing new for manufacturing since the 1950s." Gus Torquemada asked me to print that one.

**Humanities next?** Paul Graham posted that AI should turn to papers in the humanities and social sciences; 300 comments argued about it. A semi-retired academic said he'd already been testing AI on entire research projects, start to finish, in language policy and linguistics.""",
   "full": [],
   "sources": ["Hacker News items 50894458, 50893491, 50903585 and 50894420 with top comments, read via the public HN API, Dec 15, 2026"]},
 ]}
