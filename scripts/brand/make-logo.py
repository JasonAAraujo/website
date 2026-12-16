# The IdEA logo: "Id" over "EA" in a heavy geometric typeface (Montserrat ExtraBold), each letter
# tilted a little, the A turned on its side, the d italic (house style). After the owner's sketch.
# Writes the logo files as plain shapes (no font needed to show them):
#   src/assets/brand/idea-mark{,-black,-white}.svg   the mark alone (ink blue, black, white)
#   src/assets/brand/idea-lockup.{es,en}{,-black}.svg the mark with the full name, for print
#   public/favicon.svg                                the browser-tab icon (white mark on ink blue)
# Run from the repository root:  pip install fonttools  then  python3 scripts/brand/make-logo.py
# then make the PNG icons:  node scripts/brand/favicons.mjs
# The fonts (open licence, from Google Fonts) are downloaded once into scripts/brand/.fonts/.
import math, os, urllib.request
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

INK_BLUE, BLACK, WHITE = '#1C2B4A', '#111111', '#FFFFFF'
FONTS = {
    'mark':        'https://fonts.gstatic.com/s/montserrat/v31/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCvr70w-.ttf',
    'mark-italic': 'https://fonts.gstatic.com/s/montserrat/v31/JTUFjIg1_i6t8kCHKm459Wx7xQYXK0vOoz6jqyR6aX8.ttf',
    'name':        'https://fonts.gstatic.com/s/intertight/v9/NGSnv5HMAFg6IuGlBNMjxJEL2VmU3NS7Z2mj0QiqXA.ttf',
}
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, '.fonts'), exist_ok=True)
font = {}
for key, link in FONTS.items():
    path = os.path.join(here, '.fonts', key + '.ttf')
    if not os.path.exists(path): urllib.request.urlretrieve(link, path)
    font[key] = TTFont(path)

def outline(key, ch, matrix):
    """Path of one letter after an affine matrix (a, b, c, d, e, f), and its bounding box."""
    f = font[key]; gs = f.getGlyphSet(); g = gs[f.getBestCmap()[ord(ch)]]
    sp = SVGPathPen(gs, lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); g.draw(TransformPen(sp, matrix))
    bp = BoundsPen(gs); g.draw(TransformPen(bp, matrix))
    return sp.getCommands(), bp.bounds

def placed(key, ch, size, degrees):
    """A letter at `size` per em, turned `degrees` clockwise about its own centre, centred on 0,0."""
    upm = font[key]['head'].unitsPerEm; s = size / upm
    _, (x0, y0, x1, y1) = outline(key, ch, (s, 0, 0, -s, 0, 0))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = math.radians(degrees); co, si = math.cos(r), math.sin(r)
    # move centre to 0,0, then rotate (y points down in SVG, so positive = clockwise)
    m = (s * co, s * si, s * si, -s * co, -cx * co + cy * si, -cx * si - cy * co)
    return outline(key, ch, m)

def shift(d, dx, dy):
    return f'<path transform="translate({dx:.1f} {dy:.1f})" d="{d}"/>'

# The letters and their tilts (degrees, clockwise). Gaps are in drawing units (cap height = 210).
SIZE = 300
LETTERS = [('I', 'mark', 2.0), ('d', 'mark-italic', 2.0), ('E', 'mark', -1.0), ('A', 'mark', -88.0)]
GAP_X_TOP, GAP_X_BOTTOM, GAP_Y = 20, 6, 16

def mark_paths():
    (dI, bI), (dd, bd), (dE, bE), (dA, bA) = [placed(k, ch, SIZE, deg) for ch, k, deg in LETTERS]
    w = lambda b: b[2] - b[0]; h = lambda b: b[3] - b[1]
    # top row: I then d, bottoms lined up; bottom row: E then A, centres lined up
    top_w = w(bI) + GAP_X_TOP + w(bd); bot_w = w(bE) + GAP_X_BOTTOM + w(bA)
    width = max(top_w, bot_w)
    top_h = max(h(bI), h(bd)); bot_h = max(h(bE), h(bA))
    x = (width - top_w) / 2; base = top_h
    out = [shift(dI, x - bI[0], base - bI[3]), shift(dd, x + w(bI) + GAP_X_TOP - bd[0], base - bd[3])]
    x = (width - bot_w) / 2; mid = top_h + GAP_Y + bot_h / 2
    out += [shift(dE, x - bE[0], mid - (bE[1] + bE[3]) / 2),
            shift(dA, x + w(bE) + GAP_X_BOTTOM - bA[0], mid - (bA[1] + bA[3]) / 2)]
    return out, width, top_h + GAP_Y + bot_h

paths, MW, MH = mark_paths()

def svg(viewbox, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="{label}">'
            f'<title>{label}</title>\n{body}\n</svg>\n')

def mark_group(colour, x=0, y=0, scale=1):
    return f'<g fill="{colour}" transform="translate({x:.1f} {y:.1f}) scale({scale})">\n' + '\n'.join(paths) + '\n</g>'

def write(path, text):
    with open(path, 'w') as f: f.write(text)
    print('wrote', path)

B = 'src/assets/brand/'
for suffix, colour in [('', INK_BLUE), ('-black', BLACK), ('-white', WHITE)]:
    write(f'{B}idea-mark{suffix}.svg', svg(f'-4 -4 {MW + 8:.0f} {MH + 8:.0f}', mark_group(colour), 'IdEA'))

# Mark with the full name in two lines beside it (Inter Tight SemiBold, as the site's headings).
def text_path(t, size, x, y):
    f = font['name']; s = size / f['head'].unitsPerEm; gs = f.getGlyphSet(); cmap = f.getBestCmap()
    out = []
    for ch in t:
        g = cmap[ord(ch)]
        sp = SVGPathPen(gs, lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); gs[g].draw(TransformPen(sp, (s, 0, 0, -s, x, y)))
        out.append(sp.getCommands()); x += f['hmtx'][g][0] * s - 0.005 * size
    return ' '.join(out), x

NAMES = {'es': ('Instituto de Estudios', 'Avanzados de Montevideo'),
         'en': ('Institute for Advanced', 'Studies of Montevideo')}
for lang, (l1, l2) in NAMES.items():
    for suffix, colour in [('', INK_BLUE), ('-black', BLACK)]:
        size = MH * 0.2; x0 = MW + MH * 0.22
        p1, e1 = text_path(l1, size, x0, MH * 0.47); p2, e2 = text_path(l2, size, x0, MH * 0.47 + size * 1.3)
        body = mark_group(colour) + f'\n<path fill="{colour}" d="{p1} {p2}"/>'
        write(f'{B}idea-lockup.{lang}{suffix}.svg', svg(f'-4 -4 {max(e1, e2) + 8:.0f} {MH + 8:.0f}', body, 'IdEA · ' + l1 + ' ' + l2))

# Browser-tab icon: white mark on an ink-blue rounded square, mark as large as it stays clear.
side = max(MW, MH) / 0.80
body = (f'<rect width="{side:.0f}" height="{side:.0f}" rx="{side * 0.16:.0f}" fill="{INK_BLUE}"/>\n'
        + mark_group(WHITE, (side - MW) / 2, (side - MH) / 2))
write('public/favicon.svg', svg(f'0 0 {side:.0f} {side:.0f}', body, 'IdEA'))
