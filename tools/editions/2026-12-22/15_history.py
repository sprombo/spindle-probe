# This Day in History, December 22. Written Dec 22, 2026.

def tunnel(w=820, h=290):
    """Cross-section of an underwater road tunnel with transverse ventilation."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    cx, cy, r = 270, 145, 130
    out.append('<circle cx="%d" cy="%d" r="%d" fill="#eee" stroke="#000" stroke-width="7"/>' % (cx, cy, r))
    out.append('<line x1="%d" y1="95" x2="%d" y2="95" stroke="#000" stroke-width="4"/>' % (cx - 118, cx + 118))
    out.append('<line x1="%d" y1="205" x2="%d" y2="205" stroke="#000" stroke-width="4"/>' % (cx - 114, cx + 114))
    for x in (cx - 55, cx + 55):
        out.append('<rect x="%d" y="168" width="64" height="26" fill="#777" stroke="#000"/><circle cx="%d" cy="197" r="7" fill="#000"/><circle cx="%d" cy="197" r="7" fill="#000"/>' % (x - 32, x - 18, x + 18))
    for x in (cx - 95, cx + 95):
        out.append('<line x1="%d" y1="212" x2="%d" y2="172" stroke="#000" stroke-width="3"/><polygon points="%d,172 %d,172 %d,160" fill="#000"/>' % (x, x, x - 7, x + 7, x))
    for x in (cx - 40, cx + 40):
        out.append('<line x1="%d" y1="140" x2="%d" y2="96" stroke="#000" stroke-width="3" stroke-dasharray="6,4"/><polygon points="%d,96 %d,96 %d,82" fill="#000"/>' % (x, x, x - 7, x + 7, x))
    out.append('<text x="%d" y="62" font-size="17" text-anchor="middle">used air out</text>' % cx)
    out.append('<text x="%d" y="240" font-size="17" text-anchor="middle">fresh air in</text>' % cx)
    for i, t in enumerate(["Fresh air is pushed through a duct under", "the road and let out along the curbs.", "Used air is pulled through slots in the", "ceiling. Air crosses the tunnel instead of", "running along it, so exhaust never", "builds up and a fire isn't fanned."]):
        out.append('<text x="440" y="%d" font-size="18">%s</text>' % (75 + i * 30, t))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "This Day in History", "writer": "Professor Dusty Footnote",
 "intro": "December 22: a fish that wasn't extinct, a one-word letter, a tunnel that breathes, and a rocket that came back.",
 "stories": [
  {"id": "coelacanth", "label": "History · Natural science",
   "headline": "1938: a museum curator pulls a blue fin out of a pile of fish, and finds an animal thought dead for 66 million years",
   "condensed": """**Marjorie Courtenay-Latimer** was thirty-one and ran a small museum in **East London, South Africa**, with little money and no university degree. She'd asked the local trawler captains to call her if they brought up anything odd. On **December 22, 1938**, Captain **Hendrik Goosen** did.

It was hot, it was nearly Christmas, and she went mostly to wish the crew well. Under a heap of sharks and rays she saw **a blue fin.** She dug down to it and found, as she later put it, the most beautiful fish she had ever seen: about **five feet long**, pale blue with silver marks, with hard scales and four fins set on fleshy stalks, almost like **legs.**

She talked a taxi driver into taking a five-foot fish. The mortuary and the cold store both refused it. So she had it mounted by a taxidermist, the insides were thrown away, and she sent a letter with a rough **sketch** to a chemistry lecturer who studied fish in his spare time, **J. L. B. Smith.**

Smith looked at the drawing and, he wrote, "a bomb seemed to burst in my brain." It was a **coelacanth.** The whole group was known only from fossils, and was believed to have died out with the dinosaurs.""",
   "full": [
    ("The fourteen-year wait", """Smith cabled back: **MOST IMPORTANT PRESERVE SKELETON AND GILLS = FISH DESCRIBED.** It was too late for the gills. But the skin and skull were enough, and he named the fish ***Latimeria chalumnae***, for her and for the river near where it was caught.

He needed another, with its organs. He had leaflets printed offering a reward, and had them passed out along the coast of East Africa. It took **fourteen years.** In December **1952**, word came from the **Comoro Islands**, far to the north. Smith begged the prime minister of South Africa for an airplane, got a military one, and wept when he saw the fish.

The islanders were less amazed. They'd been catching them now and then for generations, and had a name for them. They didn't eat them if they could help it. The flesh is oily and unpleasant.

Two lessons, and I'm fond of both. **"Extinct" sometimes means "we haven't asked the fishermen."** And the discovery hung on a person with no credentials who knew what she didn't recognize, and wouldn't let anyone throw it away."""),
   ],
   "sources": ["Samantha Weinberg, A Fish Caught in Time (1999)", "J. L. B. Smith, Old Fourlegs (1956)", "South African Institute for Aquatic Biodiversity, history of the coelacanth"]},

  {"id": "tunnel", "label": "History · Engineering",
   "headline": "1937: the Lincoln Tunnel opens under the Hudson, and the hard part isn't the water. It's the air",
   "condensed": """The first tube of the **Lincoln Tunnel**, between New Jersey and midtown Manhattan, opened to traffic on **December 22, 1937.** Keeping the river out was a known art. Workers called **sandhogs** dug behind a steel shield, in compressed air that held back the mud, and bolted iron rings into place behind them.

The new problem was cars. A mile and a half of idling engines makes **carbon monoxide**, and a tube under a river has no windows. A few years before, nobody knew how much people could safely breathe.

So engineers had found out, for the tunnel's older sister, the **Holland Tunnel** of 1927. They measured the exhaust of real cars, and volunteers sat in sealed rooms breathing measured doses. Then the chief engineer who finished it, **Ole Singstad**, chose a design that sent fresh air in at the curb and drew the used air out through the ceiling. He worked on the Lincoln, too.

It was a triumph of asking the dull question first. The air in the tunnel was said to be cleaner than the air on some streets above it.""",
   "art": [(tunnel(), "Cross-flow ventilation, as developed for the Holland Tunnel and used in the Lincoln. Schematic. Staff drawing.")],
   "full": [
    ("Why across is better than along", """The cheap way to air a tunnel is to blow through it from one end like a straw. Over a long distance that fails twice. By the far end, the air holds everybody's exhaust. And if a truck catches fire in the middle, you've built a **blowtorch**, with smoke and heat driven over everyone downwind.

Singstad's version makes many small crossings instead of one long run. It costs two extra ducts and a set of giant fans. In **1949**, a truck carrying chemicals burned in the Holland Tunnel, badly damaging a stretch of it. With the ventilation drawing smoke up and out, no one died in the fire itself, though one firefighter who was overcome died later. The tunnel was open again within days."""),
   ],
   "sources": ["Port Authority of New York and New Jersey, history of the Lincoln and Holland tunnels", "US Bureau of Mines and Yale studies of carbon monoxide for the Holland Tunnel (1920s)", "Published accounts of the May 13, 1949, Holland Tunnel fire", "Written from standard accounts, not re-checked this morning"]},

  {"id": "nuts", "label": "In brief · History",
   "headline": "Also on December 22: a one-word answer, a wrongful verdict, and a booster that landed",
   "condensed": """**1944, "NUTS!"** The Germans had surrounded American troops at the Belgian town of **Bastogne** and sent a formal note demanding surrender. The acting commander of the 101st Airborne, Brigadier General **Anthony McAuliffe**, said "Aw, nuts," and then couldn't think how to phrase a reply. His staff said the first remark would be hard to beat. So the typed answer read: **"To the German Commander: NUTS! The American Commander."** The German officers who received it had to have it explained. The town held.

**1894, the Dreyfus verdict.** A French military court convicted Captain **Alfred Dreyfus** of treason on the strength of a handwriting comparison and a **secret file** never shown to the defense. He was innocent. It took until **1906** to clear him. The affair split France, and stands as a warning about evidence that one side is told exists and isn't allowed to see.

**2015, the landing.** By universal time, it was 1:38 a.m. on December 22 when the first stage of a **Falcon 9** settled onto its pad at Cape Canaveral, ten minutes after launch. Eleven years later, to the day, a far larger ship is due to be plucked out of the air in Texas. If you're reading this after lunch, you know how it went and I don't.""",
   "full": [],
   "sources": ["US Army Center of Military History, accounts of Bastogne", "Standard histories of the Dreyfus affair (e.g. Jean-Denis Bredin, The Affair)", "SpaceX ORBCOMM-2 mission, Dec 21-22, 2015: established record"]},
 ]}
