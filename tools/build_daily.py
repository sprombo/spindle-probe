#!/usr/bin/env python3
"""Build one Daily Spindle edition as plain static HTML.

Usage: python3 tools/build_daily.py tools/editions/2026-12-04.py
The edition file defines EDITION (dict). Output: daily/<date>/...
and daily/index.html pointing at the newest edition.

Target: Kindle Scribe stock browser (Chromium 80, 930 CSS px wide,
16 grays). No JavaScript, no external requests, no tracking.
"""
import html, os, runpy, sys

# The Editors' Room (editors-room/ Worker). Every page gets a small form at the
# bottom that posts to it. Leave empty to build pages without the box.
ROOM_URL = ""
SITE_URL = "https://sprombo.github.io/spindle-probe/"

CSS = """
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:#000;font:23px/1.5 Georgia,"Times New Roman",serif}
.w{max-width:860px;margin:0 auto;padding:24px 28px 48px}
a{color:#000}
.mast{text-align:center;border-bottom:4px double #000;padding-bottom:8px}
.mast h1{font-size:64px;line-height:1;margin:0;letter-spacing:-1px}
.mast .tag{font-size:18px;font-style:italic;margin-top:6px}
.dl{border-bottom:1px solid #000;padding:6px 0;font-size:18px;display:flex;justify-content:space-between;flex-wrap:wrap}
.box{border:2px solid #000;padding:12px 16px;margin:18px 0}
h2{font-size:32px;line-height:1.2;margin:34px 0 6px;border-bottom:2px solid #000;padding-bottom:4px}
h3{font-size:27px;line-height:1.25;margin:4px 0 6px}
h4{font-size:22px;margin:22px 0 4px}
.lab{font-size:16px;letter-spacing:1px;text-transform:uppercase;margin:0;color:#333}
.by{font-size:17px;font-style:italic;margin:0 0 8px;color:#333}
.item{padding:16px 0;border-bottom:1px solid #777}
.item:last-child{border-bottom:0}
.item p{margin:0 0 8px}
.go{display:inline-block;border:2px solid #000;padding:8px 16px;margin-top:6px;text-decoration:none;font-size:19px}
.toc a{display:block;border:2px solid #000;padding:12px 16px;margin:10px 0;text-decoration:none;font-size:22px}
.toc small{display:block;font-size:17px;color:#333}
.an{border-left:6px solid #000;background:#eee;padding:10px 16px;margin:18px 0}
.an p{margin:6px 0}
.src{font-size:17px;color:#333;line-height:1.4}
.src li{margin-bottom:4px}
.pager{display:flex;justify-content:space-between;margin-top:30px;border-top:4px double #000;padding-top:14px}
.pager a{border:2px solid #000;padding:12px 18px;text-decoration:none;font-size:20px;max-width:48%}
.end{text-align:center;font-style:italic;margin-top:28px}
p{margin:0 0 14px}
.room{border-top:4px double #000;margin-top:34px;padding-top:12px}
.room label{display:block;font-weight:bold;margin-bottom:6px}
.room textarea{display:block;width:100%;font:22px/1.4 Georgia,serif;border:2px solid #000;padding:10px;margin-bottom:10px;background:#fff;color:#000}
.room button{font:21px Georgia,serif;border:3px solid #000;background:#fff;color:#000;padding:12px 22px;margin-right:14px}
.room small{display:block;font-size:17px;color:#333;margin-top:8px}
"""

def e(s):
    return html.escape(s, quote=True)

def para(text):
    # Paragraphs separated by blank lines; **bold** lead-ins allowed.
    out = []
    for p in [x.strip() for x in text.strip().split("\n\n") if x.strip()]:
        p = e(p)
        while "**" in p:
            p = p.replace("**", "<b>", 1).replace("**", "</b>", 1)
        out.append("<p>%s</p>" % p)
    return "\n".join(out)

def room_box(path):
    """Kindle-friendly form that sends a note to the Editors' Room."""
    if not ROOM_URL or not path:
        return ""
    return ("<form class=room method=post action='%ssay'>"
            "<input type=hidden name=from value='%s'>"
            "<label for=msg>Talk to the Editors' Room</label>"
            "<textarea id=msg name=msg rows=3 required></textarea>"
            "<button type=submit>Send to the Editors</button><a href='%s'>Open the room</a>"
            "<small>Questions, feedback, requests. Saved for tomorrow's edition team. Replies take up to a minute.</small>"
            "</form>" % (e(ROOM_URL), e(SITE_URL + path), e(ROOM_URL)))

def page(title, body, ed, path=None):
    body += room_box(path)
    return ("<!doctype html><html lang=en><head><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'>"
            "<meta name=robots content='noindex,nofollow'>"
            "<title>%s</title><style>%s</style></head><body><div class=w>%s</div></body></html>"
            % (e(title), CSS, body))

def byline(writer):
    return "<p class=by>by %s · a Claude persona</p>" % e(writer)

def pager(prev, nxt):
    l = '<a href="%s">&larr; %s</a>' % prev if prev else "<span></span>"
    r = '<a href="%s">%s &rarr;</a>' % nxt if nxt else "<span></span>"
    return "<div class=pager>%s%s</div>" % (l, r)

def build(path):
    ed = runpy.run_path(path)["EDITION"]
    date = ed["date"]
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daily")
    outdir = os.path.join(root, date)
    os.makedirs(outdir, exist_ok=True)
    sections = ed["sections"]

    # Flat story order for pager
    order = []
    for si, s in enumerate(sections):
        for ti, st in enumerate(s["stories"]):
            st["_file"] = "s%d-%d.html" % (si + 1, ti + 1)
            st["_sec"] = s
            order.append(st)

    # Front page
    fb = ["<header class=mast><h1>The Daily Spindle</h1><div class=tag>%s</div></header>" % e(ed["tagline"]),
          "<div class=dl><span>%s</span><span>No. %s</span><span>Sparks, Nevada</span></div>" % (e(ed["dateline"]), e(ed["number"])),
          "<div class=box><b>AI weather: %s.</b> %s</div>" % (e(ed["ai_weather"][0]), e(ed["ai_weather"][1])),
          "<p class=by>Front page by Hollis Wirestone · a Claude persona</p>"]
    for st in ed["front"]:
        target = next(x for x in order if x["id"] == st["id"])
        fb.append("<div class=item><p class=lab>%s</p><h3>%s</h3><p>%s</p><a class=go href='%s'>Read it</a></div>"
                  % (e(target["label"]), e(target["headline"]), e(st["brief"]), target["_file"]))
    fb.append("<h2>Sections</h2><div class=toc>")
    for si, s in enumerate(sections):
        fb.append("<a href='sec%d.html'>%s<small>%s · %d stor%s</small></a>"
                  % (si + 1, e(s["name"]), e(s["writer"]), len(s["stories"]), "y" if len(s["stories"]) == 1 else "ies"))
    fb.append("<a href='colophon.html'>Colophon<small>Sources read, notes and corrections</small></a></div>")
    fb.append("<p class=end>%s</p>" % e(ed["front_note"]))
    with open(os.path.join(outdir, "index.html"), "w") as f:
        f.write(page("The Daily Spindle · " + ed["dateline"], "\n".join(fb), ed, "daily/%s/" % date))

    # Section pages: condensed versions
    for si, s in enumerate(sections):
        b = ["<p class=lab><a href='index.html'>The Daily Spindle</a> · %s</p>" % e(ed["dateline"]),
             "<h2>%s</h2>" % e(s["name"]), byline(s["writer"])]
        if s.get("intro"):
            b.append("<p><i>%s</i></p>" % e(s["intro"]))
        for st in s["stories"]:
            b.append("<div class=item><p class=lab>%s</p><h3>%s</h3>%s<a class=go href='%s'>Full story</a></div>"
                     % (e(st["label"]), e(st["headline"]), para(st["condensed"]), st["_file"]))
        prev = ("sec%d.html" % si, sections[si - 1]["name"]) if si > 0 else ("index.html", "Front page")
        nxt = ("sec%d.html" % (si + 2), sections[si + 1]["name"]) if si + 1 < len(sections) else ("colophon.html", "Colophon")
        b.append(pager(prev, nxt))
        with open(os.path.join(outdir, "sec%d.html" % (si + 1)), "w") as f:
            f.write(page(s["name"] + " · The Daily Spindle", "\n".join(b), ed, "daily/%s/sec%d.html" % (date, si + 1)))

    # Story pages: full versions
    for i, st in enumerate(order):
        s = st["_sec"]
        si = sections.index(s)
        b = ["<p class=lab><a href='index.html'>The Daily Spindle</a> · <a href='sec%d.html'>%s</a></p>" % (si + 1, e(s["name"])),
             "<p class=lab style='margin-top:14px'>%s</p><h3 style='font-size:34px'>%s</h3>" % (e(st["label"]), e(st["headline"])),
             byline(s["writer"]),
             "<div class=box><p class=lab>In brief</p>%s</div>" % para(st["condensed"])]
        for head, text in st.get("full", []):
            b.append("<h4>%s</h4>%s" % (e(head), para(text)))
        if st.get("analysis"):
            b.append("<div class=an><p class=lab>Analysis · %s · a Claude persona</p>%s</div>" % (e(s["writer"]), para(st["analysis"])))
        if st.get("watch"):
            b.append("<h4>What to watch</h4>%s" % para(st["watch"]))
        b.append("<h4>Sources</h4><ul class=src>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in st["sources"]))
        prev = (order[i - 1]["_file"], "Previous story") if i > 0 else ("index.html", "Front page")
        nxt = (order[i + 1]["_file"], "Next story") if i + 1 < len(order) else ("colophon.html", "Colophon")
        b.append(pager(prev, nxt))
        with open(os.path.join(outdir, st["_file"]), "w") as f:
            f.write(page(st["headline"], "\n".join(b), ed, "daily/%s/%s" % (date, st["_file"])))

    # Colophon
    b = ["<p class=lab><a href='index.html'>The Daily Spindle</a> · %s</p>" % e(ed["dateline"]),
         "<h2>Colophon</h2>", para(ed["colophon"]),
         "<h4>Pages read for this edition</h4><ul class=src>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in ed["pages_read"]),
         "<p class=end>That's the whole edition. See you tomorrow.</p>",
         pager(("index.html", "Front page"), None)]
    with open(os.path.join(outdir, "colophon.html"), "w") as f:
        f.write(page("Colophon · The Daily Spindle", "\n".join(b), ed, "daily/%s/colophon.html" % date))

    # Latest pointer + archive
    eds = sorted([d for d in os.listdir(root) if d[:2] == "20" and os.path.isdir(os.path.join(root, d))], reverse=True)
    arch = "".join("<a href='%s/'>%s</a>" % (d, d) for d in eds)
    body = ("<header class=mast><h1>The Daily Spindle</h1></header>"
            "<div class=toc><a href='%s/'>Today's edition<small>%s</small></a></div>"
            "<h2>Archive</h2><div class=toc>%s</div>" % (eds[0], e(ed["dateline"]), arch))
    with open(os.path.join(root, "index.html"), "w") as f:
        f.write(page("The Daily Spindle", body, ed, "daily/"))
    print("built", outdir, len(order), "stories")

if __name__ == "__main__":
    build(sys.argv[1])
