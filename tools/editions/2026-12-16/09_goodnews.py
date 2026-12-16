# Good News, Wed Dec 16, 2026.

SECTION = {
 "name": "Good News", "writer": "Penny Brightside",
 "intro": "Two today, both with fine print, because real good news usually has some. One is a blood test that looks for dozens of cancers at once. The other is two spacecraft that rode seven years to Mercury stacked together, and have just let go of each other.",
 "stories": [
  {"id": "galleri", "label": "Confirmed · FDA announcement",
   "headline": "The FDA approves the first blood test that screens for many cancers at once",
   "condensed": """On Tuesday the FDA approved **Galleri**, made by the California company **Grail**, as the first multi-cancer detection blood test, for adults **50 and older** who aren't already being checked for suspected cancer. It went through premarket approval, the agency's strictest pathway for medical devices. Grail says the test can pick up a signal from **about 100 cancer types and subtypes**.

By Grail's numbers, it detected **50 percent of stage I and 80 percent of stage II cancers**; the FDA said sensitivity varies by cancer type and rises with stage. An FDA advisory panel voted in favor in September. Grail also cut the self-pay price from **$949 to $799**. Medicare coverage of FDA-approved multi-cancer tests starts **January 1, 2029**, under a spending law signed in February.

**The fine print**, from the FDA itself: a negative result doesn't mean you're cancer-free, and it isn't yet known whether the test reduces cancer deaths.""",
   "full": [
    ("How a blood test finds a tumor", """Cells that die release fragments of their DNA into the bloodstream: cell-free DNA. A small share of it, in someone with cancer, comes from the tumor. Galleri doesn't look for specific mutations. It reads **methylation**, the pattern of small chemical tags on DNA that controls which genes are switched on. Every tissue has its own methylation signature, and cancers have characteristic, abnormal ones. A machine-learning classifier trained on thousands of samples looks at the pattern and answers two questions: is there a cancer signal, and if so, where in the body is it most likely coming from.

That second answer matters. Most of the cancers it looks for, like pancreatic, ovarian, liver and esophageal, have no routine screening test at all. They're often found late, when they cause symptoms, which is why they kill so many people."""),
    ("Why the experts are cautious", """Two numbers decide whether a screening test helps. Sensitivity is how many cancers it catches. The positive predictive value is how often a positive result turns out to be real cancer. A test that flags a lot of healthy people sends them into scans and biopsies that cost money and carry their own risks.

The bigger question is the one every screening test faces: does finding cancer earlier actually make people live longer? It can seem obvious, but it isn't. Some cancers found early would never have caused harm; others are deadly no matter when they're found. Coverage this week said Grail's large trial had mixed results on its main goal, though the company says it saw fewer stage 4 cancers among screened people, which is the result you'd hope for. Approval means the test does what it claims. Whether it saves lives will take years of follow-up to know.

The practical advice from the doctors quoted this week: it's an addition to the usual screenings, colonoscopy, mammograms and the rest, not a replacement."""),
   ],
   "sources": ["FDA press announcement, 'First FDA Approval for Multi-Cancer Detection Blood Test for Adults Aged 50 and Older,' Dec 15, 2026, via search summary", "STAT, Fierce Biotech, The Hill, Scientific American, NBC News and Quartz, Dec 15, 2026, via search summaries"]},

  {"id": "bepi", "label": "Confirmed · ESA, JAXA",
   "headline": "Seven years stacked together, then a clean goodbye: Europe and Japan now have two spacecraft circling Mercury",
   "condensed": """**BepiColombo**, a joint mission of the European Space Agency and Japan's space agency JAXA, launched in 2018 as a stack: Europe's **Mercury Planetary Orbiter (MPO)** and Japan's **Mio** magnetosphere orbiter, carried by a solar-electric transfer module. After arriving at Mercury, the two orbiters **separated at 23:47 Central European Time on December 9**, about **8,847 kilometers** above the surface. It's the first time two spacecraft have orbited Mercury at once.

The confirmation came in steps: first a shift in the radio signal's Doppler frequency suggesting the release, then Mio's first signal at Japan's Usuda station, then MPO calling home after a planned reboot. Both are healthy.

**Today**, December 16, MPO is scheduled to eject Mio's sunshield, and then spend about three months steering itself down to its own science orbit, which it should reach in March 2027.""",
   "full": [
    ("Why Mercury is so hard to reach", """Mercury is the closest planet to the Sun, which makes it, counterintuitively, one of the hardest to get to. A spacecraft falling toward the Sun picks up speed the whole way, and to enter orbit around a small planet it has to shed most of it. That's a huge velocity change for rocket engines. BepiColombo's solution was patience: an ion engine, pushing gently for months at a time, and **nine planetary flybys** (one of Earth, two of Venus, six of Mercury) to bleed off speed with gravity instead of fuel. That is why the trip took seven years.

Then there's the heat. At Mercury, sunlight is up to about ten times as intense as at Earth. The MPO's radiator has to dump heat while facing away from the Sun and the planet's hot dayside, and Mio spins slowly, like a rotisserie, to spread the heat around. Mio's sunshield, the one MPO lets go of today, protected it during the cruise while it was stuck in the shadow of the stack."""),
    ("Why two spacecraft instead of one", """Mercury has a magnetic field, a surprise when Mariner 10 found it in 1974, because a planet that small was expected to have frozen solid inside long ago. The field interacts violently with the solar wind. To understand a magnetic field you want to measure it in two places at once, the way you'd use two microphones to locate a sound. MPO will map the surface and interior from a low polar orbit. Mio, in a long elliptical orbit, will measure the magnetic field and charged particles. Together they can tell changes in space from changes in time, which one spacecraft alone can't."""),
   ],
   "watch": "Confirmation of the sunshield ejection, and MPO's first science-orbit images in 2027.",
   "sources": ["ESA, 'Arrival: BepiColombo becomes first two-spacecraft mission at Mercury' and 'Latest updates,' Dec 2026, via search summaries", "DLR and Eos coverage, Dec 2026, via search summaries", "Nature World News, Dec 11, 2026, via search summary", "NASA history of Mariner 10"]},
 ]}
