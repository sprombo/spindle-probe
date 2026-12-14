"""Generate The Daily Spark logo SVGs (all text converted to outlines)."""
import math, sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)
FONT = "pf900.ttf"
tt = TTFont(FONT)
gs = tt.getGlyphSet()
CAP = 708.0

# ---------- text to outlines (y down, baseline at y=0) ----------
def shape(text, path=FONT):
    blob = hb.Blob.from_file_path(path)
    font = hb.Font(hb.Face(blob))
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    order = tt.getGlyphOrder()
    return [(order[i.codepoint], p.x_advance) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

def text_path(text, x0=0.0, y0=0.0, s=1.0, track=0.0):
    d, x = [], x0
    for g, adv in shape(text):
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, y0)))
        d.append(pen.getCommands())
        x += (adv + track) * s
    return " ".join(d), x

# ---------- the bolt S ----------
def inter(p1, d1, p2, d2):
    # intersection of lines p1+t*d1 and p2+u*d2
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if abs(den) < 1e-9:
        return p1
    t = ((p2[0] - p1[0]) * d2[1] - (p2[1] - p1[1]) * d2[0]) / den
    return (p1[0] + t * d1[0], p1[1] + t * d1[1])

def stroke_poly(pts, widths, cap_dirs):
    """Polygon around a polyline; per-segment width; ends cut along cap_dirs."""
    segs = []
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        h = widths[i] / 2
        segs.append(((a[0] + nx * h, a[1] + ny * h), (a[0] - nx * h, a[1] - ny * h), (ux, uy)))
    left, right = [], []
    left.append(inter(segs[0][0], segs[0][2], pts[0], cap_dirs[0]))
    right.append(inter(segs[0][1], segs[0][2], pts[0], cap_dirs[0]))
    for i in range(len(segs) - 1):
        left.append(inter(segs[i][0], segs[i][2], segs[i + 1][0], segs[i + 1][2]))
        right.append(inter(segs[i][1], segs[i][2], segs[i + 1][1], segs[i + 1][2]))
    left.append(inter(segs[-1][0], segs[-1][2], pts[-1], cap_dirs[1]))
    right.append(inter(segs[-1][1], segs[-1][2], pts[-1], cap_dirs[1]))
    return left + right[::-1]

def var_stroke(pts, ws, maxmiter=3.0):
    """Polygon around a polyline with per-vertex widths (miter joins)."""
    n = len(pts)
    def unit(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); return dx / L, dy / L
    left, right = [], []
    for i in range(n):
        if i == 0:
            ux, uy = unit(pts[0], pts[1]); nx, ny = -uy, ux; k = 1
        elif i == n - 1:
            ux, uy = unit(pts[-2], pts[-1]); nx, ny = -uy, ux; k = 1
        else:
            a = unit(pts[i - 1], pts[i]); b = unit(pts[i], pts[i + 1])
            n1 = (-a[1], a[0]); n2 = (-b[1], b[0])
            mx, my = n1[0] + n2[0], n1[1] + n2[1]; L = math.hypot(mx, my)
            nx, ny = mx / L, my / L
            k = min(1 / max(nx * n1[0] + ny * n1[1], 1e-6), maxmiter)
        h = ws[i] / 2 * k
        left.append((pts[i][0] + nx * h, pts[i][1] + ny * h))
        right.append((pts[i][0] - nx * h, pts[i][1] - ny * h))
    return left + right[::-1]

BOLT = dict(
    c=[(600, 22), (228, 56), (112, 330), (488, 378), (372, 652), (0, 686)],
    w=[6, 120, 150, 150, 120, 6],
)

def bolt_s(x0=0.0, y0=0.0, s=1.0, c=None, w=None):
    """Lightning-bolt S, cap height 708 units, baseline at y0 (y down).
    One zig-zag stroke, pointed at both ends, point-symmetric like a real S."""
    c = c or BOLT["c"]; w = w or BOLT["w"]
    poly = var_stroke(c, w)
    d = "M" + " L".join(f"{x0 + px * s:.1f} {y0 + (py - CAP) * s:.1f}" for px, py in poly) + " Z"
    return [d], 600 * s

def svg(w, h, body, title, pad=0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad:.0f} {-pad:.0f} {w + 2 * pad:.0f} {h + 2 * pad:.0f}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')


def glyph(ch, x, y, s=1.0):
    d, adv = text_path(ch, x, y, s)
    return d, adv

def bolt_knock(cx, cy, s=1.0):
    """Classic small lightning bolt polygon centred at cx,cy (for knock-outs)."""
    p = [(40, -330), (-150, 40), (-10, 30), (-60, 330), (150, -60), (12, -50), (95, -330)]
    return "M" + " L".join(f"{cx + x * s:.1f} {cy + y * s:.1f}" for x, y in p) + " Z"

def write(name, w, h, body, title, pad=0, x=0, y=0):
    open(f"{OUT}/{name}.svg", "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x - pad:.0f} {y - pad:.0f} {w + 2 * pad:.0f} {h + 2 * pad:.0f}" '
        f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')

def P(d, extra=""):
    return f'<path d="{d}"{extra}/>'

BS = 1.14                       # bolt S is a touch bigger than the capitals
def bolt_in_line(x, base):
    # centre the bolt on the cap-height middle
    off = (CAP * BS - CAP) / 2
    ds, adv = bolt_s(x, base + off, BS)
    return ds, adv


VARIANTS = {
    "bold": [6, 120, 150, 150, 120, 6],
    "fine": [4, 64, 176, 176, 64, 4],
}

def build(tag, w):
    BOLT["w"] = w
    base = CAP + 60
    H = CAP + 120 + 190
    # wordmark
    d1, x = text_path("The Daily", 0, base)
    x += 205
    ds, adv = bolt_in_line(x, base)
    d2, x2 = text_path("park", x + adv * BS - 55, base)
    write(f"{tag}-wordmark", x2, H, P(d1) + "".join(P(d) for d in ds) + P(d2), "The Daily Spark", 30)
    # stacked: italic "The Daily" over a big "Spark"
    SB = 1340
    ds, adv = bolt_in_line(0, SB)
    d2, x2 = text_path("park", adv * BS - 55, SB)
    it = TTFont("pf700i.ttf"); igs = it.getGlyphSet(); order = it.getGlyphOrder()
    blob = hb.Blob.from_file_path("pf700i.ttf"); f = hb.Font(hb.Face(blob))
    buf = hb.Buffer(); buf.add_str("The Daily"); buf.guess_segment_properties(); hb.shape(f, buf, {"kern": True})
    sc = 0.56; tw = sum(p.x_advance for p in buf.glyph_positions) * sc
    xx = (x2 - tw) / 2; parts = []
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        pen = SVGPathPen(igs, ntos=lambda v: f"{v:.1f}")
        igs[order[i.codepoint]].draw(TransformPen(pen, (sc, 0, 0, -sc, xx, 420)))
        parts.append(pen.getCommands()); xx += p.x_advance * sc
    write(f"{tag}-wordmark-stacked", x2, SB + 200, P(" ".join(parts)) + "".join(P(d) for d in ds) + P(d2), "The Daily Spark", 30)
    # monogram
    dD, advD = text_path("D", 0, base)
    sx = advD - 150
    ds, adv = bolt_in_line(sx, base)
    gap = "".join(P(d, ' stroke="#000" stroke-width="64" stroke-linejoin="miter"') for d in ds)
    mask = (f'<defs><mask id="g{tag}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="3000" height="3000">'
            f'<rect x="-200" y="-200" width="3000" height="3000" fill="#fff"/>{gap}</mask></defs>')
    mono = f'<path d="{dD}" mask="url(#g{tag})"/>' + "".join(P(d) for d in ds)
    mw = sx + adv * BS
    write(f"{tag}-monogram", mw, base + 50, mask + mono, "DS", 30)
    # monogram in a round badge (white on black) for icons
    cx, cy, r = mw / 2, (base - CAP / 2), mw * 0.64
    badge = (f'<defs><mask id="k{tag}" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="6000" height="6000">'
             f'<rect x="-2000" y="-2000" width="6000" height="6000" fill="#fff"/>'
             f'<g fill="#000">{mono.replace("url(#g", "url(#gb")}</g></mask>'
             f'<mask id="gb{tag}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="3000" height="3000">'
             f'<rect x="-200" y="-200" width="3000" height="3000" fill="#fff"/>{gap}</mask></defs>'
             f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" mask="url(#k{tag})"/>')
    write(f"{tag}-monogram-badge", 2 * r, 2 * r, badge, "DS", 10, cx - r, cy - r)
    # lone S
    ds, adv = bolt_s(0, CAP)
    write(f"{tag}-s", 600, CAP, "".join(P(d) for d in ds), "S", 20)

if __name__ == "__main__":
    for tag, w in VARIANTS.items():
        build(tag, w)
