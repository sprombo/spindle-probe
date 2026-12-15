SUNCHART = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 300" width="780" height="300" font-family="Georgia,serif">
<rect width="780" height="300" fill="#fff"/>
<text x="390" y="28" font-size="18" text-anchor="middle" font-weight="bold">Why December sun can't make much vitamin D</text>
<line x1="60" y1="240" x2="740" y2="240" stroke="#000" stroke-width="3"/>
<text x="400" y="270" font-size="15" text-anchor="middle">ground</text>
<circle cx="150" cy="70" r="24" fill="#fff" stroke="#000" stroke-width="3"/><text x="150" y="112" font-size="15" text-anchor="middle">June noon</text>
<line x1="150" y1="96" x2="250" y2="238" stroke="#000" stroke-width="3"/><text x="215" y="150" font-size="14">short path</text>
<circle cx="700" cy="190" r="24" fill="#fff" stroke="#000" stroke-width="3"/><text x="700" y="160" font-size="15" text-anchor="middle">December noon</text>
<line x1="676" y1="196" x2="430" y2="238" stroke="#000" stroke-width="3" stroke-dasharray="7 5"/><text x="560" y="232" font-size="14">long, slanting path</text>
<rect x="60" y="50" width="680" height="0" fill="none"/>
<text x="390" y="292" font-size="14" text-anchor="middle" font-style="italic">The lower the sun, the more atmosphere its light crosses, and the more ozone absorbs the UVB that skin needs.</text>
</svg>"""

SECTION = {
 "name": "The Deficit Desk", "writer": "Dr. Fennel Steadfast",
 "intro": "One thing modern Americans run short of, and what to do about it. I am not a doctor; I read the doctors' studies and the government fact sheets.",
 "stories": [
  {"id": "vitd", "label": "Explainer · Health · Not medical advice",
   "headline": "The vitamin you can't get from the December sun, even in sunny Sparks",
   "condensed": """Your skin makes vitamin D when ultraviolet-B light hits it. In winter, at Sparks's latitude (about 39.5 degrees north), the sun is so low that very little UVB reaches the ground, even on a perfectly clear day. A classic 1988 study found that in Boston, about 42 degrees north, skin made essentially no vitamin D from sunlight from November through February.

So for a few months a year, most Americans north of roughly the latitude of Los Angeles rely on food and stored reserves. Vitamin D matters for bones and muscles, and low levels are common.

**What to do:** eat the few foods that have it (fatty fish such as salmon, sardines and trout; eggs; fortified milk and cereals), and if you're curious, ask a doctor for a blood test at your next checkup. The NIH's recommended intake for adults up to age 70 is **600 IU (15 micrograms) a day**, and **800 IU** over 70.""",
   "art": [(SUNCHART, "Why the winter sun's angle matters. Drawn by the staff; not to scale.")],
   "full": [
    ("The physics, briefly", """Ultraviolet-B light, wavelengths roughly 280 to 315 nanometers, converts a cholesterol-related molecule in your skin into previtamin D, which your body then turns into vitamin D. Ozone in the stratosphere absorbs UVB strongly. When the sun is high, its light takes a short path through the atmosphere and enough UVB gets through. When it's low, the path is long and slanting, and most of the UVB is absorbed before it reaches you.

At noon on the winter solstice in Sparks, the sun is only about 27 degrees above the horizon. In June it's about 74. That difference in angle is the whole story. Clear desert air helps a little; it doesn't help enough."""),
    ("The study", """In 1988, Ann Webb, Lorraine Kline and Michael Holick exposed samples of the skin's precursor molecule to sunlight in Boston and in Edmonton, Canada, through the year. In Boston, no previtamin D was made from November through February. In Edmonton, about 52 degrees north, the "vitamin D winter" ran from October through March. Later work has refined the details with better instruments, but the basic finding has held: above about 35 to 37 degrees of latitude, winter sunlight makes little or no vitamin D. Sparks is above that line; St. Louis and Woodstock are farther north still."""),
    ("What the evidence does and doesn't say", """Vitamin D is essential for absorbing calcium and building bone. Severe deficiency causes rickets in children and bone softening in adults, and that's not in dispute. Beyond bones, the evidence is much more mixed than the supplement aisle suggests. Large randomized trials of vitamin D supplements in people who weren't deficient, including the big US VITAL trial, didn't find that extra vitamin D prevented heart disease or cancer in the general population. The honest summary is: avoid being deficient; don't expect a supplement to work miracles if you're not.

Too much is possible too. The NIH sets an upper limit of 4,000 IU a day for adults; very high doses over time can raise blood calcium to harmful levels. More is not better."""),
    ("A December plan", """Eat salmon or sardines once or twice a week, which is good for other reasons as well. Get outside in daylight anyway: winter sun won't make vitamin D, but morning light helps set your body clock, and a walk is a walk. If you're over 50, rarely eat fish, have darker skin (which needs more UVB to make the same amount), or spend most daylight hours indoors, ask your doctor at your next visit whether a blood test or a modest supplement makes sense for you."""),
   ],
   "sources": ["NIH Office of Dietary Supplements, Vitamin D fact sheet for health professionals (public domain)", "Webb AR, Kline L, Holick MF, 'Influence of season and latitude on the cutaneous synthesis of vitamin D3,' Journal of Clinical Endocrinology and Metabolism, 1988", "Manson JE et al., VITAL trial, New England Journal of Medicine, 2019"]},
 ]}
