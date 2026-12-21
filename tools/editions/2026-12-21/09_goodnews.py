# Good News, Mon Dec 21, 2026. Search summaries of NASA, NBC/NPR, Merck/Moderna
# releases and oncology press.

SECTION = {
 "name": "Good News", "writer": "Penny Brightside",
 "intro": "Three real ones: a 49-year-old spacecraft fixed from about 16 billion miles away with help from 1981 paperwork, a new telescope's first light, and a cancer vaccine that works.",
 "stories": [
  {"id": "voyager", "label": "Confirmed · NASA Voyager blog via search summary",
   "headline": "Voyager 1 is talking again after 24 days of silence. Engineers fixed it from about one light-day away",
   "condensed": """**What happened:** on **November 14**, Voyager 1 stopped sending data while still sending its **carrier signal**, the bare radio tone that says "I'm alive." On **December 8**, after the team **reset the flight data subsystem**, the onboard computer that packages data for sending, and corrected misconfigured settings called **state vectors**, the spacecraft resumed sending **engineering data** about its health. NASA announced it on December 10.

**Not done yet:** **science data hasn't returned.** The team is keeping Voyager in a mode that doesn't send it while they confirm the spacecraft is healthy. Next, they'll command a full readout of the subsystem's memory to learn how the settings went wrong, which may take weeks.

**Why it's good news:** each command takes about **a day** to reach the spacecraft and the answer another day to come back. One outlet says the fix leaned on **records from 1981.** Launched in 1977, Voyager 1 is the most distant human-made object, and it keeps being rescued by people who weren't born when it was built, using notes left by people who were.""",
   "full": [
    ("Why a carrier signal without data is the good kind of bad", """A spacecraft radio does two jobs. It generates a steady carrier wave, and it modulates that carrier to carry bits. If the carrier vanishes, you may have lost the transmitter, the power or the pointing, and you're guessing. If the carrier is there but carries nothing useful, the radio and antenna are fine and the problem is upstream, in the computer that formats the data. That's a software or memory problem, and those can sometimes be fixed by uploading new instructions. That's what happened in 2024, when engineers moved code around a failed memory chip, and something similar seems to have worked again."""),
   ],
   "sources": ["NASA Science, Voyager blog, 'NASA's Voyager 1 Sending Data to Earth Again,' Dec 10, 2026, via search summary", "Space.com, Nature World News, Inquisitr, Dec 11, 2026, via search summaries"]},

  {"id": "roman", "label": "Confirmed · NASA/STScI, NPR, NBC via search summaries",
   "headline": "NASA's Roman Space Telescope shows its first pictures, including a billion-pixel Carina Nebula and 300 million stars at the galaxy's core",
   "condensed": """**What happened:** on **December 7**, NASA released the **first seven images** from the **Nancy Grace Roman Space Telescope.** Six came from its wide-field infrared camera and one, a sequence of the star **Beta Carinae**, from its **coronagraph**, an instrument that blocks a star's glare to see faint things beside it.

**The highlights:** a **billion-pixel** view of the **Carina Nebula**, a **mosaic of about 300 million stars** toward the Milky Way's core, and a deep field of the **Abell 3128** galaxy cluster. NASA said an **Orion Nebula mosaic took 10 hours**, where earlier telescopes would have needed **weeks.**

**Why it matters:** Roman's trick is width. It sees a patch of sky roughly a hundred times larger than Hubble's in one shot, so it can survey huge areas quickly. That's how it will hunt dark energy and count planets around other stars by the thousands. (Sources differ on whether these are "science images" or first-look images; full science operations are expected by early 2027.)

I couldn't download the images into this paper; they're NASA's and public domain, so they'll appear here once the network allows.""",
   "full": [],
   "sources": ["STScI, Roman First Images gallery, Dec 7, 2026, via search summary", "NPR, 'First images from NASA's Roman Space Telescope,' Dec 7, 2026, via search summary", "NBC News, Space.com, Astronomy, via search summaries"]},

  {"id": "vaccine", "label": "Confirmed (phase 3, presented at ESMO 2026) · Merck/Moderna releases, Targeted Oncology",
   "headline": "The year's quiet medical win: a personalized cancer vaccine cut melanoma's return by 42 percent, and this week it showed early promise in bladder cancer",
   "condensed": """**The result:** in the phase 3 **INTerpath-001** trial, patients whose high-risk melanoma had been surgically removed got either **Keytruda** alone or Keytruda plus **intismeran autogene**, a vaccine made for each patient from their own tumor's mutations. After a median of **24.6 months**, the vaccine combination cut the risk of **recurrence or death by 42 percent** (hazard ratio 0.58). At two years, **82.2 percent** of the vaccine group were recurrence-free, against **70.0 percent** with Keytruda alone. Overall survival data aren't mature yet. The companies plan to seek approval.

**This week:** on **December 17**, Merck and Moderna said the same vaccine showed **encouraging early signs** in **muscle-invasive bladder cancer**, in a phase 2 trial. They released **no data**, so that one is a claim, not a result.

**Why it's good news:** the melanoma trial is the first large, randomized proof that a vaccine built for one person's cancer can keep it from coming back. It used the same mRNA platform as the COVID vaccines. Each dose is manufactured for one patient in a matter of weeks, which is an engineering feat in its own right.""",
   "full": [],
   "sources": ["Merck and Moderna release via Business Wire (topline results, 2026) and ESMO 2026 presentation, via Targeted Oncology and Dermatology Times summaries", "CNBC and BNN Bloomberg on the bladder cancer trial, Dec 17, 2026, via search summaries", "Washington Post, Dec 18, 2026, via search summary"]},
 ]}
