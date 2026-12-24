# The Deep Dive, Thu Dec 24, 2026: Reginald Fessenden and the Christmas Eve
# broadcast of 1906. What was confirmed by search today vs. given from the
# standard accounts is separated in the sources.
import math

def waves(w=820, h=420):
    """Spark, continuous wave, and a voice riding on a continuous wave."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    def curve(y0, fn, title):
        out.append('<text x="20" y="%d" font-size="19" font-weight="bold">%s</text>' % (y0 - 52, title))
        pts = []
        for i in range(0, 1561):
            x = i / 2.0
            pts.append("%.1f,%.1f" % (20 + x, y0 - 38 * fn(x)))
        out.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="1.6"/>' % " ".join(pts))
        out.append('<line x1="20" y1="%d" x2="800" y2="%d" stroke="#aaa"/>' % (y0, y0))
    curve(80, lambda x: math.exp(-(x % 195) / 28.0) * math.sin(2 * math.pi * (x % 195) / 12.0), "Spark: a row of handclaps")
    curve(215, lambda x: math.sin(2 * math.pi * x / 12.0), "Alternator: one steady, silent hum")
    voice = lambda x: 0.55 + 0.30 * math.sin(2 * math.pi * x / 260.0) + 0.15 * math.sin(2 * math.pi * x / 87.0)
    curve(350, lambda x: voice(x) * math.sin(2 * math.pi * x / 12.0), "Alternator with a voice: the height of the hum follows the sound")
    out.append('<text x="20" y="412" font-size="16" font-style="italic">Not to scale. A real voice wave spans dozens of radio waves for each one drawn here.</text>')
    out.append('</svg>')
    return "".join(out)

def ledger(w=820, h=430):
    """What the record supports, 1900-1907, vs. the Christmas claim."""
    rows = [("Dec 23, 1900", "Voice sent one mile, Cobb Island", 3),
            ("Jan 1906", "Two-way telegraphy, Massachusetts to Scotland", 3),
            ("Nov 1906", "A voice overheard in Scotland", 2),
            ("Dec 5, 1906", "The Scottish tower falls", 3),
            ("Dec 21, 1906", "Speech and music shown to invited experts", 3),
            ("Dec 24, 1906", "The Christmas Eve program", 1),
            ("Dec 31, 1906", "The New Year's Eve program", 1),
            ("Mar 20, 1907", "First speech or music in the Hart log", 3)]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    fills = {3: "#000", 2: "#999", 1: "#fff"}
    for i, (d, t, k) in enumerate(rows):
        y = 34 + i * 42
        out.append('<circle cx="190" cy="%d" r="11" fill="%s" stroke="#000" stroke-width="2.5"/>' % (y, fills[k]))
        out.append('<text x="168" y="%d" font-size="19" text-anchor="end">%s</text>' % (y + 6, d))
        out.append('<text x="216" y="%d" font-size="20">%s</text>' % (y + 7, t))
    for x, k, t in ((40, 3, "documented at the time"), (320, 2, "a later account"), (560, 1, "one man's letter, 1932")):
        out.append('<circle cx="%d" cy="396" r="9" fill="%s" stroke="#000" stroke-width="2"/><text x="%d" y="402" font-size="17">%s</text>' % (x, fills[k], x + 18, t))
    out.append('</svg>')
    return "".join(out)

STORY = {
 "id": "fessenden", "label": "Deep Dive · History, 120 years ago tonight; the central event is disputed",
 "headline": "The night radio learned to sing: Reginald Fessenden, a violin, and a Christmas Eve broadcast that may never have happened",
 "condensed": """**The legend:** on **Christmas Eve, 1906**, 120 years ago tonight, wireless operators on ships off New England were listening to the usual clatter of dots and dashes. Then, out of the headphones, came a **human voice**. A man read from the Bible. He played "O Holy Night" on the violin and wished them a merry Christmas. It was the first radio broadcast in history.

**The trouble:** the only source for it is **a letter the man himself wrote 25 years later**. No newspaper mentioned it. No ship's log has been found that records it. An operator who kept careful notes, and who did hear this same station on other nights, wrote down nothing.

**The twist:** the man was **Reginald Fessenden**, and nearly everything __else__ he claimed is true, and stranger than the legend. He really had sent a voice through the air in 1900. He really had built, against the advice of the whole profession, the machine that made radio possible. And three nights before that Christmas Eve he really did send speech and music, in front of witnesses.

**Why read the long version:** it's a story about how a good idea can be right for years while everyone's equipment is wrong, and about how we decide what happened.""",
 "art": [(waves(), "The whole argument in three lines. A spark makes separate bursts, good for dots and dashes. A voice needs something smooth to ride on. Staff drawing."),
         (ledger(), "What the record holds. Black: written down at the time. Gray: a later or thinner account. White: known only from Fessenden's 1932 letter. Staff drawing.", 7)],
 "full": [
  ("Dots, dashes and a wrong idea", """To see what Fessenden was up against, you have to hear radio as it was in 1900. It sounded like **frying**.

Guglielmo Marconi had shown that you could signal through the air with a **spark**. Charge up a wire, let it jump a gap, and the burst of current sets the antenna ringing. It rings for a tiny fraction of a second, dies away, and then the next spark sets it ringing again. At the far end, each burst nudges a fussy little device called a **coherer**, a glass tube of metal filings that clump together when a signal hits them and have to be tapped loose afterward. Long bursts for dashes, short ones for dots. It worked. By 1901 Marconi was reporting a signal across the Atlantic.

And because it worked, the profession built a theory around it. Wireless, the thinking went, was a kind of **whip crack**. The sudden violence of the spark was what threw the waves off the antenna. More spark, more distance.

Reginald Aubrey Fessenden thought that was nonsense. He was a big, red-bearded, combative Canadian, born in Quebec in 1866, a minister's son. He'd talked his way into a job with **Thomas Edison** by not taking no for an answer, become one of his chief chemists, lost the job when Edison's money ran short, and ended up a professor in Pittsburgh. He had a gift for physics and very little for getting along.

His idea was simple. Radio waves weren't a whip crack. They were **like sound, or light**: a smooth, continuous vibration. The way to send them was to hum one steady note, forever, and never let it die away."""),
  ("Why a voice can't ride on a spark", """This wasn't a quarrel about taste. It decided what radio could **be**.

If all you want is dots and dashes, a string of bursts is fine. But Fessenden wanted to send the human voice, without wires. A voice isn't on or off. It's a continuous, wriggling change in air pressure, with detail in it up to several thousand wiggles a second.

Picture the voice as a drawing and the radio signal as the paper. With a spark, the paper comes in torn scraps with gaps between them. Draw a face on that and you get noise. You need an unbroken sheet. In radio terms, you need a **continuous wave**, vibrating so fast and so evenly that the ear can't hear it at all. Then you let the voice squeeze it, making the wave taller where the sound pressure is high and shorter where it's low. At the other end you throw away the wave and keep the **outline** of its height. The outline is the voice.

We call that **amplitude modulation**. It's the AM on an AM radio. In 1900 there was no machine in the world that could make the sheet of paper."""),
  ("'Is it snowing where you are, Mr. Thiessen?'", """He tried it anyway with scraps, as small and as close together as he could make them.

In 1900 the **US Weather Bureau** hired him to send forecasts by wireless, and he set up on **Cobb Island**, a flat bit of land in the Potomac south of Washington. He put up two sets of **50-foot masts, a mile apart**. He had a spark apparatus built that would fire, by the usual account, some **10,000 times a second**, so fast that the bursts nearly ran together. Then he put a carbon telephone microphone in the line to the antenna and shouted into it.

On **December 23, 1900**, he said:

> One, two, three, four. Is it snowing where you are, Mr. Thiessen? If it is, telegraph back and let me know.

It was, more or less, and Mr. Thiessen did. According to those who were there, the words came through **intelligibly**, along with what one account calls an "extremely loud disagreeable noise," from the uneven spark. So the first words ever sent by radio were about the **weather**. They were spoken by a man shouting over the sound of his own invention.

It proved the principle, and it proved him right about the scraps. The noise was the gaps. To get rid of them he'd need a machine nobody had made.

The Weather Bureau job ended in 1902, in a quarrel. Fessenden said the bureau's chief had demanded a half share of his patents. This was the first of several such exits."""),
  ("The machine they said would fly apart", """Every power station has an **alternator**. A wheel of magnets spins past coils of wire, and each time a magnet goes by, the current in the coil swings one way and then the other. In your house it swings 60 times a second.

Fessenden asked: what if it swung **fifty thousand** times a second? Then you wouldn't need a spark at all. You could connect the generator directly to an antenna, and it would hum, smoothly, all day.

The arithmetic is unkind. The frequency is the number of poles times the turns per second. To get 50,000 you might have a disk with **300 teeth** around the edge, spinning at **10,000 revolutions a minute**. (That's a staff example. The sources I found disagree on the real machine's speed, and one photo caption says 20,000.) A disk a foot across turning at 20,000 revolutions a minute has a rim moving at about **1,050 feet a second**, close to the speed of sound. Every ounce at the edge pulls outward as if it weighed more than **two tons**. The gap between the spinning teeth and the coils has to be kept to the thickness of a few sheets of paper. If the disk wobbles, it's shrapnel.

He took the idea to **General Electric**, which gave it first to the great Charles Steinmetz, whose machine reached only 10,000 cycles, and then to a young Swedish engineer named **Ernst Alexanderson**.

There followed a fight that will be familiar to anybody who has ever been either a customer or an engineer. Alexanderson wanted an **iron** core for the stationary part, because iron gathers up magnetism. Fessenden was certain that iron would **overheat** at such speeds, and insisted on **wood.** So Alexanderson ran tests. He got Swedish iron rolled into strips **a thousandth and a half of an inch** thick, and found they'd run cool up to 100,000 cycles. The customer still said wood. GE built it in wood.

Alexanderson was right, and later machines had iron. But the wooden one **worked**. It was delivered in 1906 and ran, depending on whose account you read, at 50,000 to 80,000 cycles a second, with something like **half a kilowatt**. That's less than a toaster. It was the first machine that could hum a radio note without a stutter."""),
  ("Two towers", """By then Fessenden had backers. Two Pittsburgh bankers, **Thomas Given** and **Hay Walker**, had formed the **National Electric Signaling Company** around him in 1902. What the bankers wanted wasn't speech. They wanted **telegrams across the ocean**, to compete with Marconi and the cable companies.

So in 1905 he put up two towers. One stood at **Brant Rock**, Massachusetts, on the shore south of Boston. Its twin was at **Machrihanish**, on the west coast of Scotland. Each was a single steel tube over **400 feet high**, about three feet across, standing on an insulating base and held up by guy wires. A **steam engine** turned the dynamo.

In **January 1906** they talked to each other. It was the first **two-way** wireless exchange across the Atlantic. Marconi had only managed it in one direction at a time. It was erratic. It worked at night and mostly not by day, it worked in winter and not in summer, and Fessenden, who measured everything, kept records of why.

Then something odd happened. One night that **November**, one of his engineers, Adam Stein, was at Brant Rock speaking by experimental radiotelephone to the test station at **Plymouth**, eleven miles off, telling them how to run the alternator. The story goes that days later a letter arrived from Scotland. The operator at Machrihanish, James Armor, wrote that he'd been listening for telegraph signals and had heard **Stein's voice**, giving instructions about a dynamo. He knew who it was from the way he talked.

If that's so, and I've seen it only in later tellings, it was the first time that a human voice crossed an ocean by radio. And it was an **accident**, about maintenance.

Fessenden began to plan a proper test, with witnesses. He never got it. On **December 5, 1906**, a gale hit the west of Scotland, and the tower came down.

The magazine **Engineering** later published a review. The storm was only the occasion. The steel tubes had been joined by a subcontractor's man, and he'd done it badly. The reviewer wrote that the only wonder wasn't that the tower fell, but that it had stood as long as it did."""),
  ("The night that is on the record", """Sixteen days later, with half his company lying in a Scottish field, Fessenden held a demonstration.

On **Friday, December 21, 1906**, a party of guests came to Brant Rock. They included **Elihu Thomson**, one of the founders of General Electric's technology, and **Greenleaf Pickard**, who'd just patented a crystal detector. There were a couple of **Associated Press** reporters. What they heard was written up the next month in the __American Telephone Journal__, and it survives.

They heard **speech** sent by wireless between Brant Rock and Plymouth, a distance the reports put at ten to twelve miles. They heard a **phonograph** played into the transmitter. Nearly all the speech, and the music, was "distinctly intelligible." They heard the radio link tied into the ordinary **telephone network**, so that a person on a normal telephone could talk through the air. An engineer from AT&T later wrote that the system was "**admirably adapted to the transmission of news, music, etc.**"

Read that again, with its date. It describes broadcasting. A telephone man, looking at a telephone, noticed in passing that it would be a wonderful way to send everyone the news.

The microphone, by the way, was sitting **in the antenna wire**. There was no such thing yet as an amplifier. The entire power of the station went through a little box of carbon grains that the speaker was talking into. It got hot. If you spoke for long, the grains packed together and had to be tapped."""),
  ("The letter", """And three nights after that comes the most famous evening of his life, for which we have his word.

On **January 29, 1932**, Fessenden, now 65 and living in Bermuda with a bad heart, wrote to an old colleague, **Sam Kintner** of Westinghouse, who was gathering material on the early days. In it he describes a program on Christmas Eve, 1906. He gave a short speech to say what they were going to do. They played a phonograph record of Handel's **Largo**. Then came his violin solo, "O Holy Night," and he sang a verse, though he admitted the singing wasn't very good. Then a Bible text, **"Glory to God in the highest, and on earth peace to men of good will,"** and a wish for a merry Christmas. They promised to be back on New Year's Eve, and he says they were. The Christmas program was heard as far down as **Norfolk, Virginia**, he wrote, and the other as far as the **West Indies**.

There's a lovely loose thread. As the letter is usually transcribed, he says "O Holy Night" was by **Gounod.** The one we all know is by **Adolphe Adam**. Either his memory had slipped, or it was a different carol.

Fessenden died that **July**. Kintner put the account into print that same year. After that it was simply known. It went into the textbooks, the encyclopedias, a historical marker, and an engineering society's list of milestones, where it still stands as fact."""),
  ("The case against", """About twenty years ago, a few people who love radio went looking for the evidence, hoping, I think, to find it.

**Donna Halper**, a media historian, and **James O'Neal**, a broadcast engineer who wrote for __Radio World__, worked through it separately. Here's what they had to report.

**No newspaper.** The Associated Press had been in the room on December 21. Nobody told them about the 24th, before or after.

**No scientific paper.** Fessenden wrote long, combative articles, listing his firsts to defend his patents. In them he describes the December 21 test. He **doesn't mention** Christmas Eve. By one account he didn't claim the date until the late 1920s, when broadcasting had become a great industry and everyone wanted to have started it.

**No obituary.** Neither the __New York Times__ nor the AP brought it up when he died.

**And the log.** A wireless operator named **Hart** kept a careful record of what he heard, and it's now in the Smithsonian. He could receive Brant Rock. He wrote it down when he heard speech and music from there, and the first such entry is dated **March 20, 1907**. For Christmas Eve and New Year's Eve of 1906 there's nothing out of the ordinary.

That last one is hard to get around. A voice in the headphones, in 1906, would have been the strangest thing that had ever happened to a wireless operator. You'd write it down. You'd wake somebody up."""),
  ("The case for", """It isn't closed, and the defenders have points.

**Silence isn't proof.** The number of ships with a receiver that could pick up a voice was tiny. A coherer couldn't do it. You needed Fessenden's own detector, which the Navy had on some ships. Many logs from those years are gone. An operator who reported hearing a violin at sea might also have thought better of it.

**He could have done it.** The equipment was there and had been working three days before. Speech had apparently carried to Scotland once by accident. Nearly 500 miles down the coast to Norfolk, over salt water, on a winter's night, with a 420-foot antenna, isn't absurd.

**It fits the man.** He played the violin. He was sentimental about Christmas, and he had a staff that would have been glad of a party.

And there's a middle road. It may be that an old man, writing from memory in his last winter, took **two real things**, the demonstration of December 21 with its phonograph, and some evening's music in 1907, and folded them into the night they __ought__ to have happened. We all do it. Memory is a good storyteller and a poor clerk.

**My own judgment,** for what it's worth: the music was real, the machine was real, and **the date is probably wrong**. I'd put it as "unlikely," and not "disproved." If a logbook turns up in an attic with a violin in it, I'll be delighted to print the correction."""),
  ("What became of him", """The bankers never got their ocean telegraph. In **January 1911**, after years of quarrels, they put Fessenden out of the company that had been built around him. He sued, won, and lost on appeal. The company went bankrupt anyway, and its patents passed to Westinghouse and then to **RCA**, which used them to build the broadcasting business. Only in **March 1928** did RCA settle with him, for a large sum.

He hadn't been idle. After the __Titanic__ sank he built an underwater oscillator that could bounce sound off an **iceberg**, and in 1914 he showed that it worked, from the pitching deck of a small Coast Guard cutter. It's the ancestor of **sonar**.

And there was one more idea, from 1901 or so, so far ahead of its time that it sat in a drawer for a decade waiting for someone to invent the part it needed. He called it the **heterodyne.** It's in every radio, phone, radar and satellite receiver on Earth today. I take it apart in Shop Talk.

He bought a house by the sea in Bermuda. The inscription on his tomb there says:

> By his genius distant lands converse and men sail unafraid upon the deep.

Notice what it doesn't mention. Nobody who knew him thought to say anything about Christmas."""),
  ("The moral, if you need one", """The world remembers Reginald Fessenden for a night that may not have happened, and has mostly forgotten the years that did.

I understand why. The true story is about duty cycles, tooth counts and the resistance of thin iron. The legend has a violin in it. A legend is like a carrier wave: smooth and steady, easy to send a long way, and with nothing much on it until somebody adds a voice.

But try the true version once, tonight, if there's a radio in the house. Turn on an **AM** station, and find a gap between stations, where there's only a hiss. That hiss is the empty paper. Somebody had to insist, for six years, while everyone else was making better sparks, that what the world needed was a **hum so smooth that you couldn't hear it**.

Then turn the dial till there's a voice. __Is it snowing where you are?__ """),
 ],
 "sources": [
  "Confirmed by search today, via summaries: Radio World, 'Fessenden: World's First Broadcaster?', 'Fessenden: The Next Chapter', 'In Search of the Truth About Fessenden' (Donna Halper) and 'Dec. 21, 1906: A Very Significant Date in Radio'; thebdr.net, 'What Do We Really Know About Reginald Fessenden?'",
  "American Telephone Journal, Jan 26, 1907 (John Grant), reprinted at earlyradiohistory.us; the AT&T remark is quoted there",
  "ETHW (IEEE) milestone page, which gives the broadcast as fact; Belrose, radiocom.net, for the defense",
  "Maryland historical marker and IEEE Canada pages on Cobb Island; Engineering magazine's review of the tower failure, as quoted in later histories; collapse date is given as Dec 5 or 6",
  "Edison Tech Center, ETHW and Invention & Technology on the Alexanderson alternator; sources conflict on frequency, speed and when iron replaced wood",
  "From the standard accounts and memory, not checked today: Fessenden's early career, the Weather Bureau quarrel, Steinmetz's machine, details and wording of the 1932 letter (including Gounod), the 1914 iceberg test, the epitaph",
  "Alternator arithmetic is the staff's: 300 x 10,000 / 60 = 50,000; rim force at 20,000 rpm on a 1-foot disk is about 68,000 g, or some 4,300 pounds per ounce"]}

SECTION = {
 "name": "The Deep Dive", "writer": "Gus Torquemada",
 "intro": "Pull up a chair. This one has a steam engine, a falling tower, a wooden dynamo, and a question that historians haven't settled: what was in the air, 120 years ago tonight?",
 "stories": [STORY]}
