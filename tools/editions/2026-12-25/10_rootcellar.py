# The Root Cellar, Fri Dec 25, 2026: haybox cooking; burns.

def haybox(w=820, h=290):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    out.append('<rect x="60" y="30" width="330" height="230" fill="#e2e2e2" stroke="#000" stroke-width="4"/>')
    import random
    random.seed(8)
    for _ in range(150):
        x, y = random.randint(70, 372), random.randint(40, 248)
        if 145 < x < 305 and 85 < y < 215:
            continue
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#777" stroke-width="1.5"/>' % (x, y, x + random.randint(-12, 12), y + random.randint(-7, 7)))
    out.append('<rect x="155" y="100" width="140" height="110" fill="#fff" stroke="#000" stroke-width="4"/><rect x="147" y="90" width="156" height="12" fill="#000"/>')
    out.append('<text x="225" y="150" font-size="18" text-anchor="middle">beans,</text><text x="225" y="174" font-size="18" text-anchor="middle">nearly full</text>')
    for i, t in enumerate(("Cooler, box or laundry basket", "4 inches or more of dry blanket,", "towel or hay on every side,", "underneath too", "Tight lid. No flame. No fan.", "Nobody lifting it to look")):
        out.append('<text x="430" y="%d" font-size="20">%s</text>' % (62 + i * 36, t))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Root Cellar", "writer": "Juniper Hardtack",
 "intro": "Two kitchen skills for a day when everybody's in the kitchen. One saves fuel and the other saves skin.",
 "stories": [
  {"id": "haybox", "label": "Fundamentals · Cooking with little fuel",
   "headline": "Boil it, wrap it, walk away: the pot that cooks itself",
   "condensed": """**The idea:** a simmering pot doesn't need heat to cook. It needs to **stay hot**. Nearly all the fuel you burn during a two-hour simmer just replaces what's leaking out of the pot. Stop the leak and you can turn off the stove.

**How:** bring the pot to a **full, rolling boil** and hold it there. Put the lid on. Bury the whole thing in at least **four inches** of dry blankets, towels or hay, in a picnic cooler or a box. Leave it shut for hours. This is a **haybox**, or a "fireless cooker," and it's more than a century old.

**What it saves:** controlled tests put it at **22 to 48 percent** of the fuel for a meal. Enthusiasts claim up to 80. The longer a dish normally cooks, the more you save.

**The two safety rules:**
- **Boil dry red kidney beans hard for at least 10 minutes first**, and 30 is better. They hold a natural poison that a gentle simmer won't destroy.
- When you open it, it should still be **above 140 F**. Check with a thermometer. If you can't, or if it's been more than about **four to six hours**, bring it back to a boil before anyone eats.

**Why it's here:** when the power's out, one small camp-stove canister can cook for days instead of meals.""",
   "art": [(haybox(), "The entire machine. Staff drawing.")],
   "full": [
    ("Where the heat goes", """Let's run the numbers on six quarts of soup. Getting it from cold tap water to a boil takes about **1,800 BTU** into the food. A camp stove wastes more than half of what it burns, so call it **4,500** out of the canister. Holding it at a simmer for two hours takes perhaps another **4,000**. A one-pound propane canister holds about **21,600**. So that's two and a half pots a canister on the stove, and nearly five with a box. (Staff arithmetic, with an assumed stove efficiency of 40 percent and a low simmer.)

Now the pot in its blankets. Four inches of dry wool or fiber leaks so slowly that on paper six quarts would lose only about **15 degrees** in six hours. Real blankets have gaps and a real lid leaks steam, so I'd plan on losing two or three times that. Even so you're near **165**, and you've spent nothing.

Why does a **full** pot matter? Heat is stored in the volume and lost through the surface. A big full pot has plenty of the first for each bit of the second. A cup of rice at the bottom of a stockpot has hardly any, and it'll be lukewarm by noon. At least **three-quarters full**, or use a smaller pot."""),
    ("What works and what doesn't", """**Good:** dried beans (soaked overnight), lentils, split peas, whole grains, stews, stock, tough cuts of meat cut small, rice.

**Poor:** anything that should be crisp, anything that needs to boil down, or a thin layer of anything.

**Up here** at 4,400 feet water boils at about **204 F** and not 212. Everything starts eight degrees lower, so beans take longer. Give them a longer boil on the stove at the start, and be patient.

**Meat:** cut it in small pieces and boil it properly before it goes in the box, so that it's cooked through when you put on the lid and only getting **tender** after. The box isn't a place for a cold roast to warm up slowly. That's an incubator.

**Moisture ruins it.** Wet insulation is no insulation. Put a towel round the pot to catch the steam, and change it.

**Never** build a box round a burner that's still lit. It has to be off, and the pot's bottom has to be wiped of any embers if you cooked on a fire."""),
    ("Try it before you need it", """Do a pot of lentils this weekend, when nothing depends on it. Boil ten minutes, wrap, two hours. Take the temperature when you open it and write it on the lid with a wax pencil: **start, finish, hours.** After three or four of those you'll know what your own box does, which no table can tell you.

It has a pleasant side effect. You put supper on at noon and go out, and there's nothing on in the house. No timer, no flame and nothing to stir. My grandmother would've called that the fuel saving."""),
   ],
   "sources": ["Wikipedia on hayboxes and thermal cooking (22-48 percent in controlled tests), Solar Cooking wiki, Low Impact, Aprovecho newsletter, via search summaries; the guidance differs on hours, and I've used the cautious end", "Kidney beans and the 140 F line: standard US food-safety guidance (staff, not re-checked today)", "Heat arithmetic: staff estimates with stated assumptions"]},

  {"id": "burns", "label": "Fundamentals · First aid",
   "headline": "Burned? Twenty minutes under cool running water. It's longer than you think, and it works better than anything in the cupboard",
   "condensed": """**Do this:**
- Get away from the heat. Get **rings, watches and tight clothes** off before it swells. If cloth is **stuck** to the skin, leave it.
- Put the burn under **cool running tap water for 20 minutes.** By the clock.
- It still helps if you start **up to three hours** later.
- Then cover it loosely with **plastic kitchen wrap** or a clean dressing. Lay it on. Don't wind it round tightly.

**Don't:** no ice, no butter, no toothpaste, no oil. Don't pop the blisters.

**The evidence:** in a study of **2,495 burned children**, those who got the full twenty minutes had about **40 percent lower odds** of needing a **skin graft**. It's an observational study and not a trial, but others agree with it.

**Go to an emergency room for:** a burn on the **face, hands, feet, groin or over a joint**; one that's **bigger than the person's own palm**; skin that's **white, brown or leathery**; any burn from **electricity or chemicals**; smoke breathed in; or a burned baby or elderly person. For a big burn call **911** first. Keep cooling, and keep the rest of the body **warm.**""",
   "full": [
    ("Why twenty minutes and not two", """A burn doesn't end when you pull your hand away. The heat that's gone into the skin keeps soaking deeper, just as a roast goes on cooking on the counter. Cool water pulls that heat back out the way it came.

But skin is thin. Heat crosses a couple of millimeters of it in under a **minute**, and half a centimeter in a few. (Staff estimate from the usual figures.) If cooling were the whole story you'd be done in five. The studies say **twenty** does better, so something else is going on. The likely answer is that the cool water also quiets what the body does **next**. Damaged tissue sends out chemical alarms, the small vessels leak and then clog, and a ring of skin that was merely hurt dies over the following hours. Cooling seems to calm that down and save the ring. It would explain why it's worth doing even two hours late.

**Ice** is wrong for the same reason that cool water's right. It shuts the small vessels hard, just when that borderline skin most needs blood, and it can freeze what the stove didn't.

**Butter** and the rest hold heat in, and somebody at the hospital will have to scrub it off."""),
    ("If the water's off", """You don't need a tap, only water that keeps moving or keeps being changed. A clean jug poured slowly, caught in a basin and poured again, will do for a small burn. So will wet cloths, changed every minute or two, though they aren't as good, as a wet cloth soon warms to the skin's own temperature and stops working.

That's one more use for the stored water we talked about last week. A garden-watering can holds about two gallons and has a good gentle rose on it. Keep it full.

For a **small child** with a large burn, watch for shivering. Children chill quickly. Cool the burn, wrap the child."""),
   ],
   "sources": ["Griffin and colleagues, Annals of Emergency Medicine, 2020 (2,495 children; odds ratio for grafting 0.6), and a 2022 systematic review, via search summaries", "American College of Emergency Physicians press release, Jan 30, 2020, via search summary", "When to seek care: standard first-aid guidance (staff). This is general information and doesn't replace a clinician"]},
 ]}
