# The Deep Dive, Wed Dec 16, 2026: the Hyatt Regency walkway collapse, 1981.
# Written from the published record (NBS investigation report, 1982; Missouri
# licensing board findings; contemporary reporting). No live sources needed.

def hanger_diagram():
    W, H = 800, 430
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]
    def panel(x0, title, split):
        g = []
        g.append('<text x="%d" y="28" font-size="20" text-anchor="middle" font-weight="bold">%s</text>' % (x0 + 170, title))
        # ceiling
        g.append('<rect x="%d" y="45" width="340" height="16" fill="#555"/>' % x0)
        g.append('<text x="%d" y="58" font-size="14" fill="#fff">ceiling truss</text>' % (x0 + 8))
        # 4th floor box beam
        g.append('<rect x="%d" y="165" width="240" height="26" fill="#ddd" stroke="#000" stroke-width="2"/>' % (x0 + 50))
        g.append('<text x="%d" y="183" font-size="15" text-anchor="middle">4th-floor walkway beam</text>' % (x0 + 170))
        # 2nd floor box beam
        g.append('<rect x="%d" y="330" width="240" height="26" fill="#ddd" stroke="#000" stroke-width="2"/>' % (x0 + 50))
        g.append('<text x="%d" y="348" font-size="15" text-anchor="middle">2nd-floor walkway beam</text>' % (x0 + 170))
        rx = x0 + 170
        if not split:
            g.append('<line x1="%d" y1="61" x2="%d" y2="372" stroke="#000" stroke-width="5"/>' % (rx, rx))
            g.append('<rect x="%d" y="191" width="22" height="9" fill="#000"/>' % (rx - 11))
            g.append('<rect x="%d" y="356" width="22" height="9" fill="#000"/>' % (rx - 11))
            g.append('<text x="%d" y="215" font-size="15">nut here holds</text>' % (rx + 16))
            g.append('<text x="%d" y="233" font-size="15" font-weight="bold">P (one walkway)</text>' % (rx + 16))
            g.append('<text x="%d" y="110" font-size="15">one long rod</text>' % (rx + 12))
            g.append('<text x="%d" y="128" font-size="15">carries 2P to ceiling</text>' % (rx + 12))
        else:
            g.append('<line x1="%d" y1="61" x2="%d" y2="200" stroke="#000" stroke-width="5"/>' % (rx - 40, rx - 40))
            g.append('<line x1="%d" y1="158" x2="%d" y2="372" stroke="#000" stroke-width="5"/>' % (rx + 40, rx + 40))
            g.append('<rect x="%d" y="191" width="22" height="9" fill="#000"/>' % (rx - 51))
            g.append('<rect x="%d" y="153" width="22" height="9" fill="#000"/>' % (rx + 29))
            g.append('<rect x="%d" y="356" width="22" height="9" fill="#000"/>' % (rx + 29))
            g.append('<text x="%d" y="225" font-size="15">nut here now holds</text>' % (x0 + 20))
            g.append('<text x="%d" y="243" font-size="15" font-weight="bold">P + P = 2P</text>' % (x0 + 20))
            g.append('<text x="%d" y="110" font-size="15">upper rod</text>' % (rx - 34))
            g.append('<text x="%d" y="285" font-size="15">lower rod hangs</text>' % (rx + 50))
            g.append('<text x="%d" y="303" font-size="15">from the beam</text>' % (rx + 50))
        # load arrows
        for yy in (191, 356):
            g.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="2"/>' % (x0 + 70, yy, x0 + 70, yy + 30))
            g.append('<path d="M%d %d L%d %d L%d %d Z" fill="#000"/>' % (x0 + 64, yy + 26, x0 + 70, yy + 38, x0 + 76, yy + 26))
            g.append('<text x="%d" y="%d" font-size="16" font-weight="bold">P</text>' % (x0 + 80, yy + 34))
        return "".join(g)
    o.append(panel(20, "As designed", False))
    o.append(panel(430, "As built", True))
    o.append('<line x1="405" y1="40" x2="405" y2="420" stroke="#999" stroke-width="1" stroke-dasharray="4 4"/>')
    o.append('</svg>')
    return "".join(o)

def boxbeam_diagram():
    W, H = 800, 300
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]
    # cross section: two channels toe to toe
    cx, cy = 230, 150
    o.append('<path d="M%d %d h-60 v120 h60" fill="none" stroke="#000" stroke-width="8"/>' % (cx - 6, cy - 60))
    o.append('<path d="M%d %d h60 v120 h-60" fill="none" stroke="#000" stroke-width="8"/>' % (cx + 6, cy - 60))
    o.append('<rect x="%d" y="%d" width="12" height="10" fill="#777"/>' % (cx - 6, cy - 64))
    o.append('<rect x="%d" y="%d" width="12" height="10" fill="#777"/>' % (cx - 6, cy + 55))
    o.append('<line x1="%d" y1="20" x2="%d" y2="280" stroke="#000" stroke-width="4" stroke-dasharray="2 0"/>' % (cx, cx))
    o.append('<rect x="%d" y="%d" width="50" height="12" fill="#000"/>' % (cx - 25, cy + 66))
    o.append('<text x="%d" y="40" font-size="15">hanger rod</text>' % (cx + 10))
    o.append('<text x="%d" y="%d" font-size="15">two steel channels,</text>' % (cx + 80, cy - 30))
    o.append('<text x="%d" y="%d" font-size="15">welded toe to toe</text>' % (cx + 80, cy - 12))
    o.append('<text x="%d" y="%d" font-size="15">the rod passes through</text>' % (cx + 80, cy + 20))
    o.append('<text x="%d" y="%d" font-size="15">a hole in the seam welds</text>' % (cx + 80, cy + 38))
    o.append('<text x="%d" y="%d" font-size="15">washer and nut bear on</text>' % (cx + 80, cy + 76))
    o.append('<text x="%d" y="%d" font-size="15">the thin channel flanges</text>' % (cx + 80, cy + 94))
    # failure sketch
    fx = 640
    o.append('<path d="M%d 90 h-50 v120 h40" fill="none" stroke="#000" stroke-width="7"/>' % (fx - 8))
    o.append('<path d="M%d 90 h50 v120 h-40" fill="none" stroke="#000" stroke-width="7"/>' % (fx + 8))
    o.append('<path d="M%d 212 l-14 30 M%d 212 l14 30" stroke="#000" stroke-width="7" fill="none"/>' % (fx - 18, fx + 18))
    o.append('<rect x="%d" y="246" width="40" height="11" fill="#000"/>' % (fx - 20))
    o.append('<line x1="%d" y1="40" x2="%d" y2="290" stroke="#000" stroke-width="4"/>' % (fx, fx))
    o.append('<text x="%d" y="34" font-size="15" text-anchor="middle" font-style="italic">failure: flanges bend open,</text>' % fx)
    o.append('<text x="%d" y="54" font-size="15" text-anchor="middle" font-style="italic">nut pulls through</text>' % fx)
    o.append('</svg>')
    return "".join(o)

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "One story, told long. Kansas City, 1981: a hotel lobby full of dancers, two walkways in the air, and a design change so small it fit on a single shop drawing. Free-body diagrams included. Content note: this is a story about a mass-casualty disaster.",
 "stories": [
  {"id": "hyatt", "label": "History · From the published record",
   "headline": "One rod became two: the Hyatt Regency walkway collapse, and the drawing nobody really checked",
   "condensed": """On the evening of **July 17, 1981**, about 1,600 people filled the atrium of the year-old Hyatt Regency hotel in Kansas City, Missouri, for a Friday tea dance. Some stood on the three suspended walkways that crossed the atrium at the second, third and fourth floors. At 7:05 p.m., the fourth-floor walkway, hanging directly above the second-floor one, broke loose, and both fell onto the crowded lobby floor.

**114 people were killed and more than 200 injured.** It was the deadliest structural collapse in American history until the World Trade Center in 2001.

The cause, found by the National Bureau of Standards and an engineer hired by the Kansas City Star, was a change in how the walkways hung. The original design ran one long steel rod from the ceiling through both walkways. During construction it became two shorter rods, the lower walkway hanging from the upper one. That **doubled the load on a single connection** that, investigators found, was too weak even as first designed.

It's the most taught failure in American engineering, because nobody involved was a villain, and everybody involved signed off.""",
   "art": [(hanger_diagram(), "The free-body diagram that explains the disaster. Each walkway's load is P. As designed, the nut under the fourth-floor beam held up only that walkway; the rod carried the second-floor walkway's load straight past it to the ceiling. As built, the second-floor walkway hung from the fourth-floor beam, so the nut under it carried 2P. Staff drawing, simplified, not to scale."),
           (boxbeam_diagram(), "The weak link: a box beam made from two channels welded toe to toe, with the rod passing through the weld seam. Under double load, the nut and washer pulled through the bottom of the beam. Staff drawing, simplified, not to scale.")],
   "full": [
    ("A building that wanted to float", """The Hyatt Regency Crown Center opened in July 1980, part of a development by Hallmark Cards' real estate arm near the company's Kansas City headquarters. Its centerpiece was a tall atrium lobby, the fashionable hotel feature of the era, with a glass roof and three walkways crossing it in the air, linking the guest tower to a function block across the lobby.

The walkways were the poetry of the building. To make them look weightless, the architects hung them from the roof framing on thin steel rods instead of supporting them on columns. The second-floor walkway hung directly below the fourth-floor walkway, on the same rods; the third-floor walkway was offset to the side and hung on its own. From the lobby floor you looked up through layers of floating bridges.

Each walkway was a concrete deck on steel beams. Across its width ran "box beams," each made of two steel channels welded together toe to toe, which is to say two U-shaped sections turned to face each other and joined along their edges. The hanger rods passed vertically through holes drilled through those welded seams. A washer and nut on the rod, under the box beam, held the beam up. That's the whole connection: the beam sits on a nut."""),
    ("The change", """In the original design, from the structural engineering firm Jack D. Gillum and Associates, a single long rod ran from the ceiling down through the fourth-floor box beam and on down through the second-floor box beam. Each beam sat on its own nut. Think of a bead on a string, and a second bead lower down on the same string. The string carries both beads' weight to the hook, but each bead only presses on its own knot.

The steel fabricator, Havens Steel Company, didn't like this. To get a nut up to the fourth-floor beam position, the rod would have to be threaded along most of its length, or the nut spun up many feet of thread, and the rod would have to be fed through the fourth-floor box beam with the walkway in place. It was awkward to build. So Havens proposed something that looked equivalent: one rod from the ceiling to the fourth-floor beam, and a second, separate rod from the fourth-floor beam down to the second-floor beam, offset a few inches along the beam.

On a shop drawing this is a tiny change. To most eyes the two arrangements look the same: rods, beams, nuts. But draw the free-body diagram and the difference jumps out. In the new arrangement, the second-floor walkway hangs from the fourth-floor box beam, not from the ceiling. The fourth-floor beam's nut now carries its own walkway and the one below it. The load on that connection doubled.

What happened with the drawing became the heart of the case. The fabricator said it called the engineers about the change and got approval by phone. The engineers' office stamped the shop drawings. In later proceedings the engineers argued they hadn't been asked to check the connection's strength, and that connection design was the fabricator's job; the fabricator argued the engineers of record were responsible for the structure. The connection fell into the gap between them."""),
    ("Warning shots", """There were signs. In October 1979, while the hotel was under construction, part of the atrium roof collapsed. Nobody was hurt. The roof failure was investigated and repaired, and the engineers were asked to review the atrium's steel. Accounts differ on what that review covered and how closely anyone looked at the walkway hangers; what's clear is that the doubled connection wasn't caught.

Construction workers also later said the walkways bounced when people pushed carts across them during construction, and that they went around rather than over them. None of this was conclusive by itself. Taken together, they're the pattern safety engineers now look for: small anomalies, each explained away."""),
    ("7:05 p.m.", """The tea dances were a hit. On Friday evenings the hotel cleared the lobby, a band played big-band music, and people came in their good clothes to dance and drink. On July 17, a little over a year after the hotel opened, the crowd was large; estimates usually say about 1,600 people. Dozens stood on the walkways to watch the dancers below.

At 7:05, people heard a sharp crack. Witnesses said the fourth-floor walkway seemed to hang for a moment, and then it fell two stories onto the second-floor walkway, and both crashed onto the lobby floor. Each walkway weighed many tons, concrete and steel, and they came down onto a packed dance floor. Broken sprinkler and water pipes sprayed water into the wreckage.

The rescue lasted through the night. Firefighters and volunteers used jacks, cranes and jackhammers to lift the slabs. An emergency physician, Dr. Joseph Waeckerle, took charge of triage in the lobby, sorting the injured from the dead. The hotel's driveway and exhibit spaces became a morgue and a field hospital. Some survivors were trapped for hours. Rescuers later described having to make terrible choices to free people pinned under the slabs.

114 people died. More than 200 were injured. Kansas City is not a large town, and for a generation of its residents, the Hyatt is where they were that night or where someone they knew was."""),
    ("The reporter, the engineer and the photographs", """The detective story began almost at once. The Kansas City Star and Times hired a structural engineer, Wayne Lischka, to look at the wreckage and the drawings. Within days the paper reported the key finding: the hanger arrangement had been changed from the original design, and the change doubled the load at the fourth-floor connection. The papers won a Pulitzer Prize for their coverage the next year.

The federal government's investigation was run by the National Bureau of Standards, now NIST, which tested the actual steel. Its report, published in 1982, is a model of the form: it measured the rods, the box beams and the welds, rebuilt the connections in a lab, and loaded them to failure.

The failure began at the fourth-floor walkway's box beam connections. The nut and washer didn't break; the box beam failed around them. The welded seam where the rod passed through split, the thin flanges of the channels bent open, and the nut pulled through the bottom of the beam like a rivet through sheet metal. Once one connection let go, the others were overloaded and followed in a cascade."""),
    ("The twist", """Here's the part that makes engineers wince.

The Bureau's tests found that even the original design, the single continuous rod, wouldn't have met the Kansas City building code's requirement for that connection. Its capacity was only about 60 percent of what the code required. In other words, the change didn't take a safe design and make it dangerous. It took an undersized design and halved its margin. The as-built connection had roughly 30 percent of the code's required capacity: barely enough to hold the walkways and the people standing on them on a quiet day.

The code requires capacity well above the expected load, a safety factor, precisely because engineers know that materials vary, welds have flaws and crowds are heavier than anyone guesses. The original design had already eaten into that margin. The change ate the rest. On July 17 the walkways were carrying a crowd, perhaps people bouncing to the music, and there was nothing left.

So the honest summary is not "a fabricator made a change that killed 114 people." It's that a weak connection was designed, a change made it weaker, and the system of checks between the people who designed it and the people who built it failed twice."""),
    ("Who was responsible", """Nobody was charged with a crime; prosecutors decided the evidence didn't support criminal charges. Civil lawsuits ran to well over a hundred million dollars in settlements.

The professional reckoning was historic. In the mid-1980s the Missouri Board for Architects, Professional Engineers and Land Surveyors brought charges against the engineer of record, Jack Gillum, and his project engineer, Daniel Duncan. After a long hearing, an administrative judge found them guilty of gross negligence, misconduct and unprofessional conduct, and in 1986 their Missouri engineering licenses were revoked. The firm also lost its ability to practice engineering in the state. It was one of the most significant professional-discipline cases in American engineering history: the board's finding established that the engineer whose seal is on the drawings is responsible for the structure, including connections designed or changed by someone else.

Gillum maintained that he had trusted the fabricator, that he had been told the shop drawings had been checked, and that the system, not one person, had failed. Later in his life he spoke to engineering students about the collapse, a hard thing to do and, by the accounts of people who heard him, a powerful one. His message was that his seal was on the drawings, and so it was his responsibility."""),
    ("What changed", """The collapse reshaped how American engineering treats shop drawings, the detailed drawings a fabricator makes to show exactly how each piece will be built. The American Society of Civil Engineers adopted a policy that the engineer of record is responsible for the structural integrity of the whole design, including reviewing changes to connections, even when the fabricator details them. Contracts and professional standards since then spell out who designs connections, who checks them, and that a "value engineering" change to how loads flow is a design change, not a drafting convenience.

The Hyatt reopened in October 1981 without the walkways. The second-floor walkway was rebuilt on columns from the floor; the third and fourth were never replaced. The building is still a hotel. A memorial to the victims stands in a park across the street, dedicated in 2015 after years of effort by survivors and families.

In engineering classrooms, the Hyatt is now the standard lesson in three ideas: draw the load path for every change, however small; never let a responsibility fall between two organizations; and treat odd small events, a roof collapse, a bouncing walkway, as data."""),
   ],
   "analysis": """Gus's note: every engineer has looked at a change request and thought "that's the same thing." Draw the free-body diagram anyway. The Hyatt fix would have taken five minutes with a pencil: two arrows instead of one. If your work involves anything that holds people up, carries them, or moves them at speed, the question to ask about every change is simple: where does the load go now?""",
   "sources": ["National Bureau of Standards, 'Investigation of the Kansas City Hyatt Regency Walkways Collapse,' NBSIR 82-2465 / Building Science Series 143, 1982", "Missouri Administrative Hearing Commission findings in Missouri Board for Architects, Professional Engineers and Land Surveyors v. Duncan, Gillum et al., 1985, and license revocation, 1986", "Kansas City Star and Kansas City Times coverage, July 1981 (Pulitzer Prize for Local General Spot News Reporting, 1982)", "Marshall et al. and Pfrang and Marshall, NBS reports and summaries; ASCE Journal of Performance of Constructed Facilities case studies", "Hyatt Regency walkway collapse memorial, Kansas City, dedicated 2015 (public record)"]},
 ]}
