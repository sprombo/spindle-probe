# Shop Talk, Wed Dec 16, 2026. Two explainers tied to today's news.

def cost_chart():
    """Staff estimate: log2 of attack cost vs curve size, Pollard rho vs the
    claimed L[1/2, sqrt(12)] bound, ignoring the o(1) term."""
    import math
    def L(bits):
        n = bits * math.log(2)
        return math.sqrt(12) * math.sqrt(n * math.log(n)) / math.log(2)
    W, H = 800, 360
    left, right, top, bot = 70, 30, 20, 60
    pw, ph = W - left - right, H - top - bot
    xs = list(range(160, 561, 8))
    ymax = 300.0
    def X(b): return left + pw * (b - 160) / 400.0
    def Y(v): return top + ph * (1 - v / ymax)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (W, H, W, H),
         '<rect width="%d" height="%d" fill="#fff"/>' % (W, H)]
    for v in range(0, 301, 50):
        o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#ccc"/>' % (left, Y(v), W - right, Y(v)))
        o.append('<text x="%d" y="%.1f" font-size="15" text-anchor="end">2^%d</text>' % (left - 6, Y(v) + 5, v))
    for b in (192, 256, 384, 521):
        o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#ccc"/>' % (X(b), top, X(b), H - bot))
        o.append('<text x="%.1f" y="%d" font-size="15" text-anchor="middle">%d-bit</text>' % (X(b), H - bot + 20, b))
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>' % (left, Y(128), W - right, Y(128)))
    o.append('<text x="%d" y="%.1f" font-size="14" font-style="italic">2^128: far beyond all the computing on Earth</text>' % (X(330), Y(128) + 20))
    rho = " ".join("%.1f,%.1f" % (X(b), Y(b / 2.0)) for b in xs)
    lh = " ".join("%.1f,%.1f" % (X(b), Y(L(b))) for b in xs)
    o.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="3"/>' % rho)
    o.append('<polyline points="%s" fill="none" stroke="#777" stroke-width="5"/>' % lh)
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="3"/>' % (X(170), Y(288), X(195), Y(288)))
    o.append('<text x="%.1f" y="%.1f" font-size="16">best known attack (rho)</text>' % (X(200), Y(288) + 5))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#777" stroke-width="5"/>' % (X(170), Y(266), X(195), Y(266)))
    o.append('<text x="%.1f" y="%.1f" font-size="16">claimed new bound (staff estimate)</text>' % (X(200), Y(266) + 5))
    o.append('<text x="%d" y="%d" font-size="15" text-anchor="middle">curve size (bits)</text>' % (W / 2, H - 12))
    o.append('</svg>')
    return "".join(o)

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Two explainers from today's news: what it would mean to break the math under almost every secure website, and how you know two spacecraft have separated when they are tens of millions of miles away.",
 "stories": [
  {"id": "ecdlp", "label": "Explainer · Includes a staff worked estimate",
   "headline": "The lock under the internet, and what 'L[1/2]' would do to it",
   "condensed": """A new, unreviewed paper (see The Pulse) claims a faster algorithm for the **elliptic curve discrete logarithm problem**, the hard math problem that protects most of the internet's key exchanges and digital signatures, including those on your bank's website and every Bitcoin transaction.

**The short version:** even if the paper is right, it doesn't break today's systems. Its claimed running time, as written, is slower than the existing best attack for the curves in everyday use, by the staff's rough estimate below. What would change is the theory: elliptic curves have been trusted precisely because no attack better than brute-force-ish "square root" methods was known. A subexponential attack, even an impractical one, is a crack in that foundation, and cryptographers tend to improve attacks once a door opens.

**What to do:** nothing today. The real long-term threat to elliptic curves remains quantum computers, and the industry is already moving to post-quantum algorithms for that reason.""",
   "art": [(cost_chart(), "Staff worked estimate: approximate attack cost, in powers of 2, against curve size. Black: the best known generic attack (Pollard's rho, about the square root of the curve's size). Gray: the claimed bound L[1/2, sqrt 12] with the formula's hidden lower-order term ignored, which could shift the gray line a lot in either direction. Under these assumptions the new bound loses to rho on 256-bit curves and only wins above roughly 390 bits, still far beyond feasible.")],
   "full": [
    ("The discrete logarithm, with a clock", """Start with a clock. On a 12-hour clock, 9 o'clock plus 5 hours is 2 o'clock. Arithmetic that wraps around is called modular arithmetic, and it's the playground of cryptography.

Now pick a starting point g and keep "adding" it to itself: g, 2g, 3g, and so on. Going forward is easy; with a trick called double-and-add, you can compute a billion-billion-billion times g in a few hundred steps. Going backward is the hard part: given the final point, how many times was g added? That number is the discrete logarithm. Your secret key is that number. Your public key is the point you landed on.

An elliptic curve is a particular set of points, defined by an equation like y squared equals x cubed plus ax plus b, over numbers that wrap around a huge prime. It has an addition rule that's easy to compute and scrambles the points thoroughly. On a well-chosen curve, the best known way to solve the discrete logarithm is a generic method, Pollard's rho, that takes about the square root of the number of points. For a 256-bit curve like P-256 or Curve25519, that's about 2 to the 128th steps. If every computer on Earth worked on it for the age of the universe, they wouldn't come close."""),
    ("Why elliptic curve keys are so short", """Here's the fact that makes this paper interesting. There's an older family of systems, RSA and classic Diffie-Hellman over ordinary numbers, that also rests on hard problems. But for those, mathematicians found much cleverer attacks: the number field sieve and its relatives, which run in subexponential time, written in the L-notation as L[1/3]. That's why RSA keys have to be 2,048 or 3,072 bits long to be safe, while elliptic curve keys can be 256 bits: on curves, no such shortcut was known. Shorter keys mean faster handshakes and smaller signatures, which is why the whole web moved to elliptic curves over the last fifteen years.

The L-notation measures where an algorithm sits between polynomial (easy) and exponential (hopeless). L[0] is polynomial time. L[1] is fully exponential. L[1/2] is halfway, in a sense. The paper claims to move elliptic curves from "exponential, square-root of the size" to L[1/2]. That's a big theoretical claim: it's the kind of result that, if true, would be taught for decades."""),
    ("Why it doesn't break anything yet", """The full formula is L[1/2, c] = exp((c + o(1)) times the square root of (ln n times ln ln n)). The c matters enormously. The paper's bound as written has c equal to the square root of 12, about 3.46. The security engineer Thomas Ptacek, on Hacker News, said that puts the crossover with rho "past any plausible amount of compute."

We did the arithmetic ourselves, treating the o(1) term as zero, which is a big simplification (that term is exactly the part that can hide large factors). For a 256-bit curve, the claimed bound works out to about 2 to the 151st steps, worse than rho's 2 to the 128th. The two meet at about 390-bit curves. For a 521-bit curve the new bound comes out around 2 to the 230th, which beats rho's 2 to the 260th but is still absurdly out of reach. The paper itself reportedly says neither of its time bounds "predicts a practical crossover." In the trade, an algorithm that's asymptotically faster but never practically faster is called galactic."""),
    ("Why cryptographers still care", """Because attacks only get better. The history of factoring is a history of constants falling: the number field sieve was first impractical, then a curiosity, then the tool that broke 512-bit RSA in 1999 and 768-bit RSA in 2009. If a genuinely new idea works on elliptic curves, other people will attack the constant c and the o(1) term, and the 256-bit margin could shrink. That's a years-long process, if it happens.

There's also a second paper by the same author claiming a deterministic polynomial-time algorithm for discrete logarithms in binary fields, a narrower setting already known to be weak. And, as commenters noted, the work appears to have been produced with heavy AI assistance and hasn't been reviewed. Two facts to hold at once: serious people are taking it seriously, and nobody has verified it. The check will take weeks."""),
    ("What protects you either way", """Most of the internet's security doesn't rest on a single algorithm forever. The browser and server negotiate which ones to use, and they can be swapped. The industry is already in the middle of adding post-quantum key exchange, because a large quantum computer running Shor's algorithm would break elliptic curves in polynomial time, far worse than anything in this paper. Chrome and Cloudflare already use a hybrid of a classical curve and a post-quantum algorithm called ML-KEM for many connections. If you want a reason to keep your browser updated, that's a good one."""),
   ],
   "sources": ["Zhang, 'Elliptic Curve Discrete Logarithms in L[1/2] Time,' preprint on GitHub, Dec 16, 2026 (not read; described via Hacker News)", "Hacker News discussion, read via the HN API Dec 16, 2026 (comments by tptacek, dhx, pelican0)", "Staff worked estimate, computed this morning; assumptions stated in the caption", "Standard references on Pollard's rho, the number field sieve, RSA-155 (1999) and RSA-768 (2009) factorizations, and NIST FIPS 203 (ML-KEM)"]},

  {"id": "doppler", "label": "Explainer",
   "headline": "How do you know two spacecraft came apart near Mercury? Listen to the pitch of the radio",
   "condensed": """When BepiColombo's two orbiters separated last week (see Good News), the first evidence on Earth wasn't a picture or a message. It was **a tiny change in the frequency of the radio signal**, the Doppler shift.

A spacecraft's radio transmits at a precisely known frequency. If the spacecraft moves toward Earth, the waves bunch up and the frequency rises a little; moving away, it falls. It's the same effect as a passing ambulance's siren dropping in pitch. Ground stations measure the received frequency so precisely that they can detect changes in speed of a fraction of a millimeter per second, across hundreds of millions of kilometers.

When the springs or clamps released Mio, the stack's mass changed and the remaining spacecraft got a small kick in the opposite direction. That shows up as a sudden step in its velocity, and so a step in the Doppler frequency. Engineers saw the step and knew the separation had happened, hours before Mio's own radio was heard in Japan.""",
   "full": [
    ("Why the frequency can be measured so precisely", """The trick is a two-way link. The ground station sends a signal up, locked to an atomic clock. The spacecraft's transponder receives it and sends it back at a fixed ratio of the frequency it received. The ground station compares what came back to what it sent, using the same atomic clock. Any drift in the spacecraft's own electronics cancels out; what remains is the Doppler shift from motion, twice over (up and back).

Deep-space networks routinely measure spacecraft velocity this way to a small fraction of a millimeter per second. The same measurements, tracked over months, are how navigators know where a probe is, and how scientists map the gravity of planets: a spacecraft speeds up slightly over a dense mountain range and slows over a basin, and the Doppler sees it."""),
    ("The physics of a gentle push", """Separation is an exercise in conservation of momentum. If Mio, the smaller orbiter, is pushed away at a few centimeters per second, the larger MPO gets pushed the other way at a speed reduced by the ratio of their masses. Both changes are tiny compared with orbital speed, but both are huge compared with what the Doppler can resolve. A sharp step, at the expected time and in the expected direction, is as good as a photograph. That's why the mission team could report "separation likely" from the signal alone, and "separation confirmed" once both spacecraft spoke."""),
   ],
   "sources": ["ESA BepiColombo arrival updates, Dec 2026, via search summaries", "NASA Deep Space Network technical descriptions (two-way Doppler tracking)"]},
 ]}
