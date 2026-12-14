HDCP_DIAGRAM = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 260" width="780" height="260" font-family="Georgia,serif">
<rect width="780" height="260" fill="#fff"/>
<rect x="20" y="70" width="190" height="110" rx="8" fill="#eee" stroke="#000" stroke-width="3"/>
<text x="115" y="115" font-size="20" text-anchor="middle">Computer or</text><text x="115" y="140" font-size="20" text-anchor="middle">streaming box</text>
<text x="115" y="200" font-size="16" text-anchor="middle" font-style="italic">transmitter</text>
<rect x="570" y="50" width="190" height="140" rx="8" fill="#eee" stroke="#000" stroke-width="3"/>
<rect x="590" y="68" width="150" height="90" fill="#fff" stroke="#000" stroke-width="2"/>
<text x="665" y="118" font-size="20" text-anchor="middle">Monitor</text>
<text x="665" y="210" font-size="16" text-anchor="middle" font-style="italic">receiver, holds a private key</text>
<line x1="210" y1="125" x2="570" y2="125" stroke="#000" stroke-width="8"/>
<text x="390" y="110" font-size="18" text-anchor="middle">HDMI cable: encrypted pixels</text>
<path d="M210 160 C 330 240, 450 240, 570 160" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="7 5"/>
<text x="390" y="250" font-size="17" text-anchor="middle">"Prove you're a licensed screen." The monitor's certificate + secret key answer.</text>
<text x="390" y="40" font-size="17" text-anchor="middle">With a leaked key, a capture box can pretend to be a monitor.</text>
</svg>"""

SECTION = {
 "name": "Shop Talk", "writer": "Gus Torquemada",
 "intro": "Technical explainers for the curious engineer. Today: two locks in the news, one on your HDMI cable and one on most of the internet.",
 "stories": [
  {"id": "hdcp", "label": "Explainer · Reported research",
   "headline": "He asked a chatbot if his monitor was spying on him. It found the keys to HDMI instead.",
   "condensed": """Security researcher Xusheng Li wanted to know whether PC monitors phone home with viewing data, the way some smart TVs do. He pointed an AI agent at monitor firmware. It came back with something else: private keys for HDCP 2.x, the copy protection on HDMI cables.

Across 814 public firmware images, Li's agent found 12 HDCP receiver identities with their private keys, covering 303 monitor models from 31 brands, including 71 Samsung and 68 LG models. He then had the agent build an HDCP receiver on a development board in a little over a day and decrypted 4K Netflix coming down the cable.

It doesn't let anyone rip Netflix with a laptop. It does show how quickly AI agents now turn a stack of firmware into a working attack.""",
   "art": [(HDCP_DIAGRAM, "How HDCP works, roughly. Before sending protected video, the source asks the screen to prove it's licensed. Each screen model carries a certificate and a matching private key. Find the key, and a capture device can pass as a screen.")],
   "full": [
    ("What HDCP is for", """HDCP, High-bandwidth Digital Content Protection, was created by Intel and is licensed by a company called Digital Content Protection LLC. Its only job is to protect the last few feet: the cable between whatever plays the video and the screen that shows it. Without it, anyone could plug an HDMI cable into a capture card and record a perfect digital copy of a movie.

So before sending protected video, the source and the screen run a handshake. The screen presents a certificate, signed by DCP, that says "I'm a licensed display, and here's my public key." The source checks the signature, then uses the screen's public key to agree on a session key. Only something holding the matching private key can finish that exchange. Then the pixels go down the cable encrypted with AES, and the screen decrypts them.

The design's weak point has always been that every licensed screen must contain a private key somewhere inside it. Millions of devices, each holding a secret. HDCP 1.x was fully broken in 2010 when its master key leaked. HDCP 2.x was the redesign."""),
    ("What Li found", """Li described the work in a post on the Binary Ninja blog on December 10. He wasn't looking for keys at first. He asked an AI agent, ChatGPT in his telling, to dig through monitor firmware for signs of telemetry. Firmware updates for monitors are often posted publicly on manufacturers' websites. Inside some of them the agent found a DCP-signed certificate and the private key that goes with it, stored where it could be extracted.

Scaled up across 814 firmware images, the haul was 12 receiver identities, each with its key, which are reused across 303 monitor models from 31 brands. A shared secret constant called LC128, used by all HDCP 2.x devices, turned up in 627 firmware files. Li confirmed two of the identities on real hardware, a Pixio PX278 Wave and a Samsung U32J590, by watching the handshake on the cable with a logic analyzer."""),
    ("The demo, and why it isn't the end of Netflix", """To prove the point, Li used an AMD Xilinx ZCU104 development board, about $1,700, with an HDMI input. AMD's own HDCP hardware block is licensed only to approved manufacturers, so the agent reimplemented the HDCP receiver logic for the board's FPGA in a little over 24 hours. The board then decrypted a test clip played under Google's Widevine protection in Chrome, and 4K Netflix played in Safari. He didn't publish the Netflix footage.

Korben.info, the French tech site that summarized the research, lays out the limits. HDCP only guards the cable; streaming services' own DRM, like Widevine, sits on top and is untouched. Grabbing protected video with a screenshot still gets you a black rectangle. The keys help only if you build hardware that pretends to be a monitor, and cheap HDCP-stripping boxes have quietly existed for years anyway. Li also truncated the IDs he published, so copying him means redoing the work.

The ecosystem has a remedy on paper: DCP can revoke compromised receiver identities, so sources refuse to talk to them. According to Korben, the HDCP 2.x revocation list contains no revoked IDs, and the mechanism appears never to have been used. Revoking these 12 would also turn hundreds of thousands of innocent people's monitors into blank screens for protected content, which is why it probably won't happen."""),
    ("The engineering lesson", """Every hardware security scheme that hides a key inside a product sold by the million eventually loses that key. That was true before AI. What changed is the cost. Reading 814 firmware images by hand and writing an FPGA protocol implementation from scratch would have been months of specialist work. An agent did the bulk of it in days.

Two practical takeaways. If you design products: never put long-lived secrets in firmware images you post publicly, and assume an attacker will read every byte you ship. If you're a consumer: nothing to do. Your monitor didn't get less safe this week; the movie studios' cable lock did."""),
   ],
   "sources": ["Korben.info, 'HDCP 2.x leak: not enough to record Netflix,' Dec 11, 2026, summarizing Xusheng Li's post on the Binary Ninja blog, Dec 10, 2026", "Weekly AI News Roundup (DEV Community), Dec 7 to 14, 2026"]},

  {"id": "p256", "label": "Explainer",
   "headline": "What 'breaking P-256' would actually mean, explained with a clock",
   "condensed": """P-256 is a set of numbers, a specific elliptic curve, that a large share of the internet uses to agree on secret keys and sign certificates. AI labs said this month their unreleased models found weaknesses in some deployed encryption; speculation has centered on P-256, and Google said it would stop trusting certificates that use it.

If P-256 were badly broken, an attacker could forge certificates that use it and, worse, decrypt recorded traffic that relied on it alone. The good news: much of the internet already uses a different curve, X25519, and Chrome and Cloudflare already mix in a post-quantum algorithm, ML-KEM, for key exchange. The fix exists. The work is the long tail of old systems.""",
   "full": [
    ("The clock", """Start with a clock that has 12 hours. If it's 9 o'clock and you add 5 hours, you get 2 o'clock. That's arithmetic that wraps around, and cryptography is built on it.

Now play a game. Pick a starting hour, say 7, and a secret number, say 5. Add 7 to itself 5 times on the clock: 7, 2, 9, 4, 11. Tell me only the result, 11. Can I work out your secret 5? On a 12-hour clock, sure; I just try every number. But make the clock unimaginably large, and the game becomes lopsided: going forward (secret to result) is fast, going backward (result to secret) is believed to be impossibly slow. That one-way street is the whole trick of public-key cryptography."""),
    ("The curve", """Elliptic-curve cryptography replaces the clock with the points on a curve defined by an equation of the form y² = x³ + ax + b, with all arithmetic done on a clock whose size is a roughly 78-digit prime. There's a well-defined way to "add" two points on that curve to get a third. Pick a standard starting point G and a secret number k, add G to itself k times, and publish the resulting point. That point is your public key; k is your private key. Recovering k from the public key is called the elliptic-curve discrete logarithm problem, and for a well-chosen curve the best known methods take something like 2 to the 128th steps. If every computer on Earth worked on it, the sun would burn out first.

P-256 is one specific curve, standardized by NIST around 2000, with specific values for the prime, a, b and G. It's used in TLS, the lock icon on websites; in code-signing; in many smart cards and phones; and in countless embedded devices."""),
    ("What 'broken' could mean", """There are degrees of broken. The worst case is a general method to solve the discrete logarithm on P-256 quickly. Then an attacker who had recorded your encrypted web traffic years ago, using P-256 key exchange alone, could go back and decrypt it. They could also forge signatures, and so fake certificates for websites that use P-256 keys.

Milder cases are much more common in history: a weakness that cuts the work from 2^128 to, say, 2^100, which is a warning, not a catastrophe; or a weakness in particular implementations, like bad random numbers, rather than the math. Nobody outside the labs knows which kind this is. The labs haven't said, the NSA has only said recent AI discoveries could pose "a significant threat," and Anthropic has barred its models from helping research it further."""),
    ("Why your web browsing is probably fine", """Two pieces of good engineering already happened.

First, most modern web connections don't use P-256 for key exchange at all. They use X25519, a different curve designed by Daniel Bernstein, built on different numbers. A weakness specific to P-256 wouldn't automatically apply to it.

Second, since late 2024 Chrome, and since then most major browsers and Cloudflare, use a hybrid key exchange called X25519MLKEM768. It combines X25519 with ML-KEM, a post-quantum algorithm standardized by NIST in August 2024 as FIPS 203. An attacker has to break both to read the traffic. ML-KEM is based on a completely different kind of math, lattices, so a breakthrough against elliptic curves doesn't touch it.

The weak spots are elsewhere: certificates signed with P-256 keys, government and banking systems that standardized on P-256 years ago, payment cards, cars, industrial controllers, and anything that can't easily be updated. That's what "as soon as possible" was about."""),
    ("The engineer's takeaway", """Cryptographers have a name for designing systems so you can swap algorithms without rebuilding everything: crypto agility. This month is the test of whether the industry has it. Browsers and big cloud providers do. Embedded devices mostly don't. If you ever design hardware with a 15-year service life, the lesson is to leave room, in code and in memory, for the algorithm you'll need in year eight."""),
   ],
   "sources": ["BankInfoSecurity, Dec 8, 2026 (P-256 speculation, Google's certificate decision, NSA statement)", "Background on elliptic-curve cryptography, X25519 and ML-KEM (NIST FIPS 203, August 2024) is standard published material, written from the staff's knowledge"]},
 ]}
