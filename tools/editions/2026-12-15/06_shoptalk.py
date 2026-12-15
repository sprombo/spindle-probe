KERNEL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 300" width="780" height="300" font-family="Georgia,serif">
<rect width="780" height="300" fill="#fff"/>
<rect x="20" y="40" width="200" height="90" fill="#eee" stroke="#000" stroke-width="2"/>
<text x="120" y="70" font-size="16" text-anchor="middle">The paper</text><text x="120" y="92" font-size="15" text-anchor="middle">(what humans read)</text><text x="120" y="114" font-size="15" text-anchor="middle">"abc holds"</text>
<rect x="290" y="40" width="200" height="90" fill="#ddd" stroke="#000" stroke-width="2"/>
<text x="390" y="70" font-size="16" text-anchor="middle">Formal statement</text><text x="390" y="92" font-size="15" text-anchor="middle">(a Lean type)</text><text x="390" y="114" font-size="15" text-anchor="middle">a few dozen lines</text>
<rect x="560" y="40" width="200" height="90" fill="#bbb" stroke="#000" stroke-width="2"/>
<text x="660" y="70" font-size="16" text-anchor="middle">Formal proof</text><text x="660" y="92" font-size="15" text-anchor="middle">(a Lean program)</text><text x="660" y="114" font-size="15" text-anchor="middle">millions of lines</text>
<line x1="220" y1="85" x2="288" y2="85" stroke="#000" stroke-width="3"/><polygon points="288,85 276,79 276,91" fill="#000"/>
<line x1="490" y1="85" x2="558" y2="85" stroke="#000" stroke-width="3"/><polygon points="558,85 546,79 546,91" fill="#000"/>
<text x="255" y="170" font-size="15" text-anchor="middle" font-weight="bold">Gap 1:</text><text x="255" y="190" font-size="15" text-anchor="middle">humans must check</text><text x="255" y="210" font-size="15" text-anchor="middle">the translation</text>
<text x="525" y="170" font-size="15" text-anchor="middle" font-weight="bold">Gap 2:</text><text x="525" y="190" font-size="15" text-anchor="middle">the kernel checks this</text><text x="525" y="210" font-size="15" text-anchor="middle">mechanically</text>
<text x="390" y="260" font-size="16" text-anchor="middle">You only need to trust the statement, the kernel, and the axioms listed.</text>
<text x="390" y="284" font-size="16" text-anchor="middle">Never the proof itself, however long or unreadable.</text>
</svg>"""


ORBIT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 380" width="760" height="380" font-family="Georgia,serif">
<rect width="760" height="380" fill="#fff"/>
<circle cx="300" cy="200" r="60" fill="#ddd" stroke="#000" stroke-width="3"/><text x="300" y="206" font-size="16" text-anchor="middle">Earth</text>
<circle cx="300" cy="200" r="160" fill="none" stroke="#000" stroke-width="3"/>
<circle cx="300" cy="200" r="135" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="7 5"/>
<rect x="452" y="140" width="18" height="18" fill="#000"/><text x="480" y="140" font-size="15">target, higher orbit</text>
<rect x="420" y="250" width="14" height="14" fill="#fff" stroke="#000" stroke-width="2"/><text x="450" y="285" font-size="15">chaser, lower orbit:</text><text x="450" y="304" font-size="15">shorter path, faster lap</text>
<text x="560" y="40" font-size="15">To catch up: slow down,</text><text x="560" y="60" font-size="15">drop lower, lap faster,</text><text x="560" y="80" font-size="15">then burn forward to</text><text x="560" y="100" font-size="15">rise and meet it.</text>
</svg>"""

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Two explainers tied to the news: how a computer can check a proof no human will ever read, and how a laptop's tilt sensor can hear you type.",
 "stories": [
  {"id": "lean", "label": "Explainer",
   "headline": "How do you check a proof that's 14 million lines long? You don't. You check the checker",
   "condensed": """The AI math stories in the Machine Age all lean (sorry) on one idea: a proof assistant called **Lean**. Here's the engineering of it in four sentences.

A mathematical statement is written as a **type**, and a proof is a **program** of that type. A small, carefully audited piece of software, the **kernel**, checks that every step of the program follows the rules of logic. If the kernel accepts it, the statement is true, given the axioms and assuming the kernel is correct. You never have to read or trust the proof itself, only the statement, the kernel and the list of axioms used.

That's why a 14-million-line proof can be checked in hours. It's also why the important argument now is about the **statement**: did someone formalize the right claim?""",
   "art": [(KERNEL, "Where trust lives in a machine-checked proof. Drawn by the staff.")],
   "full": [
    ("Proofs as programs", """The deep idea behind Lean is over fifty years old and has a name: the Curry-Howard correspondence. It says that logic and programming are, at a certain level, the same thing. A proposition corresponds to a type. A proof of the proposition corresponds to a program that produces a value of that type. "A implies B" is the type of functions that turn evidence for A into evidence for B. To prove "for every number n, P(n)," you write a function that, given any n, returns a proof of P(n).

Once you see it that way, checking a proof is type-checking a program, which is something compilers have done reliably for decades. Lean's kernel is the type-checker. It is kept small on purpose, small enough that experts can read and audit all of it, and there are independent re-implementations of the checker that can be run as a second opinion."""),
    ("What the kernel doesn't do", """The kernel doesn't care what the definitions mean. If you define "prime" wrongly, or write the abc conjecture with the inequality backwards, the kernel will happily check a proof of your wrong statement. This is gap 1 in the diagram, and it's where all the human attention now goes.

The second worry is axioms. Lean lets you declare new axioms, unproven assumptions. Declare a false one and you can prove anything. So checkers run a command that lists every axiom a theorem ultimately depends on. A clean result depends only on the standard three or so that mathematicians already accept. Anything else is a red flag.

The third is that "true" means "true relative to Lean's foundations." Those foundations are a version of type theory that mathematicians broadly accept as at least as safe as standard set theory. Nobody seriously worries about that layer for results like these."""),
    ("What Sutherland's checks did", """As described on his verification page and in coverage, MIT's Andrew Sutherland rebuilt the projects from source, ran them through independent checking tools, compared the formal statements against reference statements, and checked the axiom lists. One of OpenAI's files failed a comparison tool, and he traced it to an auxiliary proof Lean had generated differently in two places, not to a problem with any statement. That is what good verification looks like: boring, specific and reproducible.

What it can't do is make 14 million lines with scrambled names teachable. A proof is supposed to explain why something is true, not just certify that it is. Mathematicians may end up with certainty and no understanding, which would be a new situation in the history of the field. Some think AI will help close that gap too: if a machine found the proof, perhaps a machine can find the short one."""),
    ("If you want to play", """Lean is free and open source. The community's "Natural Number Game" teaches the basics in a web browser by having you prove facts about addition from scratch. It's an evening's puzzle and a surprisingly good way to understand why "proved" now has a machine-checkable meaning. It needs a regular computer, not the Kindle."""),
   ],
   "sources": ["Lean theorem prover documentation and community resources (general background)", "Coverage of Andrew Sutherland's verification page, as cited in today's Machine Age"]},

  {"id": "keytremor", "label": "Explainer · Security",
   "headline": "Your laptop can feel you type: side channels, from a 2011 iPhone to a 2026 MacBook",
   "condensed": """A project shared on Hacker News Monday, **keytremor**, reads keystrokes from the motion sensor built into recent MacBooks. Each key press shakes the chassis in a slightly different way depending on where the key is, and a model trained on those vibrations can guess what was typed. It's based on a research paper posted this fall.

This is a **side channel**: information leaking through a physical effect nobody designed as an output. Typing has always leaked. A 2011 paper showed an iPhone lying on a desk could recover words typed on a nearby keyboard through its accelerometer. Microphones work even better, commenters noted.""",
   "full": [
    ("Why it works", """A keyboard is a mechanical structure. Press a key near the left hinge and the case rocks one way; press near the trackpad and it flexes another. The sensor (an accelerometer, sometimes with a gyroscope) measures those tiny motions many times a second. Each key leaves a signature: the direction and size of the jolt, and how it rings down afterward. A classifier learns which signature goes with which key, and language statistics clean up the guesses, the same way autocorrect does.

One commenter laid out the other trick: even without knowing which signature is which key, you can cluster the signatures and then treat the result as a simple substitution cipher, the kind newspaper puzzle pages print. English letter frequencies crack it."""),
    ("Should you worry?", """For most people, no. Reading the motion sensor requires software already running on your machine, and malware on your machine has easier ways to read your keystrokes. Side channels matter most where the attacker can't run code but can sense: a phone set beside a keyboard, a microphone on a video call, a laser bounced off a window. The engineering lesson is general and worth keeping: every physical system leaks information through its vibrations, its power draw, its timing and its heat. Security that ignores physics has a hole in it."""),
   ],
   "sources": ["keytremor project on GitHub, and Hacker News discussion, Dec 14, 2026", "arXiv paper 2609.21569, as linked by a Hacker News commenter (not read in full)", "Marquardt et al., '(sp)iPhone,' ACM CCS 2011, as cited by a commenter"]},
  {"id": "rendezvous", "label": "Explainer · Space",
   "headline": "How to catch a spacecraft: why you slow down to speed up",
   "condensed": """Sixty-one years ago today, Gemini 6A met Gemini 7 in orbit (see This Day in History). It took NASA's best pilots and engineers months to learn how, because orbital rendezvous runs on physics that feels backwards.

In orbit, **a lower orbit is a faster orbit**. The closer you are to Earth, the faster you must go to keep falling around it instead of into it, and the shorter the lap. So if your target is ahead of you, you don't fire your engine forward. You fire it **backward**, drop into a slightly lower orbit, and lap the target from below. Then you fire forward to climb back up and arrive alongside.

Fire forward first, the instinctive move, and you rise into a higher, slower orbit and fall farther behind.""",
   "art": [(ORBIT, "The basic rendezvous trick, greatly exaggerated. Drawn by the staff.")],
   "full": [
    ("The numbers behind the intuition", """For a circular orbit, the speed needed is the square root of Earth's gravitational parameter divided by the orbit's radius. Smaller radius, higher speed. The period, the time for one lap, grows with the radius to the power one and a half; that's Kepler's third law. Put together, a spacecraft a few miles below another goes a little faster on a slightly shorter track, and gains on it every lap.

The trick is that changing your speed changes your orbit's shape, not just your pace. A forward burn doesn't make you go faster around the same circle; it raises the far side of your orbit, and on that higher arc you slow down. Gemini's astronauts trained for this with charts and onboard computers, and Buzz Aldrin, who wrote his MIT doctoral thesis on crewed orbital rendezvous, became the program's resident expert. Apollo's whole plan, a lunar module launching from the Moon to meet the command module in lunar orbit, rested on it."""),
    ("Why it's still hard", """Modern spacecraft dock with the space station automatically, using radar, lidar and cameras, but the physics is the same and so are the dangers. A small error in timing means a large error a half-orbit later. Close in, thruster exhaust can push the target around. And the last few feet are flown slowly on purpose: at docking speeds of a few inches per second, a mistake is a bump, not a crash. The same idea runs through this whole paper today. Go slow where the consequences are big."""),
   ],
   "sources": ["NASA history of Project Gemini (public domain), general background", "Standard orbital mechanics (vis-viva equation, Kepler's third law)"]},
 ]}
