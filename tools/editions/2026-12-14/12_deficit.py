BEANS = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 250" width="760" height="250" font-family="Georgia,serif">
<rect width="760" height="250" fill="#fff"/>
<text x="20" y="30" font-size="19" font-weight="bold">Grams of fiber a day</text>
<line x1="170" y1="40" x2="170" y2="215" stroke="#000" stroke-width="2"/>
<rect x="170" y="55" width="%d" height="38" fill="#999"/><text x="20" y="81" font-size="18">Typical adult</text><text x="%d" y="81" font-size="18">about 16</text>
<rect x="170" y="105" width="%d" height="38" fill="#555"/><text x="20" y="131" font-size="18">Women, target</text><text x="%d" y="131" font-size="18">25</text>
<rect x="170" y="155" width="%d" height="38" fill="#000"/><text x="20" y="181" font-size="18">Men, target</text><text x="%d" y="181" font-size="18">38</text>
<text x="20" y="238" font-size="16" font-style="italic">One cup of cooked lentils: about 15 grams. That's most of the gap in one bowl.</text>
</svg>""" % (16*14, 170+16*14+8, 25*14, 170+25*14+8, 38*14, 170+38*14+8)

SECTION = {
 "name": "The Deficit Desk", "writer": "Dr. Fennel Steadfast",
 "intro": "What modern Americans are short on, with numbers and a plan. Not medical advice; if you have a condition or take medication, your doctor's word beats mine.",
 "stories": [
  {"id": "fiber", "label": "Explainer · Health",
   "headline": "The bean gap: why almost nobody eats enough fiber, and the cheapest fix in the grocery store",
   "condensed": """Federal guidelines call for about 14 grams of fiber per 1,000 calories, roughly 25 grams a day for women and 38 for men. Most Americans eat about half that. One analysis presented in 2021 found only about 7% of adults hit the target.

Legumes, meaning beans, lentils and split peas, are the most efficient fix: a cup of cooked lentils carries about 15 grams. But on any given day only about 14% of American adults eat any legumes at all, according to national survey data from 2013 to 2014.

**Try this week:** add one cup of beans or lentils to one meal a day. Increase slowly; your gut adapts within a couple of weeks.""",
   "art": [(BEANS, "Typical intake versus the targets. Figures: U.S. dietary guidelines and national survey averages; the staff's chart.")],
   "full": [
    ("Why fiber, of all things", """Fiber is the part of plant food you can't digest. That sounds like a reason to skip it. It's the opposite. Soluble fiber, the kind in oats and beans, forms a gel that slows how fast sugar reaches your blood and helps carry cholesterol out of the body. Insoluble fiber, in whole grains and vegetable skins, keeps the plumbing moving. And the bacteria in your large intestine ferment fiber into short-chain fatty acids that feed the cells lining your gut and appear to calm inflammation.

The strongest evidence for what this adds up to comes from a 2019 review in The Lancet, commissioned by the World Health Organization, which pooled observational studies and clinical trials. People eating the most fiber, around 25 to 29 grams a day, had 15 to 30% lower rates of death from all causes and from heart disease, and less stroke, type 2 diabetes and colorectal cancer, than people eating the least. Observational data can't prove cause by itself, but the trials in the same review pointed the same way, on weight, blood pressure and cholesterol."""),
    ("How big is the gap?", """The Dietary Guidelines for Americans set the target at 14 grams per 1,000 calories. Survey averages put typical adult intake in the mid-teens. That's a gap of roughly 10 to 20 grams a day for most people.

Legumes are where the gap is widest. The guidelines recommend about one and a half cups of beans, peas and lentils a week for someone eating 2,000 calories. A study of the national NHANES survey found that the share of American adults eating any legumes on a given day fell from 18.5% in 2011 to 2012 to 13.7% in 2013 to 2014. In a separate 2017 survey, fewer than 5% said they ate legumes daily."""),
    ("Why beans are the efficient answer", """Per dollar and per calorie, nothing beats legumes for fiber. A cup of cooked lentils has about 15 grams of fiber and 18 of protein. A cup of black beans is similar. They store for years dry and for a long time canned, so they double as pantry insurance for the Root Cellar crowd."""),
    ("A practical plan", """**Week one:** one half-cup serving a day. Stir canned black beans into eggs, chili or a burrito; add a can of chickpeas to a salad. Rinse canned beans to cut the sodium.

**Week two:** move to a full cup a day. Lentil soup is the easiest: red lentils cook to softness in about 20 minutes with no soaking.

**Week three and on:** cook a big pot of dried beans on the weekend. A pressure cooker does unsoaked dry beans in under an hour. Portion and freeze.

**About the gas:** it's real and it's temporary. Raising intake gradually over a few weeks lets your gut bacteria adjust. Drink more water as fiber goes up; fiber works by holding water.

**Other easy fiber:** oatmeal, berries, pears and apples with the skin, popcorn, whole-wheat bread that lists whole wheat first, chia or ground flax in yogurt."""),
    ("The bigger pattern", """Americans aren't short on fiber because beans are expensive or hard to find. We're short because most of the food that's easiest to grab, and most heavily marketed, has had the fiber milled out of it. That's worth noticing. A lot of modern deficiencies, in fiber, in sleep, in time outdoors, in time with friends, follow the same pattern: the default path leads away from them, so getting enough takes a small, deliberate habit. That's what this desk is for."""),
   ],
   "sources": ["Dietary Guidelines for Americans (14 g fiber per 1,000 kcal; legumes about 1.5 cups per week at 2,000 kcal)", "'Legume Consumption Patterns in US Adults: NHANES 2011-2014 and Beans, Lentils, Peas (BLP) 2017 Survey,' Nutrients, 2020 (PMC7281997)", "Healio, 'Only 7% of US adults meet daily fiber intake recommendation,' June 7, 2021", "Reynolds et al., 'Carbohydrate quality and human health,' The Lancet, 2019"]},
 ]}
