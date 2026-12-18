# Shop Talk, Fri Dec 18, 2026: mixture-of-experts models (tied to Mistral 5),
# and why wind knocks out power (tied to Sunday's warning). From general
# engineering references; the memory figures are the staff's worked arithmetic.

def moe_diagram():
    w, h = 800, 300
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="30" y="120" width="120" height="60" fill="#fff" stroke="#000" stroke-width="3"/><text x="90" y="156" font-size="18" text-anchor="middle">token</text>')
    out.append('<rect x="200" y="120" width="120" height="60" fill="#ddd" stroke="#000" stroke-width="3"/><text x="260" y="156" font-size="18" text-anchor="middle">router</text>')
    out.append('<line x1="150" y1="150" x2="200" y2="150" stroke="#000" stroke-width="3"/>')
    for i in range(8):
        y = 20 + i * 34
        active = i in (2, 5)
        out.append('<rect x="420" y="%d" width="160" height="28" fill="%s" stroke="#000" stroke-width="%d"/>' % (y, "#555" if active else "#fff", 3 if active else 1))
        out.append('<text x="500" y="%d" font-size="15" text-anchor="middle" fill="%s">expert %d</text>' % (y + 19, "#fff" if active else "#000", i + 1))
        if active:
            out.append('<line x1="320" y1="150" x2="420" y2="%d" stroke="#000" stroke-width="3"/>' % (y + 14))
            out.append('<line x1="580" y1="%d" x2="660" y2="150" stroke="#000" stroke-width="3"/>' % (y + 14))
    out.append('<rect x="660" y="120" width="120" height="60" fill="#fff" stroke="#000" stroke-width="3"/><text x="720" y="156" font-size="18" text-anchor="middle">combine</text>')
    out.append('<text x="400" y="296" font-size="15" text-anchor="middle" font-style="italic">One layer of a mixture-of-experts model: every expert sits in memory, but each token wakes only a few (staff drawing)</text>')
    out.append('</svg>')
    return "".join(out)

def recloser_chart():
    w, h = 800, 220
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    segs = [(40, 120, True), (120, 150, False), (150, 240, True), (240, 300, False), (300, 390, True), (390, 470, False), (470, 560, True), (560, 760, False)]
    for x1, x2, on in segs:
        y = 60 if on else 140
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="4"/>' % (x1, y, x2, y))
    xs = [120, 150, 240, 300, 390, 470, 560]
    for x in xs:
        out.append('<line x1="%d" y1="60" x2="%d" y2="140" stroke="#000" stroke-width="2"/>' % (x, x))
    out.append('<text x="30" y="66" font-size="15" text-anchor="end">on</text><text x="30" y="146" font-size="15" text-anchor="end">off</text>')
    out.append('<text x="120" y="40" font-size="15" text-anchor="middle">branch touches line</text>')
    out.append('<text x="270" y="170" font-size="15" text-anchor="middle">try again</text><text x="430" y="170" font-size="15" text-anchor="middle">try again</text>')
    out.append('<text x="660" y="130" font-size="15" text-anchor="middle">lockout: crew needed</text>')
    out.append('<text x="400" y="210" font-size="15" text-anchor="middle" font-style="italic">Why the lights blink before they go out: a recloser tests the line a few times, then gives up. Timing schematic, not to scale (staff drawing)</text>')
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Two explainers tied to today's news: what '95 billion parameters, 7 billion active' actually means, and why a windstorm makes your lights blink three times before they quit.",
 "stories": [
  {"id": "moe", "label": "Explainer · General references; memory figures are staff arithmetic",
   "headline": "Mixture of experts: how a 95-billion-parameter model can run like a 7-billion one",
   "condensed": """Mistral's new Nano model is described as **95 billion parameters, about 7 billion active**. Both numbers are true at once, and the gap between them is the most important design idea in AI models right now.

A conventional ("dense") model runs every one of its parameters for every word-piece (token) it processes. A **mixture-of-experts** (MoE) model splits parts of the network into many parallel blocks, called experts, and adds a small **router** that, for each token, picks a few experts to use. The rest sit idle for that token. So the model *stores* 95 billion parameters but *computes* with about 7 billion per token.

**What you gain:** speed and cost close to a 7-billion-parameter model, with knowledge and skill closer to a much larger one.

**What you don't escape:** memory. All 95 billion parameters must be loaded, because the next token may need different experts. That's why "fits on a single GPU" is the headline claim, and it's a claim about memory, not arithmetic.""",
   "art": [(moe_diagram(), "Inside one MoE layer. The router scores the experts for each token and sends it to the top few; their outputs are blended. Real models have many such layers, often with dozens to hundreds of experts each.")],
   "full": [
    ("The memory arithmetic, worked", """Each parameter is a number. Stored at 16 bits (2 bytes), the usual training precision, 95 billion parameters take about 190 gigabytes. No single GPU has that. Stored at 4 bits (half a byte), a common "quantized" format for running models, it's about 48 gigabytes, plus room for the working memory the model needs as it reads a long document. An Nvidia H100, the Hopper-class card Mistral refers to, has 80 gigabytes. That's the staff's arithmetic, not Mistral's spec sheet, but it shows why the claim is plausible at reduced precision and impossible at full precision.

The same arithmetic explains a Hacker News commenter's note that a desktop AI box with 128 gigabytes of unified memory can run a 5- or 6-bit version "very comfortably." At 6 bits, 95 billion parameters is about 71 gigabytes."""),
    ("Why the router is the hard part", """The idea is old (a 1991 paper by Jacobs, Jordan, Nowlan and Hinton is usually cited) and the scaling was proven in Google's Switch Transformer work around 2021. The engineering problem is balance. Left alone, a router tends to fall in love with a few experts: they get more training, get better, get picked more, and the rest wither. Designers add penalties that push the router to spread tokens evenly, cap how many tokens each expert can take in a batch, and sometimes add "shared" experts that every token uses.

There's also a hardware problem. On a cluster, experts live on different chips, so routing a token means sending it across the network and back. A dense model's communication is predictable; an MoE's depends on what the router decides, token by token. A lot of the last few years' progress in MoE has been plumbing: fast networks and clever placement of experts so the shuffling doesn't eat the savings."""),
    ("What 'experts' are not", """The word misleads. Experts don't neatly specialize in topics, one for French, one for chemistry. Studies that look inside trained MoE models generally find the routing is driven more by low-level features of the text (punctuation, kinds of tokens, position) than by subject matter. Think of them less as specialists and more as a big pool of interchangeable workers, each a little better at certain shapes of work, with a dispatcher who learned the assignments by trial and error."""),
   ],
   "sources": ["R. A. Jacobs, M. I. Jordan, S. J. Nowlan, G. E. Hinton, 'Adaptive Mixtures of Local Experts,' Neural Computation (1991)", "W. Fedus, B. Zoph, N. Shazeer, 'Switch Transformers,' JMLR (2022)", "Nvidia H100 product specifications (80 GB memory)", "Mistral 5 release coverage, Dec 17-18, 2026 (parameter counts)", "Memory figures are the staff's arithmetic: parameters times bytes per parameter, ignoring overhead"]},

  {"id": "windpower", "label": "Explainer · General power-engineering references",
   "headline": "Why wind knocks out power, and why the lights blink three times first",
   "condensed": """When Sunday's gusts arrive, most outages will come from one of four things: **trees** (a limb falls on a line or a whole tree takes down a span), **conductor slap** (two wires on the same pole swing into each other), **flying debris** (a trampoline or sheet of roofing hits a line), or, more rarely, **structural failure** of a pole or crossarm.

**The blinks are a machine making a decision.** Most overhead distribution lines are protected by **reclosers**, automatic breakers that open when they sense a fault, wait a moment, and close again. Most faults on overhead lines are temporary: a branch brushes a wire, arcs, and burns or falls clear. So the recloser tries again, typically a few times with growing pauses. If the fault is still there, it **locks out**, and the line stays dead until a crew finds the problem. Two or three blinks and then nothing means the fault didn't clear itself.

**Why some utilities cut power on purpose:** in dry, windy conditions, a downed line can start a wildfire. NV Energy, like California utilities, has a program to shut off power preemptively in high-risk areas. This storm brings rain behind the wind, which lowers fire risk, but the program exists for days like it.""",
   "art": [(recloser_chart(), "A recloser's typical sequence. Exact counts and delays are set by each utility; this shows the pattern, not any particular device.")],
   "full": [
    ("Galloping lines: Tacoma's little cousin", """If you've ever seen power lines bouncing in slow, huge loops on a windy winter day, that's **conductor galloping**, and it's a direct relative of the Deep Dive's story. A round wire in a steady wind is aerodynamically stable. A wire with a thin coat of ice on its windward side is not: the ice gives it a lopsided, wing-like profile, and if the lift on that shape increases as the wire moves, the motion feeds itself. The engineer J. P. Den Hartog worked out the condition in the 1930s, and engineering students still learn it as the Den Hartog criterion. Galloping lines can swing several feet and slap into each other, tripping the recloser over and over. Utilities fight it with devices clamped to the line that disrupt the motion. In Sparks, without much freezing rain, it's rarer than in the Midwest."""),
    ("Why the wires sag more than you'd think, and why that matters in wind", """A power line between two poles hangs in a curve close to a catenary. Its sag depends on its weight, its tension and the span length. Engineers can't string it too tight, because a cold night shrinks the wire and a too-tight line can pull down poles; they can't string it too loose, because a hot day lengthens it and a too-loose line can sag into trees or traffic. The result is a line with enough slack to swing sideways in wind (engineers call it **blowout**). On a long span, the sideways swing can be several feet. If two phases on a pole swing out of step, they can touch, and that's a fault. Spacers and wider crossarms are the fix on lines known to slap."""),
    ("What you can actually do", """Know where your main breaker is, and if power comes back flickering or at low voltage, turn off sensitive electronics until it's steady. Unplugging a computer or TV during an outage is cheap insurance against the surge when power returns. Report downed lines, and treat every one as live: a line on the ground can energize the soil around it so that the voltage differs between your two feet, which is why line workers tell people to shuffle away with feet together. More in the Root Cellar."""),
    ('Why you must never plug a generator into a wall outlet', 'This one\'s in Shop Talk instead of the Root Cellar because the reason is a transformer, and the transformer is the whole point.\n\nThe pole-mounted (or ground-box) transformer serving your street steps the distribution voltage, commonly something around 7,200 volts to ground in many US systems, down to the 120/240 volts in your house. Transformers work both ways. If you plug a generator into a dryer outlet with a homemade "suicide cord" (that\'s genuinely what electricians call it), the generator\'s 240 volts flows backward out of your panel, into the service drop, and into the transformer, which steps it **up**, by the same ratio, to thousands of volts on a line the crew believes is dead. Utility safety rules require crews to test and ground lines before touching them for exactly this reason, but backfeed still injures and kills line workers.\n\nIt\'s also dangerous to you. When the utility restores power, your generator is suddenly connected, out of phase, to the whole grid. The best case is a tripped breaker and a damaged generator. The other cases involve fire.\n\nThe legal, safe ways: run extension cords from the generator to individual appliances, or have an electrician install a **transfer switch** or an **interlock kit**, which mechanically prevents your house from being connected to the grid and the generator at the same time. The generator itself always lives outdoors, well away from doors and windows, because of carbon monoxide.'),
   ],
   "sources": ["IEEE and utility-industry references on distribution reclosers and fault behavior", "J. P. Den Hartog, 'Mechanical Vibrations' (galloping criterion)", "EPRI, 'Transmission Line Reference Book: Wind-Induced Conductor Motion'", "NV Energy, Public Safety Outage Management program description (general reference)"]},

  {"id": "dating", "label": "Explainer · General references",
   "headline": "How do you tell an old bone from a new one? The chemistry that caught Piltdown, and what replaced it",
   "condensed": """This Day in History tells how the Piltdown fraud fell to a **fluorine test**. Here's how that test works, and why it's now mostly a historical curiosity.

**Fluorine:** groundwater carries traces of fluoride. A buried bone slowly absorbs it, because fluoride swaps into the bone's mineral, hydroxyapatite, turning it toward the more stable fluorapatite. The longer a bone sits in the ground, the more fluorine it has. The catch: the rate depends on the local water, so the test is **relative**. It can't give an age in years, but it can tell you whether bones found together were buried for the same length of time. At Piltdown, they weren't, and none had been buried long.

**The modern answer is radiocarbon**, for anything younger than roughly 50,000 years. Living things take in carbon, including a tiny, steady fraction of radioactive carbon-14, made in the upper atmosphere by cosmic rays. When an organism dies, it stops taking any in, and its carbon-14 decays with a half-life of about **5,730 years**. Measure the fraction left, correct for the known wobbles in atmospheric carbon-14 over time, and you have an age. Modern labs count individual carbon-14 atoms with an accelerator mass spectrometer, so they need only milligrams of sample.

**For older material**, scientists date the rocks and volcanic ash around a fossil instead, using elements with much longer half-lives, like potassium decaying to argon, or uranium to lead.""",
   "full": [
    ("Why fraud is harder now, and why it isn't impossible", """A modern Piltdown would face radiocarbon dating, CT scanning, microscopy of the tooth surfaces, ancient-DNA analysis and isotope tests that can show where an animal lived and what it ate. Each is independent; a forger would have to fool them all. That's the real protection: not any single clever test, but many unrelated ones that each have to agree. The same principle is behind every good engineering verification plan, and it's the right way to think about checking AI-generated science too: a claim that passes one test is interesting; a claim that passes several independent ones is knowledge."""),
   ],
   "sources": ["K. P. Oakley, fluorine dating method papers (1940s-1950s)", "W. F. Libby, 'Radiocarbon Dating' (1952); half-life from NIST and IntCal calibration literature", "Natural History Museum and Smithsonian Human Origins Program, dating methods summaries"]},
 ]}
