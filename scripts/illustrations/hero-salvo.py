# Run: python3 scripts/illustrations/hero-salvo.py src/assets/illustrations/hero-salvo.svg
# Palacio Salvo, one-point perspective; same animation classes as the arches drawing:
# ia-c construction, ia-f plaza, ia-a building outlines, ia-d details, ia-t labels.
import math, sys
W, H = 2100, 900
HZ, VX = 748, 1450           # horizon height and vanishing point (to the right of the building)
DD = 1000.0                  # depth scale
INK, BG = "#111111", "#F4F4F0"
out = []
def P(x, y, z):              # world point -> screen
    s = 1 / (1 + z / DD); return (VX + (x - VX) * s, HZ + (y - HZ) * s)
def d_of(pts, close=False):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return d + (" Z" if close else "")
def path(d, cls, op, w=1.0, fill="none"):
    out.append(f'<path d="{d}" pathLength="1" class="{cls}" fill="{fill}" stroke="{INK}" stroke-opacity="{op}" stroke-width="{w}"></path>')
def line(a, b, cls, op, w=1.0): path(d_of([P(*a), P(*b)]), cls, op, w)

A, WA, DT = .9, 1.5, .5      # outline opacity/width, detail opacity

def box(x0, x1, ytop, ybot, z0, z1, floors=0, xbays=(), zbays=0):
    """Front face at z0 and right side face (visible, as the vanishing point is to the right)."""
    front = [P(x0, ybot, z0), P(x0, ytop, z0), P(x1, ytop, z0), P(x1, ybot, z0)]
    side = [P(x1, ybot, z0), P(x1, ytop, z0), P(x1, ytop, z1), P(x1, ybot, z1)]
    path(d_of(side, True), "ia-a", A, WA, BG); path(d_of(front, True), "ia-a", A, WA, BG)
    for i in range(1, floors):
        y = ybot + (ytop - ybot) * i / floors
        line((x0, y, z0), (x1, y, z0), "ia-d", .3); line((x1, y, z0), (x1, y, z1), "ia-d", .3)
    for x in xbays: line((x, ybot, z0), (x, ytop, z0), "ia-d", DT)
    for i in range(1, zbays):
        z = z0 + (z1 - z0) * i / zbays; line((x1, ybot, z), (x1, ytop, z), "ia-d", DT)

# 1. Construction
path(f"M0 {HZ} L{W} {HZ}", "ia-c", .35)
path(f"M{VX-14} {HZ} L{VX+14} {HZ} M{VX} {HZ-14} L{VX} {HZ+14}", "ia-c", .6, 1.2)
for x in (0, 2100): path(f"M{x} 860 L{VX} {HZ}", "ia-c", .3)
for x in (640, 1160): path(d_of([(x, 760), (VX, HZ)]), "ia-c", .3)      # base edges of the block
path(d_of([(640, 40), (VX, HZ)]), "ia-c", .15)                            # a ray from the top

# 2. Plaza paving
for k in range(-9, 15):
    x0 = VX + k * 170
    path(f"M{x0} 900 L{VX + (x0 - VX) * 0.06:.1f} {HZ + (900 - HZ) * 0.06:.1f}", "ia-f", .32)
for i in range(0, 9):
    y = HZ + (900 - HZ) / (1 + 0.6 * i)
    path(f"M0 {y:.1f} L{W} {y:.1f}", "ia-f", .32)

# 3-4. The building, from back to front so nearer parts hide what is behind them
cx, zb = 900, 820            # centre of the front, depth of the block
zc = zb / 2                  # centre in depth
def zs(h): return zc - h, zc + h
# antenna, lantern, dome
dz0, _ = zs(48)
path(d_of([P(cx, -200, dz0), P(cx, -250, dz0)]), "ia-d", .7, 1.2)
line((cx - 8, -232, dz0), (cx + 8, -232, dz0), "ia-d", .7)
box(cx - 9, cx + 9, -200, -176, dz0, dz0 + 18)
def dome(cxw, ybase, h, rw, z):
    pts = [P(cxw - rw * math.cos(t), ybase - h * math.sin(t), z) for t in [i * math.pi / 24 for i in range(25)]]
    path(d_of(pts), "ia-a", A, WA, BG)
    # ribs
    for f in (-0.5, 0, 0.5):
        pts = [P(cxw + rw * f * math.cos(t), ybase - h * math.sin(t), z) for t in [i * math.pi / 24 for i in range(13)]]
        path(d_of(pts), "ia-d", DT)
dome(cx, -80, 98, 50, dz0)
line((cx - 56, -80, dz0), (cx + 56, -80, dz0), "ia-a", A, WA)
# small tower
a, b = zs(42); box(cx - 42, cx + 42, -80, -5, a, b, floors=2, xbays=(cx - 14, cx + 14), zbays=2)
# four semicircular turrets around the drum: back ones first
def turret(x, z):
    r, ytop, ybot = 24, -10, 150
    l, rr = P(x - r, ybot, z), P(x + r, ybot, z); lt, rt = P(x - r, ytop, z), P(x + r, ytop, z)
    top = [P(x - r * math.cos(t), ytop - 30 * math.sin(t), z) for t in [i * math.pi / 16 for i in range(17)]]
    path(d_of([l, lt] + top[1:-1] + [rt, rr]), "ia-a", A, WA, BG)
    path(d_of([P(x, ybot, z), P(x, ytop - 6, z)]), "ia-d", DT)
    path(d_of([P(x, ytop - 30, z), P(x, ytop - 48, z)]), "ia-d", DT)
for (dx, dzf) in ((-95, 95), (95, 95)): turret(cx + dx, zc + dzf)
a, b = zs(80); box(cx - 80, cx + 80, 0, 150, a, b, floors=2, xbays=(cx - 40, cx, cx + 40), zbays=3)
line((cx - 90, 0, a - 10), (cx + 90, 0, a - 10), "ia-a", A, WA)
for (dx, dzf) in ((-95, -95), (95, -95)): turret(cx + dx, zc + dzf)
# tower, floors 11-16
a, b = zs(125); box(cx - 125, cx + 125, 150, 470, a, b, floors=7, xbays=(cx - 80, cx - 40, cx, cx + 40, cx + 80), zbays=5)
line((cx - 137, 150, a - 12), (cx + 137, 150, a - 12), "ia-a", A, WA)
line((cx + 137, 150, a - 12), (cx + 137, 150, b), "ia-a", A, WA)
# main block with its arcade
x0, x1 = 640, 1160
box(x0, x1, 470, 760, 0, zb, floors=11, xbays=(700, 760, 820, 980, 1040, 1100), zbays=8)
for (pa, pb) in (((x0 - 14, 470, -14), (x1 + 14, 470, -14)), ((x1 + 14, 470, -14), (x1 + 14, 470, zb))):
    line(pa, pb, "ia-a", A, WA)
line((x0, 702, 0), (x1, 702, 0), "ia-a", A, WA); line((x1, 702, 0), (x1, 702, zb), "ia-a", A, WA)
n = 9; bay = (x1 - x0) / n
for i in range(n):                                       # front arcade
    a0, a1 = x0 + i * bay + 6, x0 + (i + 1) * bay - 6; r = (a1 - a0) / 2; c = (a0 + a1) / 2
    pts = [P(a0, 760, 0), P(a0, 736, 0)] + [P(c - r * math.cos(t), 736 - r * math.sin(t), 0) for t in [j * math.pi / 16 for j in range(1, 16)]] + [P(a1, 736, 0), P(a1, 760, 0)]
    path(d_of(pts), "ia-a", A, WA)
m = 12; zbay = zb / m
for i in range(m):                                       # side arcade, receding
    a0, a1 = i * zbay + 8, (i + 1) * zbay - 8; r = (a1 - a0) / 2; c = (a0 + a1) / 2
    pts = [P(x1, 760, a0), P(x1, 736, a0)] + [P(x1, 736 - r * 0.85 * math.sin(t), c - r * math.cos(t)) for t in [j * math.pi / 16 for j in range(1, 16)]] + [P(x1, 736, a1), P(x1, 760, a1)]
    path(d_of(pts), "ia-a", A, WA)

T = 'font-family="IBM Plex Mono, monospace" font-size="20" fill="#111111" fill-opacity="0.6"'
out.append(f'<text class="ia-t" x="24" y="{HZ-14}" {T}>LÍNEA DE HORIZONTE</text>')
out.append(f'<text class="ia-t" x="{VX+22}" y="{HZ-18}" {T}>PV</text>')
out.append(f'<text class="ia-t" x="2076" y="56" text-anchor="end" {T}>PALACIO SALVO · 1928</text>')
svg = (f'<svg width="100%" height="100%" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" '
       f'aria-label="Dibujo en perspectiva del Palacio Salvo que se dibuja a sí mismo" style="display: block">'
       f'<rect width="{W}" height="{H}" fill="{BG}"></rect>' + "".join(out) + '</svg>')
open(sys.argv[1], "w").write(svg + "\n")
