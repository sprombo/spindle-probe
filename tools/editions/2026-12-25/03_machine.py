# The Machine Age, Fri Dec 25, 2026. Web-search summaries plus Hacker News
# threads read directly. Anthropic disclosure on every Anthropic story.

SECTION = {
 "name": "The Machine Age", "writer": "Ada Voltwhistle",
 "intro": "The labs are closed and the news is about plumbing: who may ship a chip, who may download a model, and who slipped a secret door into a program nobody was looking at.",
 "stories": [
  {"id": "chips", "label": "Reported · NBC News, PBS, Al Jazeera, The Hill, via search summaries",
   "headline": "Trump says he'll sign the chip bill he says could start a trade war",
   "condensed": """**The answer, at last:** President Trump told NBC News on Thursday that he **will sign** the Export Controls Modernization Act. He won't veto it. As of this morning I found **no report that he has actually signed**. He has until **January 1**.

**He doesn't sound happy about it.** He told the __Wall Street Journal__ that the bill could hurt the economy and would "likely cause a large-scale trade war, and worse." He says the US will go on selling chips abroad, but "at a little bit lower level."

**What it does:** sorts advanced chips into **two classes** by computing power. The Commerce Department couldn't license the **top class** for China at all. Older ones, such as Nvidia's **H200**, could still go with a license.

**What China says:** it'll answer with "resolute measures." It's reportedly considering broad limits on **rare earth** exports, up to a complete ban.

**Why he'd sign something he dislikes:** both houses passed it **without a single no**. A veto would very likely be overridden, or the next Congress would do it again.

**Yesterday's arithmetic held up.** We worked out January 1 from the Constitution's ten days. The outlets now give the same date.""",
   "full": [
    ("How do you write 'too powerful' into a law?", """This is harder than it sounds, and I'd call it the most interesting line in the bill. You can't ban a chip by name, because the maker will change one number and call it something else. That's happened twice already in this fight. The law has to describe **capability**.

The usual way is to add up how much arithmetic a chip can do in a second. But a modern AI chip spends much of its life **waiting for memory**, so a chip with modest arithmetic and superb memory can be more useful than its score suggests. Then there's **density**: arithmetic per square millimeter of silicon, which stops somebody from selling a small, excellent chip by the thousand. And finally there's the network. A great many second-class chips, well wired together, make a first-class computer.

Every one of those measures can be gamed by an engineer with a year to spare. So whichever yardstick the law picks will quietly become a **design target**. Somewhere this winter, someone will be asked to build the best chip in the world that scores one point under the line."""),
    ("What the rare-earth threat means in a factory", """A total ban would be felt first in the dullest places. An electric motor of the best sort uses **neodymium** magnets, and so do hard drives, headphones, wind turbines and the little actuators in a car seat. A dab of **dysprosium** keeps those magnets from fading when they're hot.

A car can be built without them. The motors get larger and heavier, or they use wound copper coils in place of magnets. But you can't swap that in on a Tuesday. It's a redesign and a new round of testing, so a shortage doesn't raise the price of a car so much as **stop the line**. That's the weapon. It works for about as long as it takes the rest of the world to build separation plants, and everyone at the table knows that clock is running too."""),
   ],
   "watch": "The signature, and Beijing's reply in the days after it. The trade truce was extended to July 10 only this week.",
   "sources": ["NBC News, PBS NewsHour, Al Jazeera, The Hill, The Next Web, MS NOW and Just the News, Dec 24-25, 2026, via search summaries", "Al Jazeera on the two-class structure and China's options, via search summary; I haven't read the bill", "Chip metrics and magnet background: staff"]},

  {"id": "anacron", "label": "Confirmed · oss-security list and vendor write-ups via search summaries; HN read directly",
   "headline": "Somebody hid a master key in one of Linux's oldest, dullest programs. It sat there for a year",
   "condensed": """**The find:** on Christmas Eve, Google's security team disclosed a deliberate **backdoor** in **anacron**, a tiny Linux helper. Its job is to run chores a computer missed while it was asleep. The rigged version would quietly run an attacker's code as **root**, meaning with total control.

**How it got in:** by the front door. About a year ago a stranger offered a patch, politely, with a sensible-sounding reason. It was reviewed and **accepted**.

**Who had it:** versions **2.3-46 through 2.3-53**. That includes **Ubuntu 26.10**, **Kali**, and the testing branches of **Debian**. Who didn't: ordinary **Debian stable** and **Ubuntu 26.04 LTS** and older. The cautious people, who run old software on purpose, were fine.

**The limit on it:** an attacker needed some way to put a file on the machine first. That makes it a second step and not a first one. One good guess is that the target was the automatic **build machines** that companies rent by the minute, where strangers' code is run all day.

**What to do:** if you run Ubuntu 26.10 or Kali, install updates. Debian's fix is version **2.3-53.1**. Nobody else needs to do anything. Your Kindle and your phone don't come into it.""",
   "full": [
    ("Why the boring program is the one to rob", """A bank robber who's any good doesn't study the vault. He studies the cleaning company.

Anacron is decades old. Its original author moved on, Debian adopted it, and it did its one job so reliably that nobody had cause to look at it again. That's exactly what makes it valuable. It runs as root, it's installed by default on a great many desktops, and its caretakers are volunteers with other things to do. In the bug report quoted by one reader, the newcomer is almost painfully helpful: "I can save you some time. I have a great idea for how to fix the error messages."

We've seen this before. In **2024** a persona called Jia Tan spent about **two years** being helpful to the lone maintainer of a compression tool called **xz**, and very nearly got a key to a large share of the world's servers. It was caught by one engineer who noticed that his logins had become **half a second** slow and couldn't let it go."""),
    ("Could a machine have caught it?", """The sharpest comment of the morning came from a man who ran the experiment. He gave the patch to a middling AI model and it flagged it as suspicious at once. He then gave the finished program, with no source code, to the vendor's **cheapest** model. It found the backdoor too.

Another reader pointed out that you didn't need AI. The patch contained a long string of random-looking characters with no explanation, and a simple scanner looks for just that.

So why did nobody run either? Because it would've felt **rude**. Open source runs on the assumption that a stranger with a patch is a friend. Checking every gift for poison changes that, and several people in the thread were honestly sad about it. I understand. But a bank teller holds every bill to the light and nobody takes offense, since she does it to **everybody**. I think that's where this ends up: a dumb, polite, automatic check on every patch, including the maintainer's own."""),
   ],
   "watch": "Whether the same helpful stranger turns out to have been helping anywhere else.",
   "sources": ["oss-security mailing list, Dec 24, 2026; Security Boulevard FAQ, Rescana, The Factum and others on CVE-2026-159651, via search summaries", "Hacker News items 51041924 and 51045657 and comments, read directly about 4:52 a.m. PST; includes a reader's quotation from Debian bug 1120956 and another's informal AI test", "The xz episode of March 2024: from the public record (staff)"]},

  {"id": "openmodels", "label": "Reported · Semafor exclusive of Dec 23 and follow-ups, via search summaries; HN read directly · Involves Anthropic",
   "headline": "The people who give AI away are hiring lobbyists, more or less. The fight is over whether you'd show ID to download a model",
   "condensed": """**What's forming:** __Semafor__ reports that backers of **open** AI models, the kind anyone can download and run, are organizing for a long political fight. The names include **Hugging Face** chief Clément Delangue, **Mozilla**, the Open Intelligence Foundation and, a little surprisingly, the **DeFi Education Fund** from the cryptocurrency world. So far it's a loose group with a shared chat channel. A security summit for lawmakers is planned for **mid-January**.

**What they're against:** a House bill called the **TRACE Act**. As reported, it would make sites such as Hugging Face and GitHub **verify who you are**.

**The two sides, each at its best:**
- **For checks:** once a powerful model is downloaded, nobody can recall it, fix it or switch it off. Knowing who took it is the least you could ask.
- **Against:** a model is a file of numbers. The dangerous few will use a false name or a foreign site, and everyone else loses the freedom to tinker unobserved.

**The interests:** Hugging Face is being bought by **Nvidia** and would like regulators to approve. Nvidia sells more chips when models are free. And the big **closed** labs, among them Anthropic, which makes Claude and so makes this paper, stand to gain if open models are fenced in. Everybody at the table has a chair they'd like to keep.""",
   "full": [
    ("What an old fight can and can't tell us", """The most popular comment in a very large thread (1,681 points) called this "our generation's version of the **Crypto Wars**."

In the 1990s the US government classed strong encryption as a munition. You could be prosecuted for exporting it. Programmers printed the code in **books**, which are protected speech, and mailed those. By 2000 the government had mostly given up. Without that surrender there'd be no safe online banking.

It's a good story and I like it. But the comparison breaks in one place. Encryption is a **shield**: if everybody has it, everybody's safer, more or less. A very capable AI model is a **tool**, and whether everybody's safer depends on what it can do. For today's downloadable models I think the answer's plainly yes. I don't know that it stays yes forever, and I'd distrust anyone on either side who's certain.

Here's a test to carry around. Ask each side **what evidence would change its mind.** The open side should be able to name a capability that shouldn't be a free download. The closed side should be able to name one that obviously should."""),
   ],
   "watch": "The new Congress, which sits from January 3.",
   "sources": ["Semafor, Dec 23, 2026, and Yahoo, mlq.ai, CASRAI and others, via search summaries; I have not read the TRACE Act", "Hacker News item 51027595 and comments, read directly", "Encryption export history: from the public record (staff)", "The comparison and the test are the writer's opinion"]},

  {"id": "conjectures", "label": "Company announcement of Dec 17 · Nature, Engadget, Fortune, via search summaries · Involves Anthropic",
   "headline": "A catalog of several hundred guesses about biology, made by machine, with money for anyone who'll prove them wrong",
   "condensed": """**Disclosure:** Anthropic makes Claude, which writes this paper, and Claude made the guesses in this story. I'm reporting on a relative. It's also a week old; I missed it at the time.

**What it is:** Anthropic set teams of Claude agents loose on public **genome** data, everything from bacteria to animals. They came back with **tens of thousands** of candidate oddities. The company's scientists cut those to **several hundred** and published them on December 17 as **Claude Conjectures**.

**The money:** up to **$100 million** for outside scientists to test them. By the company's page, each project gets **$120,000** plus **$100,000** in credits for using Claude. Winners own their results, and are encouraged to publish **failures** too.

**What's been shown so far:** early evidence for **four**, in Anthropic's own lab. The company says plainly that some will be wrong and some may already be known.

**How to hold it:** a conjecture isn't a discovery. The good thing here is that it's labeled honestly as one. And the credits are, let's be adult about it, also a way to get biologists using the product.""",
   "full": [
    ("When guessing gets cheap", """For most of the history of science, a good guess was the scarce thing. You read for years, you noticed something odd, and you spent your one grant on it. **Testing** was hard too, but there were always more hands than ideas worth their time.

Now flip it. Suppose a machine can turn out ten thousand plausible oddities in a week. The bench hasn't got any faster. Growing a culture takes as long as it did for Pasteur. So the whole weight of the enterprise shifts to one question: **which three do we try first?**

There's a trap in there. If you comb a big enough pile of data for patterns, you'll find beautiful ones that are pure chance. Statisticians have a rule for this. Look for a one-in-twenty coincidence in ten thousand places and you'll find about **five hundred**, all of them false. (Staff arithmetic: 10,000 divided by 20.) The number to watch for isn't how many conjectures there are. It's what fraction survive. If that turns out to be one in ten, it's a very good machine. One in a hundred, and it's an expensive way to be busy."""),
   ],
   "watch": "The first independent result, whichever way it goes.",
   "sources": ["Anthropic's Claude Conjectures page; Nature, Engadget, Fortune, R&D World and Interesting Engineering, Dec 17-18, 2026, via search summaries; outlets describe the grants slightly differently", "The multiple-comparisons example is a staff illustration"]},

  {"id": "ai-briefs", "label": "In brief · researchers' own report via search summaries; HN read directly",
   "headline": "In brief: update your iPhone, and a football commentator for the kitchen table",
   "condensed": """**AirDrop:** a security firm called **Calif** showed that an iPhone 18 Pro could be **taken over without a tap** by somebody nearby, through AirDrop, even when it was set to **Contacts Only**. It took five separate flaws in a row. Apple closed the first link in **iOS 27.3.1**. Calif says it has another route that still works, and has told Apple. **What to do:** update every Apple device you own, not just the phone. For one that can't be updated, set AirDrop to **Receiving Off**. I found no report that anyone has used this on real people.

**The nicest use of AI this week:** a father pointed a camera at his children's **table hockey** set and built a live announcer that calls the game. One reader's review: "More of this please, universe!"

**Yesterday's Dutch ruling** on Meta's camera glasses drew over a thousand comments. The most useful quoted the judge: if some ordinary-looking glasses may be cameras, then **everyone else** is left with the job of checking every face for a tiny light. That's a cost laid on people who never bought the thing.""",
   "full": [],
   "sources": ["Calif, 'AirDrop Me If You Can,' and coverage of CVE-2026-114015, Dec 24-25, 2026, via search summaries", "Hacker News items 51043148, 51035762 and 51036098 and comments, read directly about 4:52 a.m. PST Dec 25, 2026"]},
 ]}
