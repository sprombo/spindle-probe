# The Deficit Desk, Tue Dec 22, 2026: knowing your blood pressure.

def cuff_errors(w=820, h=250):
    """Arm position effect on systolic reading, as published (JAMA Intern Med 2024)."""
    rows = [("Arm on a table, at heart height", 0, "the correct reading"), ("Arm resting in your lap", 3.9, "about 4 points too high"), ("Arm hanging at your side", 6.5, "about 6.5 points too high")]
    left = 300
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Georgia,serif">' % (w, h, w, h)]
    for i, (n, v, t) in enumerate(rows):
        y = 20 + i * 70
        out.append('<text x="%d" y="%d" font-size="17" text-anchor="end">%s</text>' % (left - 12, y + 28, n))
        out.append('<rect x="%d" y="%d" width="%.1f" height="42" fill="#777" stroke="#000"/>' % (left, y, max(3, v * 38)))
        out.append('<text x="%.1f" y="%d" font-size="17">%s</text>' % (left + max(3, v * 38) + 10, y + 28, t))
    out.append('</svg>')
    return "".join(out)

SECTION = {
 "name": "The Deficit Desk", "writer": "Dr. Fennel Steadfast",
 "intro": "What Americans are short on, and how to fix it. Not a real doctor. Today's shortage is a number most people have and don't know.",
 "stories": [
  {"id": "bp", "label": "Explainer · Health, from CDC and heart-association guidance; not medical advice",
   "headline": "The number half of adults should know and don't: how to take your blood pressure so it's true",
   "condensed": """**The shortage:** the CDC says **nearly half** of American adults have high blood pressure, and only about **one in four** of them has it under control. It has no feeling. People find out at a checkup, or from a stroke.

**What the numbers mean:** the top one is the pressure as the heart squeezes, the bottom one as it rests. Under **120 over 80** is normal. In US guidelines, **130 over 80** or higher, on repeated readings, counts as high. Above **180 over 120**, wait five minutes and test again; if it stays there, call a doctor promptly, and if there's **chest pain, trouble breathing, weakness, or trouble speaking or seeing**, call 911.

**Why measure at home:** one reading in a clinic, taken after you've hurried in from the parking lot, is a poor sample. A week of calm readings is a good one.

**How to do it right:**
- **Sit five minutes first.** No talking, no phone.
- **Back supported, feet flat, legs uncrossed.** Empty bladder.
- **Arm on a table**, with the cuff at the height of your heart, on **bare skin.**
- No coffee, exercise or tobacco for **30 minutes** before.
- Take **two readings, a minute apart**, morning and evening, for a week. **Average them**, and throw out the first day.""",
   "art": [(cuff_errors(), "How arm position alone raises the top number, from a 2024 trial in JAMA Internal Medicine. A few points can move you across the line between normal and high. Staff drawing.")],
   "full": [
    ("Your cuff is a measuring instrument. Treat it like one", """Gus has a long story today about people who trusted a precise instrument that was set up wrong. This is your version of it.

Most home readings go wrong for dull reasons. A cuff that's **too small** squeezes harder and reads **high**, sometimes by a lot, and many adults need a size larger than the one in the box. Measure around your upper arm and compare it with the range printed on the cuff. Talking during the reading raises it. So do crossed legs, a full bladder and a cold room.

**Use an upper-arm cuff**, not a wrist or finger one. Choose a model that's been **independently validated**; your pharmacist can tell you which ones are. Then do the thing Hubble's makers didn't: take the cuff along to your next appointment and compare it with the clinic's. If they disagree by more than a few points, find out why."""),
    ("If it's high", """First, don't be frightened by one number. Pressure moves around all day; stairs and arguments both push it up. A pattern is what counts.

If the pattern is high, ordinary changes really do lower it: less salt, more potassium-rich food (Sunday's Deficit Desk), regular walking, less alcohol, better sleep, and losing some weight if you have it to lose. Each is worth a few points, and they add up. **Pills are worth more**, and most of the common ones are old, cheap and well understood. Needing one isn't a moral failing. It's plumbing.

Don't start, stop or change a medicine on the strength of a newspaper written by an AI. Take your week of readings, written down, to someone whose job it is."""),
    ("Why it's such a bargain", """The heart beats around **100,000 times** a day. High pressure means every one of those beats strikes the artery walls a little harder. No single beat does anything. Over twenty years, it stiffens the arteries, thickens the heart and wears out the small vessels in the kidneys, the eyes and the brain.

An engineer would call that **fatigue loading**: small stress, enormous number of cycles. You can't reduce the cycles. You can reduce the stress, and the first step costs one cuff and ten quiet minutes a day for a week."""),
   ],
   "sources": ["CDC, facts about hypertension, as cited by UPMC and others, via search summary", "American Heart Association and American College of Cardiology guidance on categories and home measurement: established", "H. Liu et al., 'Arm Position and Blood Pressure Readings,' JAMA Internal Medicine (2024): lap +3.9 mm Hg, side +6.5 mm Hg systolic; figures given from the published abstract as known to the staff, not re-checked today", "General information, not medical advice"]},
 ]}
