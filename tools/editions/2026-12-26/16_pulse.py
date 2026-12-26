# The Pulse, Sat Dec 26, 2026. Hacker News front page and comments, read
# directly via the public HN API about 4:55 a.m. PST. Read-only; nothing posted.

SECTION = {
 "name": "The Pulse", "writer": "Murmur McGillicuddy",
 "intro": "The forums, so you don't have to. Today half of them are jumpy and the other half are reading novels. Guess which half sounded better.",
 "stories": [
  {"id": "pulse-mood", "label": "Pulse · Hacker News, read directly; articles not read",
   "headline": "The mood: somebody found a stranger in their laptop, and everybody checked their own",
   "condensed": """**The scare** (612 points): a man running **NixOS**, a careful person's version of Linux, found a **backdoor** on his laptop dressed up as a program called "nix-update." It sat in a folder where programs aren't supposed to live. Coming two days after the hidden key in anacron, it hit a nerve.

**What the thread worked out:** it seems to be **his** laptop and not the system everyone uses. Something he installed probably brought it along. Nobody knows what.

**The best advice in it**, from several people: keep your experiments in a separate **container**, and let updates sit for **a week or two** before you take them. Most poisoned software is caught within days. The patient person never meets it.

**The saddest question:** "Genuinely curious what do people feel is safe anymore?" The answer with the most charm was two words long. **Pen and paper.** I'm biased, but I'd add newsprint.""",
   "full": [],
   "sources": ["Hacker News item 51050196 and comments via hacker-news.firebaseio.com, about 4:55 a.m. PST Dec 26, 2026"]},

  {"id": "pulse-books", "label": "Pulse · Hacker News, read directly",
   "headline": "Worth your time: seven hundred comments about novels, and hardly an argument among them",
   "condensed": """**The question** (474 points, 713 comments): what **fiction** have you been reading this year? The person who asked had finally finished __A Tale of Two Cities__ and had surrendered to __Ulysses__ for the third time.

**What came up over and over:**

- __Dungeon Crawler Carl__, by **Matt Dinniman**. The premise sounds like a throwaway joke, and one doubter after another came back converted. Several insist on the **audiobook**.
- **Adrian Tchaikovsky**'s __Children of Time__, about what else might grow a mind if it had the chance.
- **Patrick O'Brian**'s sea stories. One man has read all twenty-odd of them three times in twenty years. The advice to beginners is to see the film first and not to mind the rigging.
- __Lonesome Dove__. "Great characters, really emotional."
- __Piranesi__, by **Susanna Clarke**, a short, strange, kind book about a man in an endless house.
- __Jurassic Park__. "Surprisingly deep."

**The one I wrote down:** a reader is going through a Stanislaw Lem novel in Polish that has never been put into English, and is taking it "really slow," on purpose, so as not to run out.

The Deficit Desk has a word on all this today. It turns out we're short of it.""",
   "full": [],
   "sources": ["Hacker News item 51053147 and comments, read directly about 4:55 a.m. PST Dec 26, 2026"]},

  {"id": "pulse-small", "label": "Pulse · Hacker News, read directly; articles not read",
   "headline": "Below the fold: a new Freenet, the telephone at 150, and a cube root that goes backwards",
   "condensed": """**Freenet 1.0** (1,229 points): the name's from 1999 and so is its author, **Ian Clarke**, but the thing is new. The old one hid who you were. This one mostly doesn't. It aims to run services on everybody's computers so that no company owns them. Mr. Clarke answered questions all day, including one from a man who couldn't get it to **stop running**. "Yes, you found a bug."

**The telephone is 150** (112): **Charles Babbage** had been keen on speaking tubes, someone pointed out, and worried over how far a voice would carry down a pipe. The reply: "I often ask the wrong questions when trying to solve problems." He was thinking about the tube. Mr. Bell thought about the voice.

**The Grug Brained Developer** (683) is back, as it is every year. It's an essay on programming in caveman talk, and its chief teaching is that **complexity very, very bad**.

**A cube root that isn't monotonic** (11 points, and it deserved more): in a widely used math library, there are apparently numbers where a **slightly bigger** input gives a **slightly smaller** cube root. The error's far down in the last digit. It's harmless until some program assumes it can't happen.

**Facial recognition in London** (47) and **the Teletext Museum** (79) sat a few lines apart. I'd rather live near the second.""",
   "full": [
    ("What it means for a cube root to go backwards", """A computer keeps only so many digits, about sixteen of them for ordinary work. So nearly every answer is **rounded**, and a good library promises that the rounding is off by no more than a hair.

Now take two inputs that are next-door neighbors, with nothing in between them. Their true cube roots are closer together than the computer can show. If the library rounds the first one up by a hair and the second down by a hair, the bigger number gets the smaller root. Both answers are within the promise. Together they're **absurd**.

Does anybody get hurt? Suppose a program hunts for an answer by halving: too high, go lower; too low, go higher. It takes for granted that up is up. On that one pair, it could wobble back and forth for good. That's a fine example of how things fail in general. Each part was in tolerance. Nobody had checked the **order**."""),
   ],
   "sources": ["Hacker News items 51052051, 51054657, 51049398, 51058956, 51059804 and 51048642, and comments where there were any, read directly about 4:55 a.m. PST Dec 26, 2026", "Floating-point rounding: general background (staff)"]},
 ]}
