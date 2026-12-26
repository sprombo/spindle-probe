# This Day in History, Dec 26.

def fm(w=820, h=300):
    """AM vs FM with a noise spike."""
    import math
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    def curve(y0, f):
        return " ".join("%.1f,%.1f" % (110 + i * 0.5, y0 - f(i / 2.0)) for i in range(0, 1361))
    sp = lambda x: 26 * math.exp(-((x - 430) / 7.0) ** 2)
    env = lambda x: 24 + 14 * math.sin(2 * math.pi * x / 340)
    am = lambda x: (env(x) + sp(x)) * math.sin(2 * math.pi * x / 17)
    ph = lambda x: 2 * math.pi * (x / 17.0) - 7.5 * math.cos(2 * math.pi * x / 340)
    fm_ = lambda x: (30 + sp(x)) * math.sin(ph(x))
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="2"/>' % curve(80, am))
    out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="2"/>' % curve(215, fm_))
    for y in (179, 251):
        out.append('<line x1="110" y1="%d" x2="790" y2="%d" stroke="#777" stroke-width="2" stroke-dasharray="8,6"/>' % (y, y))
    out.append('<text x="20" y="88" font-size="24" font-weight="bold">AM</text><text x="20" y="223" font-size="24" font-weight="bold">FM</text>')
    out.append('<text x="556" y="18" font-size="17">lightning</text>')
    out.append('<text x="410" y="290" font-size="17" font-style="italic" text-anchor="middle">FM keeps the message in the spacing, so the receiver can trim off everything past the dashed lines.</text></svg>')
    return "".join(out)

SECTION = {
 "name": "This Day in History", "writer": "Professor Dusty Footnote",
 "intro": "December 26: a glow in a shed, a radio without the crackle, and a hard morning in Minnesota.",
 "stories": [
  {"id": "history", "label": "History · Dates checked by search for the first four items; details from the standard accounts",
   "headline": "1898: the Curies tell the Academy about something very radioactive, in a shed",
   "condensed": """**1898. Radium.** A paper by **Marie and Pierre Curie** and their colleague Gustave Bemont was read to the French Academy of Sciences. They'd found a new element, or at any rate its fingerprint, in the waste from a uranium mine. It was so radioactive that they named it for that. They hadn't got enough of it to **see**.

**1862. Mankato, Minnesota.** Thirty-eight **Dakota** men were hanged at once, before a crowd. It's still the largest mass execution in American history. It followed a short, bloody war that began after promised food and payments didn't come. A military commission had condemned **303**, some in trials that lasted a few minutes. President **Lincoln** went through the records himself and struck out most of the names. He let **39** stand, and one of those was reprieved. Dakota riders have for years made a winter journey to Mankato to arrive on this day.

**1933. FM radio.** **Edwin Howard Armstrong** was granted a batch of patents, four or five depending on who's counting, for a new way to send sound. See below.

**1966. Kwanzaa.** The first one was held in Los Angeles, sixty years ago tonight, by a small group around **Maulana Karenga**. The name's from the Swahili for "first fruits." It runs seven days, with a candle for each.

**2004. The Indian Ocean.** The Deep Dive.""",
   "art": [(fm(), "A stroke of lightning adds height to both waves. Only one of them cares. Staff drawing.")],
   "full": [
    ("Four years in a shed", """Naming radium took an afternoon. **Proving** it took nearly four years.

Chemists wanted to see some and weigh it. The Curies had **tons** of brown mine waste carted to a leaky shed in Paris that had been used for dissecting corpses. Marie stirred boiling vats of it with an iron rod nearly as tall as she was. Then came thousands of rounds of crystallizing. Each time you dissolve the salt, let part of it crystallize, and keep the part that's a shade richer. In 1902 she had about a **tenth of a gram**.

At night they liked to walk back and look at it. The bottles **glowed** on the shelves, and she said it was like faint fairy lights.

Nobody knew what the light was costing. Pierre carried a sample in his pocket and wrote with interest about the burn. Marie died in 1934 of a blood disease that was very probably due to it, though her wartime X-ray work may have done as much. Her notebooks are still kept in lead-lined boxes, and will need to be for a very long time. Half of the radium in them will be left in about **1,600 years**.

They could've patented the process, and they talked it over and didn't. It'd be contrary to the scientific spirit, Marie said. She later had to go to America to be **given** a gram of it."""),
    ("The man who got rid of the crackle", """We met Mr. Armstrong on Christmas Eve, in the story on Fessenden's radio. This is his finest thing and his saddest.

AM radio puts the music in the **height** of the wave. Lightning, motors and thunderstorms also add height, so you hear them. The great minds of the 1920s had looked at changing the wave's **frequency** instead, and one had proved on paper that it didn't help. He was right about what he'd worked out. He'd assumed you'd want to keep the frequency swing **small**, to save room on the dial.

Armstrong made it **wide**. That was the whole idea. Swing it hard, many times wider than the sound itself, and a crash of static, which can only push the timing about a little, is lost in the swing. Then clip the top and bottom off the wave and throw the crackle away with the trimmings. He spent bandwidth to buy silence. Every engineer since who's traded one for the other is his pupil.

He showed it in 1935. People heard a glass of water being poured, over the air, and it sounded like water.

It didn't go well for him. The big radio company had a great deal of money in AM, and then in television. In 1945 the FM band was moved, and every set he'd sold stopped working. Years of lawsuits took his money and then his marriage. In **1954** he took his own life. His widow, **Marion**, went on with the cases, one after another, for more than a decade. She **won every one**."""),
   ],
   "sources": ["Radium: Live Science, History Today, via search summaries. Armstrong patents: Columbia University's Armstrong papers blog (five) and IEEE-USA Insight (four), via search summaries. Mankato: Star Tribune, The Nation, EJI, via search summaries. Kwanzaa: BET, Wikipedia, via search summaries", "All other details are from the standard biographies as remembered, not rechecked today"]},
 ]}
