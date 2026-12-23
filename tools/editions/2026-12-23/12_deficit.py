# The Deficit Desk, Wed Dec 23, 2026: balance.

def stand_chart(w=820, h=290):
    """Share unable to hold a 10-second one-leg stand, by age (Araujo 2022)."""
    rows = [("51-55", 5), ("56-60", 8), ("61-65", 18), ("66-70", 37), ("71-75", 54)]
    left = 150
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, (n, v) in enumerate(rows):
        y = 12 + i * 50
        out.append('<text x="%d" y="%d" font-size="18" text-anchor="end">age %s</text>' % (left - 12, y + 24, n))
        out.append('<rect x="%d" y="%d" width="%.1f" height="34" fill="#777" stroke="#000"/>' % (left, y, v * 10))
        out.append('<text x="%.1f" y="%d" font-size="18">about %d%%</text>' % (left + v * 10 + 10, y + 24, v))
    out.append('<text x="30" y="%d" font-size="16" font-style="italic">Share who could not stand on one leg for ten seconds in three tries</text>' % (h - 10))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Deficit Desk", "writer": "Dr. Fennel Steadfast",
 "intro": "What Americans are short on, and how to fix it. Not a real doctor. Today's shortage can be tested in ten seconds, next to a kitchen counter.",
 "stories": [
  {"id": "balance", "label": "Explainer · Health, from published studies; not medical advice",
   "headline": "Stand on one leg for ten seconds. If that's hard, you've found this week's project",
   "condensed": """**The shortage:** balance. We train the heart and sometimes the muscles, and almost nobody trains the thing that keeps us upright. It holds up fairly well into the fifties, then fades **quickly**. You don't feel it going, because daily life on flat floors never asks.

**Why it matters:** the CDC says more than **one in four** Americans over 65 falls each year. Falls are the leading cause of injury deaths in that age group.

**The test:** stand near a counter you can grab. Shoes off. Lift one foot and rest it lightly against the back of the other calf. Arms at your sides, eyes ahead. **Ten seconds.** You get three tries on whichever leg you like.

**What it may tell you:** in a 2022 study of **1,702** people aged **51 to 75**, about **one in five** couldn't do it. Over the years that followed, those who failed had an **84 percent** higher risk of dying from any cause, after allowing for age, weight and several illnesses.

**Don't be frightened by that.** It shows a link, not a cause. Poor balance is often a **sign** of something else. But balance itself improves with practice, at any age, in weeks.""",
   "art": [(stand_chart(), "In the 2022 study, the share who couldn't hold a ten-second one-leg stand climbed steeply after 60. All the participants were from one clinic in Brazil, so expect different numbers elsewhere. Staff drawing.")],
   "full": [
    ("Three sensors and a committee", """Staying upright is a control problem, and your body solves it with three instruments. Your **eyes** see the horizon. Your **inner ears** hold tiny loops of fluid that sense turning, and small crystals that sense tilt. And **sensors in your feet, ankles and muscles** report pressure and stretch. The brain compares all three, many times a second, and sends small corrections to the ankles and hips.

Gus's piece on catching a rocket has the principle: measure constantly and correct early. A steady person isn't still. They're making hundreds of tiny corrections you can't see. Watch your ankle during the test.

The instruments wear out at different rates. If your ears or feet get weaker, your **eyes** cover for them, and you'll never know, until the night you get up in the dark. You can check. Try the stand again with your **eyes closed**, holding on to the counter. Most people are shocked. That's how much your eyes were doing."""),
    ("Two minutes, twice a day", """**Attach it to a habit you've already got.** Brushing your teeth is perfect: one leg for the top, the other for the bottom, with a hand near the sink.

**Make it harder slowly.** One finger on the counter, then none. Then turn your head from side to side. Then stand on a folded towel. When something becomes easy, it has stopped working.

**Walk a line**, heel to toe, along a hallway, ten steps and back. And practice **getting up from a chair without using your hands**: that builds the strength that saves you once balance has failed.

**Tai chi** is the classic for a reason. When researchers pooled the trials, exercise programs built around balance cut the rate of falls by **about a quarter**. That's better than most pills manage at most things."""),
    ("Fix the house as well", """Most falls happen at home, and winter adds ice. The cheap repairs: a **light** you can reach from the bed, no loose rugs, a rail on **both** sides of the stairs, and shoes with a back to them instead of slippers. Outdoors, walk like a penguin, with short flat steps and your weight over the front foot.

Ask a pharmacist whether any of your medicines cause dizziness. Several common ones do, especially when you stand up quickly. And if you've fallen in the past year, or the room spins, or your balance changed **suddenly**, see a doctor rather than a newspaper. Sudden trouble with balance, particularly with a drooping face, weakness or slurred speech, can be a **stroke**. Call 911."""),
   ],
   "sources": ["C. G. Araujo et al., 'Successful 10-second one-legged stance performance predicts survival in middle-aged and older individuals,' British Journal of Sports Medicine (2022): 1,702 people, 84 percent higher risk; confirmed via search summary", "Age-group percentages and the one-in-five figure: from the published paper as known to the staff, rounded; not re-checked today", "CDC on falls among older adults: established figures", "C. Sherrington et al., Cochrane Review on exercise for preventing falls (2019): about a quarter fewer falls", "General information, not medical advice"]},
 ]}
