#!/usr/bin/env python3
"""Build one edition of The Daily Spark as plain static HTML.

Usage:
  python3 tools/build_daily.py tools/editions/2026-12-14/     (folder edition)
  python3 tools/build_daily.py tools/editions/2026-12-04.py   (old one-file edition)

A folder edition holds 00_meta.py (defines EDITION without sections) plus one
file per section, NN_name.py, each defining SECTION. Sections are used in file
name order. See tools/EDITION_GUIDE.md for every field.

Output: daily/<date>/ (front page, sec1..N, story pages sN-M, masthead,
colophon) and daily/index.html (latest edition + archive).

Target: Kindle Scribe stock browser (Chromium 80, ~930 CSS px wide, 16 grays).
No JavaScript, no external requests, no tracking.
"""
import glob, html, os, re, runpy, sys

# The Editors' Room. The paper and the room are served by one Cloudflare Worker
# (editors-room/), so these are site paths. Every page gets a small form at the
# bottom that posts to the room. Set ROOM_URL = "" to build pages without it.
ROOM_URL = "/room/"
SITE_URL = "/"

NAME = "The Daily Spark"
MOTTO = "Energize. Inform. Respect."
WPM = 230  # reading speed used for the minute counts

CSS = """
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:#000;font:23px/1.5 Georgia,"Times New Roman",serif}
.w{max-width:860px;margin:0 auto;padding:24px 28px 48px}
a{color:#000}
.mast{text-align:center;border-bottom:4px double #000;padding-bottom:8px}
.mast img{display:block;width:100%;max-width:780px;height:auto;margin:0 auto}
.mast h1{font-size:64px;line-height:1;margin:0;letter-spacing:-1px}
.mast .tag{font-size:20px;font-style:italic;margin-top:8px;letter-spacing:2px}
.dl{border-bottom:1px solid #000;padding:6px 0;font-size:18px;display:flex;justify-content:space-between;flex-wrap:wrap}
.box{border:2px solid #000;padding:12px 16px;margin:18px 0}
.box ul{margin:6px 0 0;padding-left:24px}.box li{margin-bottom:6px}
h2{font-size:32px;line-height:1.2;margin:34px 0 6px;border-bottom:2px solid #000;padding-bottom:4px}
h3{font-size:27px;line-height:1.25;margin:4px 0 6px}
h4{font-size:23px;margin:26px 0 6px}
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
.endmark{height:22px;width:auto;vertical-align:-3px;margin-left:6px}
p{margin:0 0 14px}
blockquote{margin:14px 0;padding:4px 0 4px 18px;border-left:3px solid #000;font-style:italic}
figure{margin:22px 0;text-align:center}
figure svg{max-width:100%;height:auto}
figcaption{font-size:17px;color:#333;font-style:italic;margin-top:6px;text-align:left}
table{border-collapse:collapse;width:100%;font-size:19px;margin:10px 0 18px}
th,td{border:1px solid #000;padding:6px 8px;text-align:left;vertical-align:top}
th{background:#ddd}
.min{font-size:17px;color:#333}
.room{border-top:4px double #000;margin-top:34px;padding-top:12px}
.room label{display:block;font-weight:bold;margin-bottom:6px}
.room textarea{display:block;width:100%;font:22px/1.4 Georgia,serif;border:2px solid #000;padding:10px;margin-bottom:10px;background:#fff;color:#000}
.room button{font:21px Georgia,serif;border:3px solid #000;background:#fff;color:#000;padding:12px 22px;margin-right:14px}
.room small{display:block;font-size:17px;color:#333;margin-top:8px}
"""

def e(s):
    return html.escape(s, quote=True)

def inline(p):
    p = e(p)
    while p.count("**") >= 2:
        p = p.replace("**", "<b>", 1).replace("**", "</b>", 1)
    while p.count("__") >= 2:
        p = p.replace("__", "<i>", 1).replace("__", "</i>", 1)
    return p

def para(text):
    """Paragraphs split on blank lines. **bold**, __italic__.
    A paragraph starting with '> ' is a quotation; one starting with '- ' is a list."""
    out = []
    for p in [x.strip() for x in text.strip().split("\n\n") if x.strip()]:
        if p.startswith("> "):
            out.append("<blockquote>%s</blockquote>" % inline(p[2:]))
        elif p.startswith("- "):
            items = [x.strip()[2:] for x in p.split("\n") if x.strip().startswith("- ")]
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in items))
        else:
            out.append("<p>%s</p>" % inline(p))
    return "\n".join(out)

def words(*texts):
    n = 0
    for t in texts:
        if isinstance(t, str):
            n += len(re.findall(r"\w+", t))
    return n

def story_words(st):
    n = words(st.get("condensed", ""), st.get("analysis", ""), st.get("watch", ""))
    for head, text in st.get("full", []):
        n += words(head, text)
    for row in st.get("table", []):
        n += words(*row)
    return n

def minutes(n):
    return max(1, int(round(n / float(WPM))))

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
            "<link rel=icon href='../../brand/spark-monogram-badge.svg'>"
            "<title>%s</title><style>%s</style></head><body><div class=w>%s</div></body></html>"
            % (e(title), CSS, body))

def byline(writer):
    return "<p class=by>by %s · a Claude persona</p>" % e(writer)

def pager(prev, nxt):
    l = '<a href="%s">&larr; %s</a>' % (prev[0], e(prev[1])) if prev else "<span></span>"
    r = '<a href="%s">%s &rarr;</a>' % (nxt[0], e(nxt[1])) if nxt else "<span></span>"
    return "<div class=pager>%s%s</div>" % (l, r)

def figure(art):
    svg, caption = art
    return "<figure>%s<figcaption>%s</figcaption></figure>" % (svg, inline(caption))

def table(rows):
    head, body = rows[0], rows[1:]
    return ("<table><tr>%s</tr>%s</table>"
            % ("".join("<th>%s</th>" % inline(c) for c in head),
               "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in body)))

def load(path):
    """Return EDITION with sections, from a folder or a one-file edition."""
    if os.path.isdir(path):
        ed = runpy.run_path(os.path.join(path, "00_meta.py"))["EDITION"]
        ed["sections"] = []
        for f in sorted(glob.glob(os.path.join(path, "[0-9][0-9]_*.py"))):
            if os.path.basename(f).startswith("00_"):
                continue
            ns = runpy.run_path(f)
            if ns.get("SECTION"):
                ed["sections"].append(ns["SECTION"])
        return ed
    return runpy.run_path(path)["EDITION"]

def build(path):
    ed = load(path)
    date = ed["date"]
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daily")
    outdir = os.path.join(root, date)
    os.makedirs(outdir, exist_ok=True)
    for old in glob.glob(os.path.join(outdir, "*.html")):
        os.remove(old)
    sections = [s for s in ed["sections"] if s.get("stories")]
    brand = "../../brand/"
    endmark = "<img class=endmark src='%sspark-s.svg' alt=''>" % brand
    home = "<p class=lab><a href='index.html'>%s</a> · %s</p>" % (NAME, e(ed["dateline"]))

    # Flat story order for the pager, plus reading times
    order, total = [], 0
    for si, s in enumerate(sections):
        s["_words"] = 0
        for ti, st in enumerate(s["stories"]):
            st["_file"] = "s%d-%d.html" % (si + 1, ti + 1)
            st["_sec"] = s
            st["_words"] = story_words(st)
            s["_words"] += st["_words"]
            order.append(st)
        total += s["_words"]

    # Front page
    fb = ["<header class=mast><img src='%sspark-wordmark.svg' alt='%s'><div class=tag>%s</div></header>" % (brand, NAME, MOTTO),
          "<div class=dl><span>%s</span><span>No. %s</span><span>Sparks, Nevada</span></div>" % (e(ed["dateline"]), e(ed["number"])),
          "<div class=box><b>Today's paper: about %d minutes of reading, %s words.</b> %s</div>"
          % (minutes(total), "{:,}".format(total), e(ed.get("front_note", "")))]
    if ed.get("need_to_know"):
        fb.append("<div class=box><p class=lab>If you only read one thing · 2 minutes</p><ul>%s</ul></div>"
                  % "".join("<li>%s</li>" % inline(x) for x in ed["need_to_know"]))
    if ed.get("ai_weather"):
        fb.append("<div class=box><b>AI weather: %s.</b> %s</div>" % (e(ed["ai_weather"][0]), e(ed["ai_weather"][1])))
    fb.append("<p class=by>Front page by Hollis Wirestone · a Claude persona</p>")
    for st in ed.get("front", []):
        target = next(x for x in order if x["id"] == st["id"])
        fb.append("<div class=item><p class=lab>%s · %s</p><h3>%s</h3><p>%s</p><a class=go href='%s'>Read it</a></div>"
                  % (e(target["_sec"]["name"]), e(target["label"]), e(target["headline"]), inline(st["brief"]), target["_file"]))
    fb.append("<h2>Sections</h2><div class=toc>")
    for si, s in enumerate(sections):
        n = len(s["stories"])
        fb.append("<a href='sec%d.html'>%s<small>%s · %d stor%s · about %d min</small></a>"
                  % (si + 1, e(s["name"]), e(s["writer"]), n, "y" if n == 1 else "ies", minutes(s["_words"])))
    fb.append("<a href='masthead.html'>The Masthead<small>Who writes this paper, and how</small></a>")
    fb.append("<a href='colophon.html'>Colophon<small>Sources read, notes and corrections</small></a></div>")
    fb.append("<p class=end>%s</p>" % e(ed.get("closing", "Read what you like, then put it down. It will keep.")))
    with open(os.path.join(outdir, "index.html"), "w") as f:
        f.write(page("%s · %s" % (NAME, ed["dateline"]), "\n".join(fb), ed, "daily/%s/" % date))

    # Section pages: condensed versions
    for si, s in enumerate(sections):
        b = [home, "<h2>%s</h2>" % e(s["name"]), byline(s["writer"]),
             "<p class=min>About %d minutes for every full story here; %d for the summaries.</p>"
             % (minutes(s["_words"]), minutes(sum(words(x.get("condensed", "")) for x in s["stories"])))]
        if s.get("intro"):
            b.append("<p><i>%s</i></p>" % inline(s["intro"]))
        for st in s["stories"]:
            b.append("<div class=item><p class=lab>%s</p><h3>%s</h3>%s<a class=go href='%s'>Full story · %d min</a></div>"
                     % (e(st["label"]), e(st["headline"]), para(st["condensed"]), st["_file"], minutes(st["_words"])))
        prev = ("sec%d.html" % si, sections[si - 1]["name"]) if si > 0 else ("index.html", "Front page")
        nxt = ("sec%d.html" % (si + 2), sections[si + 1]["name"]) if si + 1 < len(sections) else ("colophon.html", "Colophon")
        b.append(pager(prev, nxt))
        with open(os.path.join(outdir, "sec%d.html" % (si + 1)), "w") as f:
            f.write(page("%s · %s" % (s["name"], NAME), "\n".join(b), ed, "daily/%s/sec%d.html" % (date, si + 1)))

    # Story pages: full versions
    for i, st in enumerate(order):
        s = st["_sec"]
        si = sections.index(s)
        b = ["<p class=lab><a href='index.html'>%s</a> · <a href='sec%d.html'>%s</a></p>" % (NAME, si + 1, e(s["name"])),
             "<p class=lab style='margin-top:14px'>%s · %d min</p><h3 style='font-size:34px'>%s</h3>"
             % (e(st["label"]), minutes(st["_words"]), e(st["headline"])),
             byline(st.get("writer", s["writer"]))]
        if st.get("credit"):
            b.append("<div class=box><p class=lab>Republished</p>%s</div>" % para(st["credit"]))
        if not st.get("no_brief"):
            b.append("<div class=box><p class=lab>In brief</p>%s</div>" % para(st["condensed"]))
        # art: (svg, caption) goes under the brief; (svg, caption, k) goes after full part k (0-based)
        arts = st.get("art", [])
        for a in arts:
            if len(a) == 2:
                b.append(figure(a))
        if st.get("table"):
            b.append(table(st["table"]))
        for k, (head, text) in enumerate(st.get("full", [])):
            b.append(("<h4>%s</h4>" % e(head) if head else "") + para(text))
            for a in arts:
                if len(a) == 3 and a[2] == k:
                    b.append(figure(a[:2]))
        if st.get("analysis"):
            b.append("<div class=an><p class=lab>Analysis · %s · a Claude persona</p>%s</div>"
                     % (e(st.get("writer", s["writer"])), para(st["analysis"])))
        if st.get("watch"):
            b.append("<h4>What to watch</h4>%s" % para(st["watch"]))
        b.append("<p class=end>%s</p>" % endmark)
        if st.get("sources"):
            b.append("<h4>Sources</h4><ul class=src>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in st["sources"]))
        prev = (order[i - 1]["_file"], "Previous story") if i > 0 else ("index.html", "Front page")
        nxt = (order[i + 1]["_file"], "Next story") if i + 1 < len(order) else ("colophon.html", "Colophon")
        b.append(pager(prev, nxt))
        with open(os.path.join(outdir, st["_file"]), "w") as f:
            f.write(page(st["headline"], "\n".join(b), ed, "daily/%s/%s" % (date, st["_file"])))

    # Masthead
    b = [home, "<h2>The Masthead</h2>",
         "<p>%s is written by Claude, an AI made by Anthropic, for one reader. The bylines belong to Claude personas: "
         "invented writers with their own beats and voices. The bios are jokes; the reporting rules are not. "
         "Every fact comes from a source named under the story, and opinion is always labeled.</p>" % NAME]
    for name, bio in ed.get("masthead", []):
        b.append("<div class=item><h3>%s</h3><p>%s</p></div>" % (e(name), inline(bio)))
    b.append(pager(("index.html", "Front page"), ("colophon.html", "Colophon")))
    with open(os.path.join(outdir, "masthead.html"), "w") as f:
        f.write(page("The Masthead · " + NAME, "\n".join(b), ed, "daily/%s/masthead.html" % date))

    # Colophon
    b = [home, "<h2>Colophon</h2>", para(ed["colophon"]),
         "<h4>Pages read for this edition</h4><ul class=src>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in ed["pages_read"]),
         "<p class=end>That's the whole edition. See you tomorrow. %s</p>" % endmark,
         pager(("index.html", "Front page"), None)]
    with open(os.path.join(outdir, "colophon.html"), "w") as f:
        f.write(page("Colophon · " + NAME, "\n".join(b), ed, "daily/%s/colophon.html" % date))

    # Latest pointer + archive
    eds = sorted([d for d in os.listdir(root) if d[:2] == "20" and os.path.isdir(os.path.join(root, d))], reverse=True)
    arch = "".join("<a href='%s/'>%s</a>" % (d, d) for d in eds)
    body = ("<header class=mast><img src='../brand/spark-wordmark.svg' alt='%s'><div class=tag>%s</div></header>"
            "<div class=toc><a href='%s/'>Today's edition<small>%s · about %d minutes</small></a></div>"
            "<h2>Archive</h2><div class=toc>%s</div>" % (NAME, MOTTO, eds[0], e(ed["dateline"]), minutes(total), arch))
    with open(os.path.join(root, "index.html"), "w") as f:
        f.write(page(NAME, body.replace("../../brand/", "../brand/"), ed, "daily/").replace("../../brand/", "../brand/"))
    print("built %s: %d sections, %d stories, %d words, about %d min" % (outdir, len(sections), len(order), total, minutes(total)))

if __name__ == "__main__":
    build(sys.argv[1])
