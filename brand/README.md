# The Daily Spark logos

Black-on-transparent SVGs, all text converted to outlines (no font needed), safe for Chromium 80 on the Kindle Scribe.

Current picks (the "fine bolt" style):

- `spark-wordmark.svg`: "The Daily Spark", one line (masthead)
- `spark-wordmark-stacked.svg`: italic "The Daily" over a big "Spark"
- `spark-monogram.svg`: DS monogram
- `spark-monogram-badge.svg`: DS knocked out of a black circle (icons, favicon)
- `spark-s.svg`: the lone bolt S (end-of-article mark, small inline use)

Use them as `<img>` with a height set; widths follow from the viewBox. `options/` holds both styles (fine and bold) while Scott decides.

Letters are Playfair Display (SIL Open Font License). The bolt S is drawn by `tools/logo/gen.py`; to regenerate, put Playfair Display Black (`pf900.ttf`) and Bold Italic (`pf700i.ttf`) next to it and run `python3 gen.py out` (needs fonttools and uharfbuzz).
