# The Deep Dive. Therac-25, 1985-1987.

TURNTABLE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 440" width="760" height="440" font-family="Georgia,serif">
<rect width="760" height="440" fill="#fff"/>
<rect x="30" y="40" width="200" height="60" fill="#eee" stroke="#000" stroke-width="3"/>
<text x="130" y="77" font-size="19" text-anchor="middle">accelerator</text>
<line x1="230" y1="70" x2="330" y2="70" stroke="#000" stroke-width="5"/>
<polygon points="330,70 316,62 316,78" fill="#000"/>
<text x="280" y="55" font-size="16" text-anchor="middle">beam</text>
<circle cx="420" cy="150" r="110" fill="#f4f4f4" stroke="#000" stroke-width="3"/>
<text x="420" y="285" font-size="18" text-anchor="middle">the turntable</text>
<rect x="390" y="50" width="60" height="40" fill="#555" stroke="#000" stroke-width="2"/>
<text x="560" y="62" font-size="16">X-ray position:</text><text x="560" y="82" font-size="16">tungsten target +</text><text x="560" y="102" font-size="16">flattening filter</text>
<line x1="555" y1="75" x2="452" y2="70" stroke="#000" stroke-width="1.5"/>
<rect x="320" y="135" width="40" height="30" fill="#fff" stroke="#000" stroke-width="2"/>
<text x="200" y="150" font-size="16" text-anchor="end">Electron position:</text><text x="200" y="170" font-size="16" text-anchor="end">scanning magnets</text><text x="200" y="190" font-size="16" text-anchor="end">spread the beam</text>
<line x1="205" y1="160" x2="318" y2="150" stroke="#000" stroke-width="1.5"/>
<rect x="400" y="215" width="40" height="30" fill="#fff" stroke="#000" stroke-width="2" stroke-dasharray="4 3"/>
<text x="560" y="230" font-size="16">Field-light position:</text><text x="560" y="250" font-size="16">a mirror and lamp,</text><text x="560" y="270" font-size="16">no beam intended</text>
<line x1="555" y1="240" x2="442" y2="230" stroke="#000" stroke-width="1.5"/>
<rect x="60" y="318" width="640" height="94" fill="#fff" stroke="#000" stroke-width="2"/>
<text x="380" y="348" font-size="17" text-anchor="middle">X-ray mode runs the beam at roughly 100 times electron-mode current,</text>
<text x="380" y="372" font-size="17" text-anchor="middle">because the target absorbs most of it. With the target out of the way,</text>
<text x="380" y="394" font-size="17" text-anchor="middle">that current goes straight into the patient.</text>
</svg>"""

TIMELINE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 330" width="780" height="330" font-family="Georgia,serif">
<rect width="780" height="330" fill="#fff"/>
<line x1="40" y1="160" x2="750" y2="160" stroke="#000" stroke-width="3"/>
<g font-size="15" text-anchor="middle">
<line x1="70" y1="150" x2="70" y2="170" stroke="#000" stroke-width="3"/><text x="70" y="140">Jun 1985</text><text x="70" y="195">Marietta, GA</text><text x="70" y="214">injured</text>
<line x1="170" y1="150" x2="170" y2="170" stroke="#000" stroke-width="3"/><text x="170" y="120">Jul 1985</text><text x="170" y="235">Hamilton, ON</text><text x="170" y="254">injured</text>
<line x1="300" y1="150" x2="300" y2="170" stroke="#000" stroke-width="3"/><text x="300" y="140">Dec 1985</text><text x="300" y="195">Yakima, WA</text><text x="300" y="214">injured</text>
<line x1="450" y1="150" x2="450" y2="170" stroke="#000" stroke-width="3"/><text x="450" y="120">Mar 1986</text><text x="450" y="235">Tyler, TX</text><text x="450" y="254">died</text>
<line x1="530" y1="150" x2="530" y2="170" stroke="#000" stroke-width="3"/><text x="530" y="140">Apr 1986</text><text x="530" y="195">Tyler, TX</text><text x="530" y="214">died</text>
<line x1="700" y1="150" x2="700" y2="170" stroke="#000" stroke-width="3"/><text x="700" y="120">Jan 1987</text><text x="700" y="235">Yakima, WA</text><text x="700" y="254">died</text>
</g>
<rect x="430" y="270" width="120" height="44" fill="#ddd" stroke="#000" stroke-width="1"/>
<text x="490" y="290" font-size="14" text-anchor="middle">"Malfunction 54"</text><text x="490" y="307" font-size="14" text-anchor="middle">race condition</text>
<rect x="640" y="270" width="120" height="44" fill="#ddd" stroke="#000" stroke-width="1"/>
<text x="700" y="290" font-size="14" text-anchor="middle">counter</text><text x="700" y="307" font-size="14" text-anchor="middle">rollover</text>
<text x="390" y="30" font-size="18" text-anchor="middle" font-weight="bold">Six known massive overdoses, eleven machines in service</text>
</svg>"""

RACE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 300" width="780" height="300" font-family="Georgia,serif">
<rect width="780" height="300" fill="#fff"/>
<text x="20" y="40" font-size="17" font-weight="bold">Operator</text>
<text x="20" y="150" font-size="17" font-weight="bold">Machine</text>
<line x1="120" y1="60" x2="760" y2="60" stroke="#000" stroke-width="1"/>
<line x1="120" y1="170" x2="760" y2="170" stroke="#000" stroke-width="1"/>
<rect x="130" y="35" width="150" height="40" fill="#eee" stroke="#000" stroke-width="2"/><text x="205" y="60" font-size="15" text-anchor="middle">types "x" (X-ray)</text>
<rect x="300" y="35" width="190" height="40" fill="#ddd" stroke="#000" stroke-width="2"/><text x="395" y="60" font-size="15" text-anchor="middle">cursors up, fixes to "e"</text>
<rect x="510" y="35" width="110" height="40" fill="#eee" stroke="#000" stroke-width="2"/><text x="565" y="60" font-size="15" text-anchor="middle">presses B</text>
<rect x="280" y="145" width="320" height="40" fill="#bbb" stroke="#000" stroke-width="2"/><text x="440" y="170" font-size="15" text-anchor="middle">sets bending magnets: about 8 seconds</text>
<rect x="610" y="145" width="140" height="40" fill="#555" stroke="#000" stroke-width="2"/><text x="680" y="170" font-size="15" text-anchor="middle" fill="#fff">fires</text>
<line x1="395" y1="80" x2="395" y2="140" stroke="#000" stroke-width="2" stroke-dasharray="5 4"/>
<text x="400" y="115" font-size="15" font-style="italic">edit lands while the task is busy;</text>
<text x="400" y="133" font-size="15" font-style="italic">part of the setup never sees it</text>
<text x="390" y="230" font-size="16" text-anchor="middle">Screen says electron mode. Hardware is half in one mode, half in the other.</text>
<text x="390" y="256" font-size="16" text-anchor="middle">Only a fast, experienced operator could finish the edit inside the window.</text>
</svg>"""

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "One long story with a free-body diagram hiding in it. Today: a cancer-treatment machine that killed patients only when its operators got good at their jobs. Content note: this story describes radiation injuries plainly but without gore.",
 "stories": [
  {"id": "therac", "label": "History · Investigation · Facts from the published record",
   "headline": "Malfunction 54: the radiation machine that only hurt people when the operator typed fast",
   "condensed": """Between 1985 and 1987, a radiation-therapy machine called the **Therac-25** gave six known patients massive overdoses, sometimes a hundred times the intended dose. At least three died of their injuries.

The machine was more advanced than its predecessors in one important way: its makers, **Atomic Energy of Canada Limited (AECL)**, had removed the hardware safety interlocks and trusted the software to keep the beam safe. The software had bugs, including a race condition that only struck when an experienced operator edited the treatment settings quickly.

For more than a year, the manufacturer insisted overdoses were impossible. The bug was finally found not by AECL but by a hospital physicist in Tyler, Texas, and a radiation therapist who sat at the console and practiced typing until the machine broke. It became the founding case study of software safety, and every engineer who writes code for machines that can hurt people should know it.""",
   "art": [(TURNTABLE, "How the Therac-25 made two kinds of beam. A turntable put different hardware in the beam's path. Drawn by the staff from published descriptions; not to scale."), (TIMELINE, "The six known accidents. Two different software faults were eventually identified. Drawn by the staff from Leveson and Turner's 1993 investigation.")],
   "full": [
    ("A machine that could do two things", """Radiation therapy kills cancer cells by damaging their DNA faster than they can repair it. A medical linear accelerator does it by speeding electrons up to nearly the speed of light, then aiming them at the tumor. Shallow tumors can be treated with the electron beam directly, spread out by magnets into an even field. Deep tumors need X-rays, made by slamming the electrons into a heavy metal target, usually tungsten. The target converts only a small fraction of the beam's energy into X-rays, so X-ray mode needs a far more intense electron beam, roughly a hundred times the current.

That ratio is the hazard at the center of this story. If the machine ever runs at X-ray-mode intensity without the target in the way, the patient takes the full, concentrated electron beam.

AECL, a Canadian government corporation, had built earlier machines with a French company, CGR: the Therac-6 and the Therac-20. The Therac-25 was AECL's own, a clever "double-pass" design that folded the accelerator back on itself to make a powerful machine more compact. The turntable in the drawing above rotated different hardware into the beam: the target and flattening filter for X-rays, scanning magnets for electrons, and a mirror and light for aiming. The first units shipped around 1982. Eleven were installed, five in the United States and six in Canada."""),
    ("The decision that mattered", """The Therac-20 had hardware interlocks: physical circuits, independent of the computer, that would stop the beam if the turntable wasn't where it should be. The Therac-25 took most of them out. The computer would handle it.

On paper this was reasonable. The software was largely inherited from the earlier machines, where it had run for years without known incidents. Software doesn't wear out. A computer can check many more conditions than a relay can. AECL's safety analysis, as later investigators described it, treated software as essentially reliable and focused on hardware failures.

What nobody had fully absorbed yet was that the old software had been running with the hardware interlocks underneath it. If it had ever made a dangerous mistake, the relays had quietly caught it. There was no record of software failures because the hardware had been hiding them.

The code was written by one programmer, in assembly language for a DEC PDP-11 minicomputer, running a custom real-time operating system that let several tasks run at once: one handling the keyboard, one setting the magnets, one watching the turntable. Investigators later found little documentation, little independent review, and testing that was mostly done on the assembled machine rather than on the software by itself."""),
    ("June 1985: Marietta, Georgia", """The first known accident was at the Kennestone Regional Oncology Center in Marietta, in June 1985. A woman receiving follow-up radiation after breast cancer surgery told the operator she'd been burned. The operator said that wasn't possible. Over the following weeks she developed a severe radiation injury; she later lost the breast and the use of her arm and shoulder. She sued AECL and the hospital.

The hospital physicist asked AECL whether the machine could have overdosed her. AECL said no. There was no formal reporting requirement that would have forced the question further, and no other site was told."""),
    ("July 1985: Hamilton, Ontario", """A month later, at the Ontario Cancer Foundation in Hamilton, the machine stopped partway through a treatment with an error message and a display reading that no dose had been delivered. The operator, trained to treat such messages as routine, pressed P, for proceed. The machine allowed up to five tries before shutting down. She pressed P five times.

The patient, a woman being treated for cervical cancer, complained of burning. She died that November of her cancer, but an autopsy found radiation damage so severe that, had she lived, she would have needed a hip replacement.

AECL couldn't reproduce the fault. It suspected a turntable position microswitch, redesigned it, and told customers the fix had greatly improved safety. Investigators later noted that AECL never established that the microswitch had actually caused the Hamilton overdose."""),
    ("December 1985: Yakima, Washington", """At Yakima Valley Memorial Hospital, a woman developed a striped pattern of reddened skin on her hip after a treatment, a pattern matching the slots in the machine's beam-shaping hardware. The hospital wrote to AECL. AECL answered that an overdose was impossible and that no similar incidents had been reported. Both statements were, by then, untrue: Marietta and Hamilton had both happened. The patient survived."""),
    ("March 21, 1986: Tyler, Texas", """The East Texas Cancer Center had been using its Therac-25 for about two years without trouble. On March 21, a man came in for his ninth treatment of a tumor on his upper back.

The operator was experienced and fast. She typed the prescription, noticed she'd entered "x" for X-ray mode when the prescription called for electrons, moved the cursor up, changed it to "e," and pressed B to start the beam. The machine stopped and displayed "MALFUNCTION 54," with a dose reading suggesting too little had been delivered. The manual didn't explain what Malfunction 54 meant. She pressed P to proceed.

The patient was already getting up. He said later it felt like being hit with an electric shock, or having hot coffee poured on his back. The video monitor was unplugged that day and the intercom was broken; the operator didn't know he'd been hurt until he was pounding on the door.

AECL's engineers came, tested the machine, couldn't make anything happen, and told the hospital, as they'd told others, that the machine couldn't overdose a patient. One suggested he'd had an electric shock. The hospital's physicist had the machine checked for electrical faults; there were none. It was returned to service. The patient's injuries were catastrophic. He died about five months later. Later estimates put his dose in the thousands to tens of thousands of rads; his prescription was 180."""),
    ("April 11, 1986: the same room", """Three weeks later, the same operator treated a man for skin cancer on the side of his face. She entered the prescription, noticed the same kind of mistake, fixed it with the cursor, and pressed B. Malfunction 54. The patient moaned and cried out over the intercom, which had been fixed. He died on May 1.

This time the hospital's physicist, **Fritz Hager**, did not accept AECL's answer. He and the operator sat down at the console and tried to make it happen again. They reconstructed exactly what she'd typed. Nothing happened. Then they tried doing it as she had, quickly, the way a therapist does after hundreds of treatments. Malfunction 54 appeared.

They had found it. The fault only appeared when the editing was done fast: within about eight seconds, the time the machine took to set its bending magnets after the prescription was entered. Hager measured the dose the machine delivered in that condition. It was enormous. AECL, told the precise sequence, reproduced it too."""),
    ("What was actually wrong", """The diagram below shows the shape of the bug, simplified. When the operator finished entering the prescription, one task began setting up the machine: moving the magnets, which took several seconds. Meanwhile the keyboard task let the operator keep editing. The software had a flag meant to signal that data entry was complete, and the setup routine checked for changes at certain points, not continuously. If the operator changed the mode during the magnet-setting window and finished before the setup moved on, part of the machine was set for the new mode and part for the old. The screen, which reflected what the operator had typed, said electron mode. The beam intensity, in effect, was still set for X-rays. Nothing physical stood in the way.

Investigators later found that the bug, or something like it, also existed in the Therac-20. There, the hardware interlocks did what they were built for: the machine blew fuses and shut down. Nobody had ever investigated the blown fuses as a software problem."""),
    ("January 1987: the second bug", """AECL filed a corrective action plan with the US Food and Drug Administration, which declared the machine defective. Software changes were made; hardware interlocks were promised. Then, in January 1987, at Yakima again, another patient was overdosed and later died. This was a different bug.

A variable in the software, a single byte, was incremented every time a setup check ran, and the software used it as a sign that a check was needed: a nonzero value meant "check the turntable position." A single byte holds values up to 255. On every 256th pass, it rolled over to zero. If the operator happened to press the "set" button at exactly that moment, the position check was skipped. The odds were low on any one try. The machine made many tries a second while it waited. Eventually, someone hit the moment."""),
    ("The aftermath", """The machines were fixed with independent hardware interlocks, among other changes, and returned to service. The FDA's handling of the case contributed to stronger medical-device reporting rules. In 1993, Nancy Leveson, then at the University of Washington, and Clark Turner published the definitive investigation in IEEE Computer, and it has been required reading in software engineering courses ever since.

Their conclusions weren't about one programmer. They pointed to overconfidence in software; reuse of old code without understanding what had been protecting it; error messages so cryptic and so frequent that operators learned to press P; safety analysis that didn't consider software failure modes; no independent review; and a manufacturer that answered every report with "impossible" instead of "show us." """),
    ("Why it still matters", """I'll tell you why this one's in the paper this week. Every story in this morning's Machine Age and Watchtower is a version of the Therac question: when you let a fast, capable system act without an independent physical check, what's catching the mistakes you haven't imagined yet? The Therac-25's software passed its tests. It worked hundreds of times in Tyler. It failed only in a timing window that a skilled human created by being good at the job, and the failure was invisible on the screen.

The lesson engineers took is called defense in depth: the software can be smart, but there should be a dumb, independent thing underneath it that physically cannot let the dangerous state happen. In mechanical terms, it's the shear pin, the relief valve, the fuse. In 1985 the fuse had been designed out to save cost and complexity. The people who paid for that were the patients in Marietta, Hamilton, Yakima and Tyler, and the operators who were told, over and over, that what they'd just seen couldn't happen."""),
   ],
   "analysis": """Gus's note: the hero of this story is a hospital physicist who refused to accept "it can't happen" and an operator brave enough to sit back down at the machine that had just killed her patient and try to make it do it again. If you've ever been told a failure is impossible by the people who designed the system, remember Fritz Hager. Reproduce it first. Argue second.""",
   "sources": ["Nancy G. Leveson and Clark S. Turner, 'An Investigation of the Therac-25 Accidents,' IEEE Computer, July 1993 (the account this story follows; details are as remembered by the staff from that paper and should be checked against it)", "Nancy Leveson, Safeware: System Safety and Computers, Addison-Wesley, 1995, Appendix A"]},
 ]}
SECTION["stories"][0]["art"].append((RACE, "The Malfunction 54 race condition, simplified. A fast edit landed while the setup task was busy and was only partly applied. Drawn by the staff."))
SECTION["stories"].append({"id": "therac-after", "label": "Explainer · What changed",
   "headline": "After the Therac: how software that can hurt you is built now",
   "condensed": """The Therac-25 accidents helped turn software safety from an afterthought into an engineering discipline. Three changes stand out.

**Process standards.** Medical device software is now built under standards such as **IEC 62304**, which classifies software by how much harm it could cause and requires more rigorous development, documentation, testing and risk analysis for the dangerous classes.

**Hazard analysis that includes software.** Methods that ask "what could the software do wrong, and what then?" are now routine, instead of treating code as perfectly reliable.

**Independent physical safeguards.** For the worst hazards, designers add protection that doesn't depend on the main software at all: hardware interlocks, independent monitoring circuits, physical limits.""",
   "full": [
    ("Why process isn't enough on its own", """Standards like IEC 62304 don't guarantee good software; they guarantee that you've written down what you intended, checked it against requirements, and traced every hazard to a control. That's a lot. It would have caught several of the Therac's failings: the cryptic error messages, the missing documentation, the lack of independent testing.

But the deepest Therac lesson is about something process can miss: hidden assumptions. The old software seemed proven because it had run for years, but it had run on top of hardware that silently absorbed its errors. When the hardware changed, the software's history meant nothing. Every time a system is reused in a new setting, someone has to ask what was protecting it in the old one."""),
    ("Nancy Leveson's next idea", """Leveson, now at MIT, went on to argue that accidents in complex systems are rarely simple chains of individual failures, the classic "root cause" picture. Instead, they emerge from unsafe interactions among parts that each work as designed, and from control structures (including people and organizations) that fail to enforce safety limits. Her approach, called STAMP, treats safety as a control problem: who and what is supposed to keep the system within safe bounds, and how could each controller get the wrong picture? In the Therac case, the controllers who got the wrong picture included the software, the operators who were taught that errors were routine, and a company that kept telling hospitals overdoses were impossible.

That framing is increasingly used for exactly the kinds of systems in this morning's AI stories: autonomous vehicles, aircraft automation, and now AI agents. It asks the right question. Not "will the software fail?" It will. The question is: when it does, what catches it?"""),
   ],
   "sources": ["IEC 62304, Medical device software: software life cycle processes (general description)", "Nancy Leveson, Engineering a Safer World, MIT Press, 2011"]})
