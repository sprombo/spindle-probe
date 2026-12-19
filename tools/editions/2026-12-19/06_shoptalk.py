# Shop Talk, Sat Dec 19, 2026. Two explainers tied to the news: nuclear clocks
# (Science's runners-up) and proof-carrying code (Anthropic's Rattle).

def clock_scale():
    """Fractional uncertainty of clock types, log scale."""
    w, h = 800, 300
    left, right = 260, 30
    pw = w - left - right
    lo, hi = -19, -9
    def x(e): return left + pw * (e - hi) / float(lo - hi)
    rows = [("Quartz wristwatch", -9 + 0.0, "~1e-5 to 1e-6: off this scale"),
            ("Cesium (defines the second)", -16, "best fountain clocks, ~1e-16"),
            ("First nuclear clock, 2026", -15, "Vienna: ~1e-15"),
            ("Best optical atomic clocks", -18, "~1e-18"),
            ("Nuclear clock, hoped for", -19, "~1e-19, in principle")]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for e in range(hi, lo - 1, -2):
        out.append('<line x1="%.1f" y1="30" x2="%.1f" y2="%d" stroke="#ccc"/>' % (x(e), x(e), h - 30))
        out.append('<text x="%.1f" y="%d" font-size="14" text-anchor="middle">1e%d</text>' % (x(e), h - 10, e))
    for i, (name, e, note) in enumerate(rows):
        y = 40 + i * 46
        out.append('<text x="%d" y="%d" font-size="16" text-anchor="end">%s</text>' % (left - 10, y + 18, name))
        out.append('<rect x="%d" y="%d" width="%.1f" height="22" fill="%s"/>' % (left, y + 3, x(e) - left, "#bbb" if "hoped" in name else "#444"))
        out.append('<text x="%.1f" y="%d" font-size="13" font-style="italic">%s</text>' % (min(x(e) + 6, w - 170), y + 40, note))
    out.append('<text x="%d" y="22" font-size="15" text-anchor="middle" font-style="italic">Longer bar = better clock (smaller fractional error). Log scale. Approximate.</text>' % (w // 2))
    out.append('</svg>')
    return "".join(out)

def trust_stack():
    w, h = 800, 300
    layers = [("Your program", "#fff", "PROVED by the compiler"),
              ("Contracts (requires / ensures)", "#eee", "YOU must get these right"),
              ("Compiler and code generator", "#fff", "PROVED (in Rattle's design)"),
              ("Proof checker (AnTT)", "#ddd", "TRUSTED: small, reviewed by people"),
              ("Model of x86-64 and Linux", "#ccc", "TRUSTED: must match the real chip"),
              ("The actual hardware", "#999", "TRUSTED: bugs here break everything")]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, (name, fill, note) in enumerate(layers):
        y = 10 + i * 47
        out.append('<rect x="30" y="%d" width="380" height="40" fill="%s" stroke="#000" stroke-width="2"/>' % (y, fill))
        out.append('<text x="220" y="%d" font-size="17" text-anchor="middle">%s</text>' % (y + 26, name))
        out.append('<text x="430" y="%d" font-size="16" font-style="italic">%s</text>' % (y + 26, note))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Two pieces of engineering from this week's news that reward a closer look: a clock that ticks with the nucleus of an atom, and a programming language that won't compile code it can't prove correct.",
 "stories": [
  {"id": "nuclearclock", "label": "Explainer · From the published literature",
   "headline": "Why physicists spent fifty years trying to build a clock out of one strange nucleus",
   "condensed": """**The news:** two teams, in Vienna and Beijing, built the first working **nuclear clocks** this year, and __Science__ put them on its year-end list. Vienna's ran unattended for over a day at about **one part in 10^15**.

**What a clock really is:** something that oscillates at a steady rate, plus a way to count the oscillations. A pendulum, a quartz crystal, and the cesium atom that defines the second (9,192,631,770 oscillations of a particular microwave transition) are all the same idea. Better clocks use faster, steadier oscillators.

**Why a nucleus:** atomic clocks use electrons jumping between energy levels. Electrons sit far out from the nucleus, so stray electric and magnetic fields nudge them. A nucleus is about **100,000 times smaller** than its atom and buried under its electrons, so it's far better shielded. The catch: nuclear energy levels are usually thousands to millions of times too far apart for any laser to drive.

**Thorium-229 is the exception.** It has a nuclear excited state only about **8.4 electron-volts** up, the energy of an ultraviolet photon at about **148 nanometers.** That makes it the only known nucleus a laser can tickle. It took decades to find the line precisely; in 2024, groups in Vienna and at JILA in Colorado finally hit it with lasers and measured its frequency.

**Why it matters:** a clock you can build into a solid crystal, robust and potentially portable, and one unusually sensitive to tiny changes in the constants of nature, which is how some theories of dark matter would show themselves.""",
   "art": [(clock_scale(), "Where the first nuclear clock sits among timekeepers, by fractional error. Values are approximate orders of magnitude from published reports; the 'hoped for' bar is a theoretical projection, not a result.")],
   "full": [
    ("How you build one", """Both teams embed thorium-229 atoms in a transparent crystal of **calcium fluoride**, which holds millions of nuclei in place and is clear at the ultraviolet wavelength needed. A laser near 148 nanometers is tuned around the expected frequency. When it hits exactly right, some nuclei absorb a photon and flip into the excited state; when they relax, they glow faintly. A feedback loop keeps nudging the laser to stay on the peak of that glow. The laser's frequency, locked to the nucleus, becomes the clock's tick, and a frequency comb, a device that won its inventors the 2005 Nobel Prize, counts it by relating the ultraviolet frequency to ones electronics can count.

The hard parts are the laser (continuous, stable vacuum-ultraviolet lasers barely existed a few years ago) and the line itself, which is extraordinarily narrow. Narrow is what makes a good clock, but it also makes the line hard to find in the first place: decades of searching were spent narrowing down where to look."""),
    ("Why one part in 10^15 is a beginning, not an end", """The best optical atomic clocks, using electrons in trapped ions or lattices of strontium or ytterbium atoms, now reach around one part in 10^18. So the first nuclear clocks are about a thousand times worse than the best clocks today. That's normal for a first device. The first cesium clock in 1955 was far worse than today's.

The promise is in what's possible later. Because the nucleus is shielded, theorists expect a mature thorium clock could reach one part in 10^19, and do it in a solid crystal rather than an elaborate vacuum trap. And because the nuclear transition involves both the strong force and electromagnetism in a delicate balance, its frequency should be far more sensitive, possibly by factors of thousands, to any slow drift in the fine-structure constant, the number that sets the strength of electromagnetism. If that constant wobbles, as some dark-matter models predict, a nuclear clock is the instrument most likely to notice."""),
    ("Why an engineer should care", """Every GPS position is a timing measurement: your receiver works out how far away each satellite is from how long its signal took, and a nanosecond of clock error is about a foot of position error. Clocks that are smaller, tougher and more stable mean navigation that keeps working when satellite signals are jammed or spoofed, which is a live problem in several war zones right now. A solid-state clock is the kind of thing that could eventually ride in a ship, a plane or a cell tower rather than a national laboratory."""),
   ],
   "sources": ["Nature, 'A thorium-229 optical nuclear clock with feedback loop' (Schumm group, TU Wien), 2026, via search summary", "phys.org coverage of the Vienna and Tsinghua clocks and a 30-hour crystal clock (Physical Review Letters), 2026, via search summaries", "Tiedau et al., Physical Review Letters (2024), and Zhang et al., Nature (2024), on laser excitation and frequency measurement of the thorium-229 transition", "BIPM SI brochure (definition of the second)"]},

  {"id": "provedcode", "label": "Explainer · Disclosure: Anthropic makes Claude and released Rattle",
   "headline": "What it means to prove a program correct 'down to the machine code', and what you still have to trust",
   "condensed": """**The news:** Anthropic released **Rattle**, a research language whose compiler refuses to build a program unless it can prove the program meets its stated contracts, with proofs that extend to the x86-64 machine instructions (see The Machine Age).

**The idea is older than AI.** Computer scientists have proved programs correct for decades. The landmarks are **CompCert**, a C compiler whose translation from C to machine code was proved correct by Xavier Leroy and colleagues starting in the mid-2000s, and **seL4**, an operating-system kernel whose C code was proved to match its specification in 2009. When researchers threw random programs at popular compilers to hunt for bugs in 2011, they found hundreds in GCC and LLVM; in CompCert's verified core, they found none.

**What's new:** doing it as an everyday language, where writing the proof is the compiler's job, not a team of PhDs' job, and aiming it at code written by AI models. If a model writes the code and a machine checks the proof, a human mostly has to read the **contracts**, which are much shorter.

**The catch:** a proof is only as good as what it's about. The diagram below shows what's proved and what's still trusted.""",
   "art": [(trust_stack(), "The 'trusted computing base' of a proved program, simplified. Proofs move trust from big, complex things (the program, the compiler) onto small, inspectable things (the contracts, the checker, the hardware model). They don't eliminate it. Staff drawing.")],
   "full": [
    ("Contracts, in one example", """Suppose you write a function that copies part of one buffer into another. Its contract might say: it **requires** that the source has at least n bytes and the destination has room for n bytes, and it **ensures** that afterward the first n bytes of the destination equal the first n bytes of the source and nothing else in memory changed. The compiler then has to prove that every path through your code keeps those promises, including every loop, every index, every edge case. If you wrote an off-by-one error, the proof fails and the program doesn't compile. That's how a whole class of security bugs, the buffer overflows behind decades of exploits, becomes a compile error.

The famous limit: the contract has to say the right thing. A function that's proved to sort a list will happily be proved correct if the contract forgets to say the output must contain the same elements as the input; then "return an empty list" satisfies it. Writing good contracts is the human skill that remains."""),
    ("Why the machine code matters", """Most verified software stops at the source code and trusts the compiler. CompCert showed why that's risky: ordinary compilers do have bugs, and an optimization bug can turn correct source into wrong machine code. Rattle's design includes a formal model of the x86-64 instruction set and of the Linux system calls it uses, so the proof chain runs from your contract to the bytes the processor executes.

That moves the trust down to two things. First, the proof checker, which is kept deliberately small so humans can review it. Second, the model of the processor: if Intel's or AMD's chip doesn't behave the way the model says (and processors do have errata), the proof is about an imaginary machine. That's the same lesson as the Comet's test article in today's Deep Dive: a proof, like a test, is exact about the thing it describes, and you have to make sure that thing is the one that flies."""),
    ("What it costs", """Proofs are expensive. The seL4 kernel's roughly 8,700 lines of C needed on the order of 200,000 lines of proof, and years of expert work. Rattle's bet is that AI models can now write most of that proof effort, and that the compiler can discharge much of it automatically. The coverage reports its own costs plainly: building the compiler takes hours and 32 GB of memory, and it's a research preview, not a tool to ship with. But the economics are what's changing. If writing code gets cheap because machines write it, checking code becomes the expensive part, and proof is the only checking method that scales to code no human has read."""),
   ],
   "sources": ["github.com/anthropics/rattle and coverage (OfficeChai, systemdesign.academy), Dec 17-19, 2026, via search summaries", "X. Leroy, 'Formal verification of a realistic compiler,' Communications of the ACM (2009)", "G. Klein et al., 'seL4: Formal verification of an OS kernel,' SOSP (2009)", "X. Yang et al., 'Finding and understanding bugs in C compilers' (Csmith), PLDI (2011)"]},
  {"id": "pqkeys", "label": "Explainer · From NIST standards and the Hacker News thread",
   "headline": "Post-quantum keys, and why they're 40 times bigger than the ones they replace",
   "condensed": """**The news:** GitLab.com now accepts **post-quantum SSH keys** (see The Pulse). Here's what that means.

**The threat:** almost all the public-key cryptography protecting the internet, RSA and elliptic curves, rests on math problems (factoring, discrete logarithms) that a large enough **quantum computer** running **Shor's algorithm** could solve quickly. Nobody has such a machine yet. But an attacker can **record encrypted traffic today and decrypt it later**, once one exists. That's why the switch is happening now.

**The replacements:** in 2024, the US standards agency NIST published the first post-quantum standards: **ML-KEM** for agreeing on a shared secret key, and **ML-DSA** for digital signatures. Both are built on **lattices**: problems about finding short vectors in a huge, noisy grid of points in hundreds of dimensions, which nobody knows how to solve efficiently with either kind of computer.

**The cost is size.** An Ed25519 key, today's common SSH key, is **32 bytes** and its signature **64 bytes.** An **ML-DSA-44** public key is **1,312 bytes** and a signature **2,420**; the strongest level, **ML-DSA-87**, is **2,592** and **4,627**. ML-KEM-768's public key is **1,184 bytes**. That's why the commenter who picked the biggest parameters found everyone else had chosen smaller ones: the level-5 options cost noticeably more bandwidth and storage, for a margin most uses don't need. (The commenter likely had a reason, though: US rules for national-security systems, under the NSA's CNSA 2.0 suite, call for the largest sizes.)""",
   "full": [
    ("Two different jobs, two different urgencies", """Key exchange and signatures face the quantum threat on different timelines. A **key exchange** protects secrets, and secrets recorded today can be broken later, so it needs to be quantum-safe **now**. That's why OpenSSH made a hybrid post-quantum key exchange its default years ago, combining a classical algorithm with a lattice one so the connection is safe if either holds. A **signature** proves who you are at the moment you connect. A future quantum computer can't go back in time and impersonate you in a session that already happened, so signature keys, like the SSH keys GitLab now accepts, are less urgent. They matter for long-lived trust: code-signing keys, certificates and firmware that will still be checked in 2040."""),
    ("Why hardware keys can't do it yet", """A commenter noted the new keys don't work on YubiKeys and similar devices. Those keep your private key inside a small secure chip that never lets it out. The chips were designed around elliptic-curve math, with little memory, and ML-DSA's larger keys and its signing process need more room and different circuits. New hardware will come, but for now, the most secure way to hold a classical key (in hardware) and the most future-proof way (post-quantum, in software) are in tension. Hybrid schemes that combine both are the bridge."""),
   ],
   "sources": ["NIST FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA), August 2024: parameter and key sizes", "NSA, Commercial National Security Algorithm Suite 2.0", "OpenSSH release notes on hybrid post-quantum key exchange defaults", "Hacker News, 'GitLab.com now supports post-quantum SSH keys,' via the HN API, Dec 19, 2026"]},
 ]}
