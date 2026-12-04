# Run: python3 scripts/illustrations/hero-salvo.py src/assets/illustrations/hero-salvo.svg
# Palacio Salvo: the crown of the tower, in three-point perspective, seen from below at a corner.
# Animation classes as in the original drawing: ia-c construction, ia-f square shaft,
# ia-a round tower / turrets / domes, ia-d details, ia-t labels.
# Forms: square shaft with four corbelled corner turrets (balconies, arched windows, wavy
# cornice, ribbed dome with dormers); above, a round tower with a crown of eight continuous
# semicircular arches, levels of arched windows and balconies, an upper ring of arches,
# a ribbed, slightly pointed dome and the pointed lantern.
import math, sys
W, H = 2100, 900
INK, BG = "#111111", "#F4F4F0"
# ---------------------------------------------------------------- camera
DIST, YAW, EYE, AIM = 92.0, math.radians(31), 1.0, 30.0
C = (DIST * math.cos(YAW), DIST * math.sin(YAW), EYE)
f0 = (-math.cos(YAW), -math.sin(YAW), 0.0)
R = (f0[1], -f0[0], 0.0)
pt = math.atan2(AIM - EYE, DIST)
FW = (f0[0] * math.cos(pt), f0[1] * math.cos(pt), math.sin(pt))
UP = (-f0[0] * math.sin(pt), -f0[1] * math.sin(pt), math.cos(pt))
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def norm(x, y, z):
    v = (x - C[0], y - C[1], z - C[2]); zc = dot(v, FW); return (dot(v, R) / zc, dot(v, UP) / zc)
TOP_Z, LOW_Z = 57.6, 5.6                          # spire tip and turret pendants
ny_top, ny_low = norm(0, 0, TOP_Z)[1], norm(9, 9, LOW_Z)[1]
F = (770 - 40) / (ny_top - ny_low); CY = 40 + F * ny_top
CX = 1050 - F * norm(0, 0, 30)[0]
def P(x, y, z):
    u, v = norm(x, y, z); return (CX + F * u, CY - F * v)
def VPdir(d):
    zc = dot(d, FW); return (CX + F * dot(d, R) / zc, CY - F * dot(d, UP) / zc)
def facing(x, y, z, nx, ny, nz=0.0): return (x - C[0]) * nx + (y - C[1]) * ny + (z - C[2]) * nz < 0
# ---------------------------------------------------------------- drawing helpers
out = []
def d_of(pts, close=False): return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + (" Z" if close else "")
def path(d, cls, op, w=1.0, fill="none"):
    out.append(f'<path d="{d}" pathLength="1" class="{cls}" fill="{fill}" stroke="{INK}" stroke-opacity="{op}" stroke-width="{w}"></path>')
def poly(p3, cls, op, w=1.0, fill="none", close=False): path(d_of([P(*q) for q in p3], close), cls, op, w, fill)
def hull(pts):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in pts))
    def half(seq):
        h = []
        for q in seq:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (q[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0]) <= 0: h.pop()
            h.append(q)
        return h
    lo, up = half(pts), half(pts[::-1]); return lo[:-1] + up[:-1]
def circ(cx, cy, r, z, n=64): return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
def solid(circles, cls, op, w):          # outline of a round solid given by stacked circles
    pts = []
    for (cx, cy, r, z) in circles: pts += [P(*q) for q in circ(cx, cy, r, z)]
    path(d_of(hull(pts), True), cls, op, w, BG)
def visible_runs(samples, cls, op, w=1.0):   # samples: (point3, normal); draws the parts that face us
    run = []
    for (q, n) in samples:
        if facing(*q, *n): run.append(q)
        else:
            if len(run) > 1: poly(run, cls, op, w)
            run = []
    if len(run) > 1: poly(run, cls, op, w)
def ring(cx, cy, r, z, cls, op, w=1.0):
    visible_runs([((cx + r * math.cos(t), cy + r * math.sin(t), z), (math.cos(t), math.sin(t), 0)) for t in [2 * math.pi * i / 160 for i in range(161)]], cls, op, w)
def on_cyl(cx, cy, r, t, z): return (cx + r * math.cos(t), cy + r * math.sin(t), z)
def arch_on_cyl(cx, cy, r, t, half, z0, zs, cls, op, w=1.0, rise=None):
    """An arched opening on a cylinder: jambs from z0 to zs, semicircular head."""
    if not facing(*on_cyl(cx, cy, r, t, z0), math.cos(t), math.sin(t)): return
    rise = rise if rise is not None else r * half
    pts = [on_cyl(cx, cy, r, t - half, z0), on_cyl(cx, cy, r, t - half, zs)]
    pts += [on_cyl(cx, cy, r, t - half * math.cos(u), zs + rise * math.sin(u)) for u in [math.pi * j / 16 for j in range(1, 16)]]
    pts += [on_cyl(cx, cy, r, t + half, zs), on_cyl(cx, cy, r, t + half, z0)]
    poly(pts, cls, op, w)
def balusters(cx, cy, r, z0, z1, n, cls, op):
    for i in range(n):
        t = 2 * math.pi * i / n
        if facing(*on_cyl(cx, cy, r, t, z0), math.cos(t), math.sin(t)): poly([on_cyl(cx, cy, r, t, z0), on_cyl(cx, cy, r, t, z1)], cls, op)
def dome(cx, cy, r, z0, h, ribs, cls, op, w, rib_op, pointed=0.0):
    """Ribbed dome; 'pointed' > 0 sharpens the top. Returns the height of its top."""
    def prof(u):                         # u from 0 (base) to 1 (top)
        a = u * math.pi / 2; return r * math.cos(a) ** (1 + pointed), z0 + h * math.sin(a)
    rings = [prof(j / 14) for j in range(15)]
    solid([(cx, cy, rr, zz) for rr, zz in rings], cls, op, w)
    for k in range(ribs):
        t = 2 * math.pi * k / ribs
        visible_runs([(on_cyl(cx, cy, rr, t, zz), (math.cos(t), math.sin(t), 0.3)) for rr, zz in [prof(j / 20) for j in range(21)]], "ia-d", rib_op)
    return z0 + h

A, WA, DT = .9, 1.5, .5
cam_ang = math.atan2(C[1], C[0])
# ---------------------------------------------------------------- 1. construction
vl, vr = VPdir((1, 0, 0)), VPdir((0, 1, 0))
hy = (vl[1] + vr[1]) / 2
path(f"M0 {hy:.1f} L{W} {hy:.1f}", "ia-c", .35)
for v in (vl, vr):
    if 0 < v[0] < W: path(f"M{v[0]-14:.1f} {v[1]:.1f} L{v[0]+14:.1f} {v[1]:.1f} M{v[0]:.1f} {v[1]-14:.1f} L{v[0]:.1f} {v[1]+14:.1f}", "ia-c", .6, 1.2)
S = 9.0
for (x, y) in ((S, S), (S, -S), (-S, S)):
    for z in (25.0,):
        a = P(x, y, z)
        if not (x == -S): path(d_of([a, vl]), "ia-c", .22)
        if not (y == -S): path(d_of([a, vr]), "ia-c", .22)
    path(d_of([P(x, y, -6), P(x, y, 160)]), "ia-c", .14)
path(d_of([P(0, 0, -6), P(0, 0, 160)]), "ia-c", .18)

# ---------------------------------------------------------------- 2. the round tower, from the top down
RR = 6.8                                    # radius of the round tower
ZB, ZA = 24.6, 26.6                         # base of the round tower, springing of the crown of arches
ZC = 37.0                                   # cornice of the main round level
RU, ZU0, ZU1 = 6.0, 37.8, 43.2              # upper ring of arches under the dome
ZD = 44.2                                   # base of the main dome
# lantern: a slim pointed spire with six facets
ZS = ZD + 7.0
base = [(1.25 * math.cos(math.pi * k / 3 + cam_ang), 1.25 * math.sin(math.pi * k / 3 + cam_ang), ZS + 0.6) for k in range(6)]
path(d_of(hull([P(*q) for q in base] + [P(0, 0, TOP_Z)]), True), "ia-a", A, WA, BG)
for q in base:
    if facing(q[0], q[1], q[2], q[0], q[1], 0.2): poly([q, (0, 0, TOP_Z)], "ia-d", DT)
solid([(0, 0, 1.5, ZS), (0, 0, 1.5, ZS + 0.6)], "ia-a", A, WA)
# main dome: ribbed, slightly pointed
dome(0, 0, RU + 0.2, ZD, 7.0, 16, "ia-a", A, WA, DT, pointed=0.35)
for z in (ZD + 2.2, ZD + 4.4):               # rows of small round openings between the ribs
    for k in range(16):
        t = 2 * math.pi * (k + 0.5) / 16; rr = (RU + 0.2) * math.cos(math.asin((z - ZD) / 7.0)) ** 1.35
        q = on_cyl(0, 0, rr, t, z)
        if facing(*q, math.cos(t), math.sin(t), 0.3):
            poly([on_cyl(0, 0, rr, t + .045 * math.cos(2 * math.pi * j / 10), z + .35 * math.sin(2 * math.pi * j / 10)) for j in range(11)], "ia-d", .45)
# upper ring: cornice, arches
solid([(0, 0, RU + 0.6, ZU1), (0, 0, RU + 0.6, ZD)], "ia-a", A, WA)
solid([(0, 0, RU, ZU0), (0, 0, RU, ZU1)], "ia-a", A, WA)
ring(0, 0, RU + 0.6, ZU1, "ia-a", A, 1.2)
for k in range(12): arch_on_cyl(0, 0, RU, 2 * math.pi * (k + .5) / 12, math.pi / 12 * .62, ZU0 + .4, ZU1 - 2.0, "ia-a", A, 1.1, rise=1.1)
# main round level: cornice with balcony, levels of arched windows, crown of eight arches
solid([(0, 0, RR + 0.7, ZC), (0, 0, RR + 0.7, ZU0)], "ia-a", A, WA)
solid([(0, 0, RR, ZB), (0, 0, RR, ZC)], "ia-a", A, WA)
ring(0, 0, RR + 0.7, ZC, "ia-a", A, 1.2)
balusters(0, 0, RR + 0.7, ZU0, ZU0 + 1.0, 72, "ia-d", .28)
ring(0, 0, RR + 0.7, ZU0 + 1.0, "ia-d", .5)
for zb in (32.4,):                           # balcony between the two window levels
    ring(0, 0, RR + .45, zb, "ia-d", .6, 1.1); ring(0, 0, RR + .45, zb + .9, "ia-d", .45)
    balusters(0, 0, RR + .45, zb, zb + .9, 80, "ia-d", .25)
for k in range(16):
    t = 2 * math.pi * (k + .5) / 16
    arch_on_cyl(0, 0, RR, t, math.pi / 16 * .45, 29.4, 31.2, "ia-d", .6)
    arch_on_cyl(0, 0, RR, t, math.pi / 16 * .45, 33.8, 35.6, "ia-d", .6)
half8 = math.pi / 8
for k in range(8):                           # the crown of eight continuous semicircular arches
    t = 2 * math.pi * k / 8 + math.pi / 8
    for (rr, off) in ((RR + .25, 0.0), (RR, -.45)):
        rise = RR * half8 * .95 + off
        visible_runs([(on_cyl(0, 0, rr, t - half8 * math.cos(u), ZA + rise * math.sin(u)), (math.cos(t - half8 * math.cos(u)), math.sin(t - half8 * math.cos(u)), 0)) for u in [math.pi * j / 24 for j in range(25)]], "ia-a" if off == 0 else "ia-d", A if off == 0 else .5, 1.3 if off == 0 else 1.0)
    # a round window in each arch
    oc = [(on_cyl(0, 0, RR, t + .1 * math.cos(2 * math.pi * j / 20), ZA + 1.25 + .65 * math.sin(2 * math.pi * j / 20)), (math.cos(t), math.sin(t), 0)) for j in range(21)]
    visible_runs(oc, "ia-d", .55)
ring(0, 0, RR + .25, ZA, "ia-a", A, 1.2)

# ---------------------------------------------------------------- 3. the square shaft (floors 11-18)
def faces():
    return [(nx, ny) for (nx, ny) in ((1, 0), (0, 1), (-1, 0), (0, -1)) if facing(nx * S, ny * S, 12, nx, ny)]
def face(nx, ny, s, z0, z1):
    a, b = ((nx * s, -s), (nx * s, s)) if nx else ((-s, ny * s), (s, ny * s))
    return [(a[0], a[1], z0), (a[0], a[1], z1), (b[0], b[1], z1), (b[0], b[1], z0)]
for (nx, ny) in faces():
    q = face(nx, ny, S + .7, ZB - .2, ZB + 1.2)                # balustrade above the shaft's cornice
    poly(q, "ia-f", .8, 1.1, BG, True)
    for i in range(1, 30):
        u = i / 30; poly([(q[0][0] + (q[3][0] - q[0][0]) * u, q[0][1] + (q[3][1] - q[0][1]) * u, ZB - .2), (q[0][0] + (q[3][0] - q[0][0]) * u, q[0][1] + (q[3][1] - q[0][1]) * u, ZB + 1.2)], "ia-d", .35)
for (nx, ny) in faces():
    poly(face(nx, ny, S, -8, 23.4), "ia-f", A, WA, BG, True)
    poly(face(nx, ny, S + .9, 23.4, ZB - .2), "ia-f", A, WA, BG, True)
    q = face(nx, ny, S, -8, 23.4)
    def at(u, z): return (q[0][0] + (q[3][0] - q[0][0]) * u, q[0][1] + (q[3][1] - q[0][1]) * u, z)
    for z in (5.0, 14.0): poly([at(0, z), at(1, z)], "ia-d", .4)                       # string courses
    for u in (0.36, 0.64): poly([at(u, -8), at(u, 22.6)], "ia-d", DT)                 # pilasters
    for c in (0.44, 0.56):                                                           # tall arched windows
        for (z0, z1) in ((-4, -1.2), (0, 3.4), (6.2, 9.6), (10.4, 12.8), (15, 18.4), (19.2, 21.6)):
            r = .035; poly([at(c - r, z0), at(c - r, z1)] + [at(c - r * math.cos(math.pi * j / 10), z1 + .7 * math.sin(math.pi * j / 10)) for j in range(1, 10)] + [at(c + r, z1), at(c + r, z0)], "ia-d", DT)
        for z in (6.0, 15.0): poly([at(c - .06, z), at(c + .06, z)], "ia-d", .75, 1.6)  # small balconies
    # big arch framing the top floors, as on the photos
    poly([at(.3, 13.6), at(.3, 19.0)] + [at(.5 - .2 * math.cos(math.pi * j / 24), 19.0 + 3.6 * math.sin(math.pi * j / 24)) for j in range(1, 24)] + [at(.7, 19.0), at(.7, 13.6)], "ia-d", .55)

# ---------------------------------------------------------------- 4. corner turrets (back to front)
TR = 3.1
def turret(cx, cy):
    t_out = math.atan2(cy, cx)
    # top down: finial, dome with dormers, wavy cornice, drum, balcony, corbel
    zc, zd = 20.2, 21.0
    top = dome(cx, cy, TR, zd, 4.4, 12, "ia-a", A, WA, DT, pointed=0.25)
    poly([(cx, cy, top), (cx, cy, top + .9)], "ia-d", .7, 1.2)
    for k in range(6):                                            # dormer windows at the dome's foot
        t = t_out + (k - 2.5) * math.pi / 5
        arch_on_cyl(cx, cy, TR * .97, t, .16, zd + .3, zd + 1.0, "ia-d", .6, rise=.45)
    solid([(cx, cy, TR + .45, zc), (cx, cy, TR + .45, zd)], "ia-a", A, WA)
    samples = []
    for i in range(161):                                          # wavy cornice: a scalloped edge
        t = 2 * math.pi * i / 160; rr = TR + .45 + .12 * math.cos(16 * t)
        samples.append(((cx + rr * math.cos(t), cy + rr * math.sin(t), zc), (math.cos(t), math.sin(t), 0)))
    visible_runs(samples, "ia-a", A, 1.2)
    solid([(cx, cy, TR, 11.2), (cx, cy, TR, zc)], "ia-a", A, WA)
    for k in range(8):                                            # arched windows and colonnettes
        t = t_out + (k - 3.5) * math.pi / 6
        arch_on_cyl(cx, cy, TR, t, .15, 12.4, 14.0, "ia-d", .6, rise=.42)
        arch_on_cyl(cx, cy, TR, t, .15, 16.6, 18.6, "ia-d", .6, rise=.42)
        tc = t + math.pi / 12
        if facing(*on_cyl(cx, cy, TR, tc, 12), math.cos(tc), math.sin(tc)):
            poly([on_cyl(cx, cy, TR + .05, tc, 11.6), on_cyl(cx, cy, TR + .05, tc, zc - .2)], "ia-d", .45)
    for (zb, rb) in ((15.2, TR + .55),):                          # small round balcony ring
        ring(cx, cy, rb, zb, "ia-d", .65, 1.1); ring(cx, cy, rb, zb + .8, "ia-d", .45)
        balusters(cx, cy, rb, zb, zb + .8, 56, "ia-d", .25)
    # balcony around the foot of the turret, with balusters
    solid([(cx, cy, TR + .9, 10.4), (cx, cy, TR + .9, 11.6)], "ia-a", A, WA)
    balusters(cx, cy, TR + .9, 10.4, 11.6, 64, "ia-d", .28)
    ring(cx, cy, TR + .9, 11.6, "ia-a", A, 1.1)
    # stepped corbel tapering down to a pendant
    steps = [(TR + .9, 10.4), (TR + .9, 10.0), (TR + .2, 9.9), (TR + .2, 9.3), (TR - .6, 9.2), (TR - .6, 8.4), (1.5, 8.3), (1.1, 7.1), (.75, 6.3), (.45, LOW_Z)]
    solid([(cx, cy, r, z) for r, z in steps], "ia-a", A, WA)
    for r, z in steps[1:-1]: ring(cx, cy, r, z, "ia-d", .55)

corners = sorted([(S, S), (S, -S), (-S, S), (-S, -S)], key=lambda c: -math.hypot(C[0] - c[0], C[1] - c[1]))
for (cx, cy) in corners:
    if (cx, cy) != (-S, -S): turret(cx, cy)

# ---------------------------------------------------------------- labels
T = 'font-family="IBM Plex Mono, monospace" font-size="20" fill="#111111" fill-opacity="0.6"'
out.append(f'<text class="ia-t" x="24" y="{hy-14:.0f}" {T}>LÍNEA DE HORIZONTE</text>')
for v in (vl, vr):
    if 40 < v[0] < W - 60: out.append(f'<text class="ia-t" x="{v[0]+18:.0f}" y="{v[1]-18:.0f}" {T}>PV</text>')
out.append(f'<text class="ia-t" x="2076" y="56" text-anchor="end" {T}>PALACIO SALVO · 1928</text>')
svg = (f'<svg width="100%" height="100%" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" '
       f'aria-label="Dibujo en perspectiva de la torre del Palacio Salvo que se dibuja a sí mismo" style="display: block">'
       f'<rect width="{W}" height="{H}" fill="{BG}"></rect>' + "".join(out) + '</svg>')
open(sys.argv[1], "w").write(svg + "\n")
print("F", round(F), "horizon", round(hy), "VPs", [round(c) for c in vl], [round(c) for c in vr], "paths", len(out), "bytes", len(svg))
