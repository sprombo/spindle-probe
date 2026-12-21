# The Root Cellar, Mon Dec 21, 2026. Holiday food safety (USDA FSIS, FDA Food
# Code) and household weather radio (NWS NOAA Weather Radio, FCC Part 95).

def cooling_chart(w=800, h=300):
    """Two-stage cooling rule (FDA Food Code) as a band chart. Schematic."""
    left, right, top, bottom = 70, 30, 20, h - 50
    def x(hr): return left + (w - left - right) * hr / 6.0
    def y(f): return bottom - (bottom - top) * (f - 30) / 130.0
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="#ddd"/>' % (left, y(140), w - left - right, y(40) - y(140)))
    out.append('<text x="%d" y="%.1f" font-size="15" font-style="italic">danger zone, 40 to 140 F</text>' % (left + 8, y(140) + 20))
    for f in (41, 70, 135):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#777" stroke-dasharray="5,4"/>' % (left, y(f), w - right, y(f)))
        out.append('<text x="%d" y="%.1f" font-size="15" text-anchor="end">%d&#176;</text>' % (left - 8, y(f) + 5, f))
    out.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="4"/>' % (x(0), y(135), x(2), y(70), x(6), y(41)))
    out.append('<text x="%.1f" y="%.1f" font-size="15">135 to 70 within 2 h</text>' % (x(0.4), y(105)))
    out.append('<text x="%.1f" y="%.1f" font-size="15">then to 41 within 4 more</text>' % (x(2.6), y(62)))
    for hr in range(0, 7):
        out.append('<text x="%.1f" y="%d" font-size="14" text-anchor="middle">%d h</text>' % (x(hr), h - 22, hr))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Two pieces for the week of the year when the most people cook the most food for the most guests, and when storms can cut the power right in the middle of it.",
 "stories": [
  {"id": "food", "label": "Explainer · Food safety, from USDA and FDA guidance",
   "headline": "The holiday kitchen, by the numbers: thaw cold, cook to temperature, cool fast and shallow",
   "condensed": """**The rule that covers most of it:** bacteria grow fastest between **40 and 140 °F**, which USDA calls the **danger zone.** Perishable food shouldn't sit there more than **2 hours** total, or **1 hour** if it's above 90 °F around it.

**Thawing a turkey, three safe ways (USDA):**
- **In the fridge:** about **24 hours for every 4 to 5 pounds.** A 16-pounder needs three to four days, so if it's Christmas dinner, today or tomorrow is the day to move it.
- **In cold water:** about **30 minutes per pound**, bird in a leak-proof bag, **changing the water every 30 minutes.** Cook it right after.
- **In the microwave**, if it fits, then cook immediately.
Never on the counter: the outside sits in the danger zone for hours while the inside is still frozen.

**Cooking:** go by thermometer, not the clock or the pop-up. **Poultry 165 °F**, in the thickest part of the thigh and breast. Stuffing cooked inside the bird must also reach **165 °F.** Ground meats 160; roasts and chops 145 with a 3-minute rest.

**Leftovers:** in the fridge within **2 hours.** Use them within **3 to 4 days**, or freeze.""",
   "art": [(cooling_chart(), "The two-stage cooling rule restaurants follow under the FDA Food Code: from 135 °F to 70 within two hours, then to 41 within four more. The first stage is the urgent one. Staff drawing.")],
   "full": [
    ("Why big pots are dangerous, and the fix", """The most common way holiday food makes people sick isn't undercooking. It's **slow cooling.** A big pot of gravy, chili or stock holds its heat for hours, and its middle sits in the danger zone the whole time. Some bacteria, like *Clostridium perfringens*, are especially at home in exactly that situation: they survive cooking as spores, then wake up and multiply as the food cools slowly.

Restaurants follow a **two-stage rule** from the FDA Food Code: cool cooked food from **135 °F to 70 °F within 2 hours**, and then to **41 °F within 4 more.** The first stage matters most, because that's the range where growth is fastest.

At home, the method is the same: **divide and spread.**
- Pour soups and gravies into **shallow containers**, a couple of inches deep. USDA recommends shallow containers for exactly this reason.
- Carve the turkey off the bone before refrigerating. A whole bird cools slowly.
- For a big pot, stand it in a sink of ice water and stir. An ice-filled sealed bag or bottle stirred in the pot works too.
- Don't worry about putting warm food in the fridge. Modern fridges handle it. Leaving it out to "cool down first" is the old habit that causes the trouble."""),
    ("If the power goes out mid-feast", """We covered fridges and freezers in an outage on December 17: a closed fridge keeps food safe about **4 hours**, a full freezer about **48** (24 if half full), and a thermometer settles arguments.

For a holiday dinner already cooked: keep hot food **above 140 °F** (an oven that's off but closed holds heat for a while; a cooler packed with towels works as a hot box) or get it cold quickly. Outside in Sparks this week is a fine refrigerator, **if** it's below 40 °F, out of the sun and away from animals, and the containers are sealed. Check with a thermometer; a sunny porch at noon can be much warmer than the air.

**When in doubt, throw it out.** That's USDA's line, and it's right. No leftover is worth a night in the ER."""),
   ],
   "sources": ["USDA Food Safety and Inspection Service: 'Danger Zone,' 'Let's Talk Turkey,' 'Leftovers and Food Safety,' safe minimum internal temperatures", "FDA Food Code (2022), section 3-501.14, cooling", "Staff summary; nothing here replaces the agencies' own guidance"]},

  {"id": "radio", "label": "Explainer · Emergency communications, from NWS and FCC rules",
   "headline": "The radio that wakes you for a warning, and the walkie-talkies that work when the phones don't",
   "condensed": """**NOAA Weather Radio:** the Weather Service runs a nationwide network of transmitters broadcasting forecasts and warnings around the clock, on **seven frequencies between 162.400 and 162.550 MHz.** A weather radio with **SAME** (Specific Area Message Encoding) can be programmed with your county's code, so it **stays silent until a warning for your area** and then sounds an alarm. It runs on batteries when the power's out and needs no internet or cell service.

**What to buy:** a radio labeled with **SAME** and the **Public Alert** logo, which marks receivers built to a standard. Many have a hand crank or solar panel too. Program the county code (Washoe's is on the Weather Service's NWR county coverage list) and test it the next time the station runs its weekly test.

**Family radios:** **FRS** walkie-talkies (the blister-pack kind) need **no license**, have **22 channels**, and reach from a few hundred yards to a couple of miles depending on terrain. **GMRS** radios are more powerful and can use repeaters, but need an **FCC license**, which covers your immediate family; the fee is **$35 for ten years.** In an outage, when cell towers' batteries run down, a pair of these keeps a household in touch across a neighborhood.""",
   "full": [
    ("Why the alarm matters more than the radio", """Many of the warnings that matter most come at night. Tornadoes, flash floods and, in our part of the world, wildfire evacuations don't wait for the morning news. Phones send Wireless Emergency Alerts, and those are good, but they depend on towers that need power and on phones that may be silenced or off. A SAME radio is the only device in most homes that is designed to **wake you** for a warning that covers **only your county**, with nothing else involved but a transmitter and a battery.

The Reno area is covered by NOAA Weather Radio; the NWS station list gives the local transmitter's frequency and the county codes it covers. I'd rather you look that up on the radio's instruction sheet or the NWS page than take a frequency from me without the network to check it."""),
    ("FRS, GMRS and the rest, in one table", """**FRS (Family Radio Service):** license-free, 22 channels, low power limits set by the FCC, fixed antennas. Good for a house, a campsite, a block.

**GMRS (General Mobile Radio Service):** shares frequencies with FRS but allows much more power, removable antennas and repeaters. License required (no test), one license covers the family. Good for a neighborhood or a valley, more with a repeater.

**Ham radio (amateur):** needs an exam, gives you far more range and options, and has a strong local emergency-communications community in most counties, including Washoe. Worth it if you like the technical side, which I suspect some readers do.

**CB:** license-free, 40 channels, older tech, still common with truckers. Range varies wildly with conditions."""),
   ],
   "sources": ["National Weather Service, NOAA Weather Radio All Hazards: frequencies, SAME, station and county listings", "FCC, 47 CFR Part 95 (FRS, GMRS, CB) and GMRS licensing ($35, 10-year term)", "Staff summary"]},
  {"id": "tree", "label": "Explainer · Fire safety, from NFPA and USFA guidance",
   "headline": "A dry Christmas tree burns like a torch. Water it every day, and keep it three feet from heat",
   "condensed": """**Why it matters:** a fresh, well-watered tree is hard to light. A dry one, a few weeks old and forgotten, can be fully involved in flames in well under a minute; fire-safety groups' test videos show it, and they're worth watching once. Tree fires aren't common, but when they happen they're much more likely to be deadly than the average home fire, because they grow so fast.

**The basics (NFPA and the US Fire Administration):**
- **Water every day.** A cut tree can drink a lot in its first days. If the water drops below the cut, the trunk seals over with sap and stops drinking. A fresh cut of a half inch or so before you set it up helps.
- **Keep it at least three feet** from any heat source: fireplaces, space heaters, radiators, candles, heat vents, lights that run hot.
- **Check the lights.** Throw out strings with frayed wires, cracked sockets or loose connections. Use lights listed by a testing lab, and indoor lights indoors. LED strings run much cooler than old incandescent ones.
- **Turn the lights off** when you go to bed or leave the house.
- **Don't block exits.** Put the tree where it can't fall across a doorway.
- **Get rid of it** once it's dry, after the holidays or sooner. A dry tree in the garage or against the house is still a fire hazard. Check the City of Sparks or your hauler for tree recycling.

**The test for dryness:** run your hand along a branch. Needles that fall off easily, or snap rather than bend, mean it's time.""",
   "full": [
    ("Why dry wood behaves so differently", """Wood's moisture is a heat sink. Before a living branch can burn, the flame has to boil off the water in it, which soaks up a great deal of energy. A well-watered tree's needles hold a lot of water, and it takes sustained heat to dry them enough to ignite. As a cut tree dries in a warm house, that buffer disappears. Thin needles have a huge surface area for their mass, so once they're dry they ignite almost at once and burn with enough heat to dry and light the branches above. That chain is why a dry tree goes up from the bottom to the ceiling so fast, and why the fix is so simple: keep the water up."""),
   ],
   "sources": ["National Fire Protection Association, Christmas tree safety tips", "US Fire Administration, holiday fire safety", "Staff explainer"]},
 ]}
