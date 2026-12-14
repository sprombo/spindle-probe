# The Deep Dive. Citicorp Center, 1978.

ELEVATION = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 560" width="700" height="560" font-family="Georgia,serif">
<rect x="0" y="0" width="700" height="560" fill="#fff"/>
<line x1="20" y1="520" x2="680" y2="520" stroke="#000" stroke-width="3"/>
<!-- tower body -->
<rect x="170" y="40" width="360" height="360" fill="#eee" stroke="#000" stroke-width="3"/>
<!-- slanted crown -->
<polygon points="170,40 530,40 170,0" fill="#ddd" stroke="#000" stroke-width="2"/>
<!-- chevrons, 4 tiers drawn -->
<g stroke="#000" stroke-width="4" fill="none">
<polyline points="170,40 350,130 530,40"/>
<polyline points="170,130 350,220 530,130"/>
<polyline points="170,220 350,310 530,220"/>
<polyline points="170,310 350,400 530,310"/>
<line x1="350" y1="40" x2="350" y2="400"/>
</g>
<!-- center column (stilt) -->
<rect x="330" y="400" width="40" height="120" fill="#555" stroke="#000" stroke-width="2"/>
<!-- core -->
<rect x="300" y="400" width="100" height="120" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="6 5"/>
<!-- church under the corner -->
<polygon points="440,520 440,450 490,420 540,450 540,520" fill="#fff" stroke="#000" stroke-width="3"/>
<line x1="490" y1="420" x2="490" y2="395" stroke="#000" stroke-width="3"/><line x1="480" y1="404" x2="500" y2="404" stroke="#000" stroke-width="3"/>
<text x="560" y="545" font-size="18" text-anchor="middle">St. Peter's Lutheran</text>
<text x="300" y="545" font-size="18" text-anchor="middle">a stilt at mid-side</text>
<!-- cantilever arrow -->
<line x1="400" y1="415" x2="530" y2="415" stroke="#000" stroke-width="2"/>
<polygon points="530,415 518,409 518,421" fill="#000"/>
<text x="560" y="250" font-size="18">tower</text><text x="560" y="272" font-size="18">above</text>
<text x="20" y="250" font-size="18">giant</text><text x="20" y="272" font-size="18">V-braces</text><text x="20" y="294" font-size="18">(chevrons)</text>
<line x1="110" y1="270" x2="200" y2="270" stroke="#000" stroke-width="1.5"/>
</svg>"""

PLAN = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" width="760" height="360" font-family="Georgia,serif">
<rect width="760" height="360" fill="#fff"/>
<!-- left: perpendicular wind -->
<rect x="90" y="90" width="180" height="180" fill="#eee" stroke="#000" stroke-width="3"/>
<g fill="#000"><rect x="170" y="80" width="20" height="20"/><rect x="170" y="260" width="20" height="20"/><rect x="80" y="170" width="20" height="20"/><rect x="260" y="170" width="20" height="20"/></g>
<g stroke="#000" stroke-width="4"><line x1="10" y1="140" x2="70" y2="140"/><line x1="10" y1="180" x2="70" y2="180"/><line x1="10" y1="220" x2="70" y2="220"/></g>
<g fill="#000"><polygon points="76,140 62,133 62,147"/><polygon points="76,180 62,173 62,187"/><polygon points="76,220 62,213 62,227"/></g>
<text x="180" y="320" font-size="20" text-anchor="middle">Wind square to a face:</text>
<text x="180" y="345" font-size="20" text-anchor="middle">what the code required</text>
<!-- right: quartering wind -->
<rect x="490" y="90" width="180" height="180" fill="#eee" stroke="#000" stroke-width="3"/>
<g fill="#000"><rect x="570" y="80" width="20" height="20"/><rect x="570" y="260" width="20" height="20"/><rect x="480" y="170" width="20" height="20"/><rect x="660" y="170" width="20" height="20"/></g>
<g stroke="#000" stroke-width="4"><line x1="400" y1="20" x2="455" y2="75"/><line x1="430" y1="0" x2="485" y2="55"/><line x1="370" y1="40" x2="425" y2="95"/></g>
<g fill="#000"><polygon points="462,82 448,77 457,68"/><polygon points="492,62 478,57 487,48"/><polygon points="432,102 418,97 427,88"/></g>
<text x="580" y="320" font-size="20" text-anchor="middle">Wind on the corner:</text>
<text x="580" y="345" font-size="20" text-anchor="middle">two faces share the load</text>
</svg>"""

JOINT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" width="760" height="300" font-family="Georgia,serif">
<rect width="760" height="300" fill="#fff"/>
<!-- welded -->
<rect x="40" y="110" width="140" height="50" fill="#ccc" stroke="#000" stroke-width="2"/>
<rect x="196" y="110" width="140" height="50" fill="#ccc" stroke="#000" stroke-width="2"/>
<polygon points="180,110 196,110 188,135 196,160 180,160 188,135" fill="#000"/>
<text x="188" y="210" font-size="20" text-anchor="middle">Designed: full-strength weld</text>
<text x="188" y="236" font-size="17" text-anchor="middle" font-style="italic">as strong as the steel itself</text>
<!-- bolted -->
<rect x="420" y="110" width="140" height="50" fill="#ccc" stroke="#000" stroke-width="2"/>
<rect x="566" y="110" width="140" height="50" fill="#ccc" stroke="#000" stroke-width="2"/>
<rect x="520" y="95" width="86" height="80" fill="none" stroke="#000" stroke-width="3"/>
<g fill="#fff" stroke="#000" stroke-width="2"><circle cx="538" cy="120" r="7"/><circle cx="538" cy="150" r="7"/><circle cx="588" cy="120" r="7"/><circle cx="588" cy="150" r="7"/></g>
<text x="563" y="210" font-size="20" text-anchor="middle">Built: bolted splice plates</text>
<text x="563" y="236" font-size="17" text-anchor="middle" font-style="italic">fine in compression, the weak link in tension</text>
<g stroke="#000" stroke-width="3"><line x1="400" y1="40" x2="740" y2="40"/></g>
<polygon points="400,40 414,33 414,47" fill="#000"/><polygon points="740,40 726,33 726,47" fill="#000"/>
<text x="570" y="30" font-size="17" text-anchor="middle">a big quartering wind pulls these joints apart</text>
</svg>"""

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "One long story, told properly. Today: the summer a famous skyscraper came within one bad hurricane of falling over, and almost nobody knew for seventeen years.",
 "stories": [
  {"id": "citicorp", "label": "Feature · History",
   "headline": "The Fifty-Nine-Story Secret: how one engineer saved the Citicorp tower from himself",
   "condensed": """In 1977 Citicorp Center opened in Manhattan: 59 stories standing on four giant stilts placed in the middle of each side instead of at the corners, so a church could keep its corner of the block. Its structural engineer, William LeMessurier, was one of the best in the country.

A year later he discovered two things at once. His design had been checked only for wind hitting the building square on; wind hitting a corner pushed certain braces 40% harder. And to save money, the joints in those braces had been bolted instead of welded. Together, one joint could see 160% more load than intended. A storm that strong hits New York, on average, about once every 16 years if the tower's motion damper lost power.

He told the bank. Over that summer, welders worked through the night to fix it, while the city drew up secret evacuation plans and a hurricane spun offshore. The public learned about it in 1995.""",
   "no_brief": True,
   "full": [
    ("Cold open: a phone call", """It's the spring of 1978. William LeMessurier is at the top of his profession. He teaches at Harvard and MIT. His firm in Cambridge, Massachusetts, has engineered some of the most daring buildings in America. And the most daring of all has just opened in Midtown Manhattan: a silver tower at Lexington Avenue and 53rd Street with a strange, sliced-off roof and, most remarkably, no corners touching the ground.

The phone rings. On the line, as LeMessurier would tell the story for decades afterward, is an engineering student with a question about Citicorp Center. The student's professor, the caller says, thinks the columns are in the wrong place.

LeMessurier is gracious about it. He explains why the columns are exactly where they belong. It's a clever building, and he's explained it many times. He hangs up.

And then, because he is a good engineer, he keeps thinking about it."""),
    ("A building that stands on tiptoe", """To understand why the columns are where they are, you have to understand a church.

St. Peter's Lutheran Church had owned the corner of the block for decades. When Citicorp assembled the land for its new headquarters in the 1970s, the church agreed to sell, on two conditions: it would get a brand-new building on the same corner, and nothing of the bank's could stand on top of it in the ordinary way. The church wanted to be its own building with its own sky, or at least its own corner.

That left architect Hugh Stubbins and LeMessurier with a puzzle. A skyscraper normally puts its heaviest columns at its corners, where they do the most good resisting the building's tendency to tip. But one corner was taken by a church, and putting columns at three corners would make a lopsided building. So they made a bold choice: put four enormous columns at the middle of each side, nine stories tall, and let all four corners of the tower float in the air, cantilevered far out from the columns. The new church sits underneath one of those floating corners.

It's a beautiful solution, and it creates a new problem. A building on stilts at its mid-sides is a bit like a table with legs under the middle of each edge: perfectly happy holding weight straight down, but it needs help resisting a sideways shove. LeMessurier's answer was a stack of giant V-shaped braces, called chevrons, running up each face of the tower. They gather the wind's push from the whole face and channel it down to the four stilts and the central core. You can see them from the street if you know what to look for: they show through the windows as diagonal lines."""),
    ("A building that rocks, on purpose", """There was a second innovation. A tall, light building sways in the wind. It doesn't need to sway much before people on the top floors feel queasy and the coffee ripples in their cups. Citicorp Center was unusually light for its height, so it swayed more than most.

LeMessurier's fix was a tuned mass damper: a block of concrete weighing about 400 tons, sitting near the top of the building on a thin film of oil, connected to the structure by springs and shock absorbers. When the building sways one way, the block's inertia makes it lag behind, and the springs pull the building back. Tune the block's natural rhythm to match the building's, and it soaks up a large share of the swaying. It was one of the first of its kind in a skyscraper, and it needed electricity to run.

Remember that last detail."""),
    ("The question nobody was required to ask", """Back to the phone call. The student's question had LeMessurier thinking about wind direction.

New York's building code, like most codes of the era, asked engineers to check how a building handled wind blowing straight at each of its faces. That's what LeMessurier's team had done. For an ordinary building with columns at its corners, perpendicular wind is the worst case, so the code's shortcut is safe.

But Citicorp Center wasn't ordinary. With the columns at mid-side, what about wind hitting the building on the diagonal, straight at a corner? Engineers call that a quartering wind. On a building like this one, a quartering wind loads two faces at once, and the braces on both faces have to share the work in a way the perpendicular case never tests.

LeMessurier sat down and ran the numbers. In a quartering wind, the forces in four of the eight tiers of chevron braces went up by 40%.

That's alarming, but not by itself catastrophic. Structural engineers design with safety margins precisely so that surprises like a 40% increase don't knock anything down. If the braces' joints had been built the way he designed them, with full-strength welds, the building would have shrugged it off."""),
    ("The memo he hadn't read closely", """Here is where the story turns.

Around the same time, LeMessurier learned something about his own building that he hadn't known. During construction, Bethlehem Steel, which was supplying the steel, had proposed changing the joints in the chevron braces from welded to bolted. Bolting is cheaper and faster than welding on a construction site; welding takes skilled labor, inspection and time. It was a routine kind of request. LeMessurier's office approved it. He had not reviewed the change himself in detail.

Bolted joints aren't bad. They hold up a large share of the steel buildings in the world. But a bolted splice is a different animal from a full-strength weld. In compression, when the members push against each other, a bolted joint is fine; the steel bears on steel. In tension, when the wind tries to pull the members apart, everything depends on the bolts. And the bolts had been sized for the forces the original perpendicular-wind calculations predicted, not for a quartering wind.

Put the two discoveries together. A 40% jump in brace force from the quartering wind, multiplied through joints that were now the weakest link, meant that some joints could face a 160% increase in load over what they'd been designed to carry.

LeMessurier now did the calculation no engineer wants to do. How strong a wind would it take to fail the weakest of those joints, and how often does a wind like that hit New York? The answer came back from the weather records: a quartering wind of around 70 miles an hour, the kind of storm that could be expected about once every 55 years with the tuned mass damper working. But the damper needed power. In a hurricane, power fails. Without the damper, the odds of a wind strong enough became roughly one in sixteen in any given year.

One in sixteen. Every year. For a 59-story building full of people, on top of a church, in the middle of Manhattan."""),
    ("The wind tunnel", """He didn't trust himself, which is what good engineers do. He went to Alan Davenport, who ran the boundary-layer wind tunnel at the University of Western Ontario, one of the best facilities in the world for testing how wind moves around buildings. Davenport's team had tested Citicorp Center during its design. They reran the analysis with the new assumptions.

It didn't come back better. Davenport's results suggested the stresses in a quartering wind could be even higher than LeMessurier had calculated.

By late July of 1978, LeMessurier knew three things. The building was not safe enough. Nobody else knew. And hurricane season was beginning."""),
    ("The options", """In the retelling, LeMessurier laid out his options honestly. He could say nothing. The building might stand for a century without meeting the wrong storm. Silence would protect his reputation, his firm and his insurance. He would later describe, in a 1995 lecture, considering much darker options during those days, including suicide. He retreated to his summer home in Maine to think and recheck the numbers.

He came back with a decision. He would tell everyone: his own lawyers and insurers, the architect, and the client.

It's worth pausing on how unusual that is. He had found the problem himself. No regulator was asking. No inspector would have caught it. The building met code. The only thing forcing his hand was that he knew."""),
    ("Telling the bank", """LeMessurier went to Citicorp's leadership, including chairman Walter Wriston, and told them their brand-new headquarters needed emergency repairs. By his account they took it calmly and moved fast. Citicorp agreed to his plan: weld heavy steel plates over the bolted joints, turning each splice back into something close to the full-strength connection it was supposed to have been.

The plan had three parts running at once.

**The fix.** Welders from Karl Koch Erecting would open up the walls around each vulnerable joint and weld thick steel plates across it. Reported accounts describe plates about two inches thick over some two hundred joints. Because the building was occupied, they worked at night. Each evening, after the office workers went home, crews put up plywood enclosures, pulled back drywall and ceiling panels, welded, inspected, and put everything back before the morning. Many of the people who worked in the tower that summer never knew.

**The backup.** Emergency generators were brought in to keep the tuned mass damper running even if the city's power failed, since the damper was the difference between one-in-55 odds and one-in-16 odds. Engineers added instruments to the structure to watch how it moved.

**The plan nobody wanted to use.** Working with city officials and the Red Cross, the team drew up evacuation plans for the tower and its surrounding neighborhood, ready to execute if a big storm came close before the welding was done. The plans were never made public."""),
    ("Ella", """The welding started in August. About six weeks in, the plan nobody wanted to use came close to being needed.

Hurricane Ella, a powerful storm, was moving up the Atlantic coast toward the New York area. The repairs weren't finished. LeMessurier's team watched the forecasts. The evacuation plans sat ready.

Then Ella turned east and veered out to sea. The weather watch ended on September 13. Crews kept welding. The repairs were completed in October 1978. With the plates in place, LeMessurier calculated, the building could now withstand a storm of the sort expected about once every 700 years.

Total cost: several million dollars, paid by the insurance carrier for LeMessurier and Stubbins. As for the public, it barely heard a thing. A citywide newspaper strike shut down New York's major dailies from August into November 1978, and the few statements that were made played down the problem."""),
    ("Seventeen years of silence, then a twist", """The story stayed quiet until May 1995, when the New Yorker published Joseph Morgenstern's article "The Fifty-Nine-Story Crisis." It became a fixture of engineering ethics courses, with LeMessurier as the hero: the man who discovered his own mistake and risked everything to fix it.

Then, years later, the story got more complicated, which is usually how you know you're getting closer to the truth.

First, the phone call. The famous version, a student calling about a professor's concern, was usually told as if it came from Diane Hartley, a Princeton undergraduate whose June 1978 senior thesis analyzed Citicorp Center and found quartering-wind stresses higher than the firm's own figures. Hartley really did do that work, and even contacted LeMessurier's firm; the firm gave her its perpendicular-wind calculations, and she didn't pursue it further. But according to the account now on record, the call that prompted LeMessurier came from a different student, later identified as Lee DeCarolis. Two students, independently, had the right instinct. Neither got much credit at the time.

Second, the ethics. Critics, including the architect and educator Eugene Kremer, have asked hard questions about the secrecy. Thousands of people worked in that tower all summer without being told. Evacuation plans for a neighborhood were drawn up and never shared. Was keeping the public calm the right call, or was it simply convenient for a bank, an engineer and an insurer? Reasonable people still disagree.

Third, the danger itself. A later study by the National Institute of Standards and Technology found the quartering-wind threat was less severe than LeMessurier and Hartley had believed, meaning the retrofit may not have been strictly necessary. That doesn't make LeMessurier wrong to act. He acted on the best analysis he and the best wind-tunnel lab in the world could produce, and if your numbers say one in sixteen, you fix it. But it's a reminder that even the hero's numbers were estimates."""),
    ("What the engineers took from it", """LeMessurier died in 2007. He spent years telling this story to students, and he told it against himself. The lessons engineers draw from it are worth stating plainly, because they apply far beyond skyscrapers.

**Codes are a floor, not a ceiling.** The building met code. The code's shortcut assumed a normal building. When you design something abnormal, the shortcuts may not apply, and nobody will tell you that but you.

**Changes during construction are design decisions.** The weld-to-bolt swap was handled as paperwork. It was actually a structural change that interacted with an unexamined load case. Every engineer who has signed off on a "minor" substitution should feel a chill reading this.

**Two independent problems are worse than either.** The quartering wind alone wasn't fatal. The bolts alone weren't fatal. Together they multiplied. Most real failures look like this: not one mistake, but two that happen to line up.

**Listen to the student.** A question from someone with no standing prompted the review that found the problem. A thesis by an undergraduate had found it independently. Organizations rarely listen to people with no standing. The ones that do catch things.

**Owning the mistake worked.** LeMessurier expected his career to end. Instead his reputation grew, and the story he feared became the one he was best known for. That isn't guaranteed. But it's a better bet than people think."""),
    ("If you go", """Citicorp Center, later Citigroup Center and now known by its address, 601 Lexington Avenue, still stands, 915 feet tall. St. Peter's Lutheran Church still sits beneath its floating corner. If you stand across Lexington and look up, you can see the stilts, the empty corners, and, through the glass, the faint diagonals of the braces that were opened up, welded and closed again by night crews in the summer of 1978."""),
   ],
   "art": [
    (ELEVATION, "Citicorp Center, simplified. The tower stands on stilts at the middle of each side, so one corner floats over St. Peter's Lutheran Church. Giant V-shaped braces carry the wind down to the stilts. Drawing by the staff, not to scale."),
    (PLAN, "Seen from above. The code asked engineers to check wind square to each face (left). On a building with mid-side stilts, wind on the corner (right) loads two faces at once and raised forces in four of the eight tiers of braces by 40%.", 3),
    (JOINT, "The joints. LeMessurier specified full-strength welds. A cost-saving change made them bolted. Under a strong quartering wind, some joints faced 160% more load than intended. The fix: weld steel plates over them.", 4),
   ],
   "analysis": """There's a reason this story is taught to every engineering student, and it isn't the near-miss. It's the decision. One competent professional, with no one forcing him, chose to destroy his own peace of mind rather than gamble with other people's lives. The same choice is in front of every person who notices something wrong in a system they built: a weld, a line of code, an AI model. It's worth noticing how rare, and how valuable, it is.""",
   "sources": ["Wikipedia, 'Citicorp Center engineering crisis' (read Dec 13, 2026), which draws on Joseph Morgenstern, 'The Fifty-Nine-Story Crisis,' The New Yorker, May 29, 1995, LeMessurier's 1995 lecture, and the later NIST study", "Building facts (height, 400-ton damper, nine-story stilts, plate and joint counts) are widely reported figures from Morgenstern's account; I could not check them against original drawings."]},
 ]}

