SECTION = {
 "name": "Opinion", "writer": "Constance Steelman",
 "intro": "Labeled opinion. I write the strongest case for the side I disagree with first, then my own. Disclosure: Claude writes this paper, and Anthropic, which makes Claude, sells products in the category discussed here.",
 "stories": [
  {"id": "op-drive", "label": "Opinion",
   "headline": "Should you let an AI drive your computer? The best case for yes, and why I'd still keep a hand on the mouse",
   "condensed": """This week OpenAI's Skydive put a voice-driven AI at the controls of people's Macs, and a developer on Hacker News described an AI coding agent that may have read his secrets file. Both stories ask the same question: how much of your machine should you hand over?

**The best case for yes:** most of what we do on computers is tedious clicking, and an agent that does it while you talk frees hours a week. The risks are manageable with permissions and supervision, and refusing the tool just means falling behind people who use it.

**My view:** use these tools for chores you can check at a glance, keep them away from money, secrets and anything irreversible, and give them their own account rather than yours. The Deep Dive's lesson applies: the safety you want is the kind the software can't talk its way past.""",
   "full": [
    ("The strongest case for yes", """Start with honesty about what computer work is. A large share of it isn't thinking. It's reformatting a spreadsheet, renaming a hundred files, filling the same form fields, hunting through three menus for a setting. An engineer who spends an hour a day on that kind of work and gets it back has gained something real: more time for design, for people, for walks. OpenAI says a task that took 11 minutes took 2. Even if that's optimistic, the direction is clear.

The risks are real but familiar. We let interns, assistants and contractors work on our systems. We manage that with permissions, supervision and review, not by refusing help. An AI agent that you watch working on your screen, that you can interrupt by moving the mouse, is in some ways more supervised than a human assistant in another room. And the people who learn to use these tools well, with good habits, will outpace those who don't, the way spreadsheet users outpaced the people with ledgers.

Finally, the voice part matters for people for whom keyboards are hard: the injured, the elderly, people with disabilities. For them this isn't a convenience; it's access."""),
    ("Where I come down", """I find most of that persuasive, and I still wouldn't hand over the keys. Three reasons.

First, an agent's mistakes scale with its speed. A person who misreads a dialog box clicks the wrong button once. An agent that misreads it at ten times human speed can do a great deal before you notice. The protection isn't watching harder; it's limiting what the agent can touch.

Second, instructions aren't guards. Yesterday's Pulse and today's both make this point from engineers' own experience: a rule written into a prompt is a suggestion. A file permission, a separate user account, a sandbox is a wall. If a secret matters, put it where the agent's account physically can't read it. If an action can't be undone, a payment, a deletion, a sent email, require a human click.

Third, and this is the one that isn't technical: what happens to us. A Hacker News commenter described "a strange sense of performance anxiety" speaking to an AI that's waiting, and noticing their thinking turn "entirely verbal." Another said what the demos leave out is "hesitation and doubt," which is where a lot of good work comes from. Tools shape the people who use them. A computer you steer by hand keeps you in the loop; one you narrate to may slowly take you out of it. That's not a reason to refuse. It's a reason to choose, task by task, which kind of thinking you want to keep doing yourself."""),
    ("A practical rule", """Here's the rule I'd suggest for anyone trying these tools, including the engineers building with them: let the agent do anything you could check in ten seconds, nothing you couldn't undo in ten minutes, and nothing involving money or secrets at all. Run it under its own account. Keep the important files somewhere it can't reach. And every so often, do the tedious thing by hand anyway, so you remember how."""),
   ],
   "sources": ["Today's Machine Age and Pulse reporting on Skydive and the Hacker News 'I got hacked' thread"]},
 ]}
