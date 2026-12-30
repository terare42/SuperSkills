"""Draws the logo files in docs/media: three stacked layers, joined so that they read as an S."""
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parents[1] / "docs/media"
SUN, PALE, SKY = ("#ffc83d", "#d99a12", "#b87d00"), ("#f5f8ff", "#b9c7f5", "#93a7e6"), ("#a9bcff", "#7f97ea", "#5f7ce6")
W, H, T, G, F = 90, 45, 24, 26, .34  # half width, half depth, layer height, gap, width of a joint

def poly(fill, *pts):
    return f'<path fill="{fill}" d="M' + "L".join(f"{x:g} {y:g}" for x, y in pts) + 'Z"/>'

def layer(y, c):
    l, f, r, b = (0, y + H), (W, y + 2 * H), (2 * W, y + H), (W, y)
    down = lambda p: (p[0], p[1] + T)
    return poly(c[1], l, f, down(f), down(l)) + poly(c[2], r, f, down(f), down(r)) + poly(c[0], b, r, f, l)

def joint(y, c, left):
    """A wall under the layer at y that fills the gap on one side."""
    s = 1 if left else -1
    x0 = 0 if left else 2 * W
    a, p = (x0, y + H + T), (x0 + s * F * W, y + H + T + F * H)
    q = (p[0] + s * W, p[1] - H)
    d = lambda v: (v[0], v[1] + G)
    side, end = (c[1], c[2]) if left else (c[2], c[1])
    return poly(end, p, q, d(q), d(p)) + poly(side, a, p, d(p), d(a))

STEP = T + G
MARK = (layer(2 * STEP, SKY) + joint(STEP, SKY, False) + layer(STEP, PALE) + joint(0, PALE, True) + layer(0, SUN))
MW, MH = 2 * W, 2 * H + 2 * STEP + T

def text(s, size, weight):
    font = instantiateVariableFont(TTFont("C:/Windows/Fonts/bahnschrift.ttf"), {"wght": weight, "wdth": 100})
    gs, cmap, k, x, d = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm, 0, ""
    for ch in s:
        g = gs[cmap[ord(ch)]]
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, 0)))
        d += pen.getCommands(); x += g.width * k
    return d, x

def svg(w, h, body, title="SuperSkills"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" role="img" aria-label="{title}">{body}</svg>\n'

def put(x, y, height):
    k = height / MH
    return f'<g transform="translate({x:g} {y:g}) scale({k:.4f})">{MARK}</g>'

def save(name, s): (OUT / name).write_text(s, encoding="utf-8", newline="\n")

tile = lambda n: f'<rect width="{n}" height="{n}" rx="{n*.22:g}" fill="#1c3fc4"/>' + put((n - MW * n * .72 / MH) / 2, n * .14, n * .72)
save("mark.svg", svg(MW, MH, MARK))
save("icon.svg", svg(256, 256, tile(256)))
word, ww = text("SuperSkills", 92, 700)
for name, ink in (("logo-dark.svg", "#f5f8ff"), ("logo-light.svg", "#0a0d17")):
    save(name, svg(128 + 28 + ww, 128, tile(128) + f'<path fill="{ink}" transform="translate(156 96)" d="{word}"/>'))
big, _ = text("SuperSkills", 138, 700)
l1, _ = text("38 engineering skills for Claude Code.", 40, 400)
l2, _ = text("One router that opens the right ones.", 40, 400)
url, _ = text("github.com/terare42/SuperSkills", 30, 600)
grid = '<path stroke="#fff" stroke-opacity=".06" d="' + "".join(f"M{i} 0V640" for i in range(0, 1281, 40)) + "".join(f"M0 {i}H1280" for i in range(0, 641, 40)) + '"/>'
save("social.svg", svg(1280, 640, f'<rect width="1280" height="640" fill="#1c3fc4"/>{grid}'
     f'<path fill="#f5f8ff" transform="translate(80 290)" d="{big}"/><path fill="#dbe3ff" transform="translate(84 368)" d="{l1}"/>'
     f'<path fill="#dbe3ff" transform="translate(84 422)" d="{l2}"/><path fill="#ffc83d" transform="translate(84 512)" d="{url}"/>' + put(880, 120, 400)))
