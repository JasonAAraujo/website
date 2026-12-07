# Run: python3 scripts/illustrations/hero-salvo.py src/assets/illustrations
# (writes hero-salvo.es.svg and hero-salvo.en.svg: the labels are in each language)
# Palacio Salvo: the crown of the tower, in perspective, seen from below.
# Proportions measured from a daytime reference photo (1 m ~ 46 px there; z = 0 at the
# great balcony above the square shaft). Animation classes as before: ia-c construction,
# ia-f square parts, ia-a round parts and outlines, ia-d details, ia-t labels.
import math, sys
W, H = 2100, 900
INK, BG = "#111111", "#F4F4F0"
# ---------------------------------------------------------------- camera
DIST, YAW, EYE, AIM = 190.0, math.radians(16), -7.0, 12.0
C = (DIST * math.cos(YAW), DIST * math.sin(YAW), EYE)
f0 = (-math.cos(YAW), -math.sin(YAW), 0.0)
R = (f0[1], -f0[0], 0.0)
pt = math.atan2(AIM - EYE, DIST)
FW = (f0[0] * math.cos(pt), f0[1] * math.cos(pt), math.sin(pt))
UP = (-f0[0] * math.sin(pt), -f0[1] * math.sin(pt), math.cos(pt))
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def norm(x, y, z):
    v = (x - C[0], y - C[1], z - C[2]); zc = dot(v, FW); return (dot(v, R) / zc, dot(v, UP) / zc)
TOP_Z = 29.4
hz_n = -dot((1, 0, 0), UP) / 1                                  # placeholder, replaced below
def dirn(d):
    zc = dot(d, FW); return (dot(d, R) / zc, dot(d, UP) / zc)
ny_top = norm(0, 0, TOP_Z)[1]; ny_hz = dirn((-1, 0, 0))[1]
F = (850 - 40) / (ny_top - ny_hz); CY = 40 + F * ny_top
CX = 1050 - F * norm(0, 0, 8)[0]
def P(x, y, z):
    u, v = norm(x, y, z); return (CX + F * u, CY - F * v)
def VPdir(d):
    u, v = dirn(d); return (CX + F * u, CY - F * v)
def facing(x, y, z, nx, ny, nz=0.0): return (x - C[0]) * nx + (y - C[1]) * ny + (z - C[2]) * nz < 0
# ---------------------------------------------------------------- helpers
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
def circ(cx, cy, r, z, n=48): return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
def solid(circles, cls, op, w, extra=()):
    pts = [P(*q) for q in extra]
    for (cx, cy, r, z) in circles: pts += [P(*q) for q in circ(cx, cy, r, z)]
    path(d_of(hull(pts), True), cls, op, w, BG)
def visible_runs(samples, cls, op, w=1.0):
    run = []
    for (q, n) in samples:
        if facing(*q, *n): run.append(q)
        else:
            if len(run) > 1: poly(run, cls, op, w)
            run = []
    if len(run) > 1: poly(run, cls, op, w)
def on_cyl(cx, cy, r, t, z): return (cx + r * math.cos(t), cy + r * math.sin(t), z)
def ring(cx, cy, r, z, cls, op, w=1.0, n=120):
    visible_runs([(on_cyl(cx, cy, r, t, z), (math.cos(t), math.sin(t), 0)) for t in [2 * math.pi * i / n for i in range(n + 1)]], cls, op, w)
def arch_on_cyl(cx, cy, r, t, half, z0, zs, cls, op, w=1.0, rise=None):
    if not facing(*on_cyl(cx, cy, r, t, (z0 + zs) / 2), math.cos(t), math.sin(t)): return
    rise = rise if rise is not None else r * half
    pts = [on_cyl(cx, cy, r, t - half, z0), on_cyl(cx, cy, r, t - half, zs)]
    pts += [on_cyl(cx, cy, r, t - half * math.cos(u), zs + rise * math.sin(u)) for u in [math.pi * j / 12 for j in range(1, 12)]]
    pts += [on_cyl(cx, cy, r, t + half, zs), on_cyl(cx, cy, r, t + half, z0)]
    poly(pts, cls, op, w)
def rect_on_cyl(cx, cy, r, t, half, z0, z1, cls, op):
    if not facing(*on_cyl(cx, cy, r, t, z0), math.cos(t), math.sin(t)): return
    poly([on_cyl(cx, cy, r, t - half, z0), on_cyl(cx, cy, r, t - half, z1), on_cyl(cx, cy, r, t + half, z1), on_cyl(cx, cy, r, t + half, z0)], cls, op, close=True)
def balusters(cx, cy, r, z0, z1, n, cls, op):
    for i in range(n):
        t = 2 * math.pi * i / n
        if facing(*on_cyl(cx, cy, r, t, z0), math.cos(t), math.sin(t)): poly([on_cyl(cx, cy, r, t, z0), on_cyl(cx, cy, r, t, z1)], cls, op)
def dome(cx, cy, prof, ribs, cls, op, w, rib_op, n=16):
    rings = [prof(j / n) for j in range(n + 1)]
    solid([(cx, cy, rr, zz) for rr, zz in rings], cls, op, w)
    for k in range(ribs):
        t = 2 * math.pi * k / ribs
        visible_runs([(on_cyl(cx, cy, rr, t, zz), (math.cos(t), math.sin(t), .3)) for rr, zz in [prof(j / 20) for j in range(21)]], "ia-d", rib_op)
# square prisms
def faces(s):
    return [(nx, ny) for (nx, ny) in ((1, 0), (0, 1), (-1, 0), (0, -1)) if facing(nx * s, ny * s, 0, nx, ny)]
def face(nx, ny, s, z0, z1, a=None):
    a = s if a is None else a
    p, q = ((nx * s, -a), (nx * s, a)) if nx else ((-a, ny * s), (a, ny * s))
    if nx == 1 or ny == -1: p, q = p, q
    return [(p[0], p[1], z0), (p[0], p[1], z1), (q[0], q[1], z1), (q[0], q[1], z0)]
def prism(s, z0, z1, cls, op, w):
    for (nx, ny) in faces(s): poly(face(nx, ny, s, z0, z1), cls, op, w, BG, True)
def on_face(nx, ny, s, x, z):          # x measured along the face from its centre
    return (nx * s, x, z) if nx else (x, ny * s, z)
def arch_on_face(nx, ny, s, xc, hw, z0, zs, cls, op, w=1.0, rise=None):
    rise = hw if rise is None else rise
    pts = [on_face(nx, ny, s, xc - hw, z0), on_face(nx, ny, s, xc - hw, zs)]
    pts += [on_face(nx, ny, s, xc - hw * math.cos(u), zs + rise * math.sin(u)) for u in [math.pi * j / 12 for j in range(1, 12)]]
    pts += [on_face(nx, ny, s, xc + hw, zs), on_face(nx, ny, s, xc + hw, z0)]
    poly(pts, cls, op, w)
def rect_on_face(nx, ny, s, xc, hw, z0, z1, cls, op, w=1.0):
    poly([on_face(nx, ny, s, xc - hw, z0), on_face(nx, ny, s, xc - hw, z1), on_face(nx, ny, s, xc + hw, z1), on_face(nx, ny, s, xc + hw, z0)], cls, op, w, close=True)
def line_on_face(nx, ny, s, x0, x1, z, cls, op, w=1.0): poly([on_face(nx, ny, s, x0, z), on_face(nx, ny, s, x1, z)], cls, op, w)

A, WA, DT = .9, 1.5, .5
# ---------------------------------------------------------------- 1. construction
vx, vy = VPdir((-1, 0, 0)), VPdir((0, -1, 0))
hy = vx[1]
path(f"M0 {hy:.1f} L{W} {hy:.1f}", "ia-c", .35)
for v in (vx, vy):
    if 0 < v[0] < W: path(f"M{v[0]-14:.1f} {v[1]:.1f} L{v[0]+14:.1f} {v[1]:.1f} M{v[0]:.1f} {v[1]-14:.1f} L{v[0]:.1f} {v[1]+14:.1f}", "ia-c", .6, 1.2)
for (x, y) in ((9.3, 9.3), (9.3, -9.3)):
    for z in (0.0, 6.6):
        path(d_of([P(x, y, z), vx]), "ia-c", .2)
for (x, y) in ((9.3, 9.3), (-9.3, 9.3)):
    path(d_of([P(x, y, 0.0), vy]), "ia-c", .2)
for (x, y) in ((9.0, 9.0), (9.0, -9.0), (-9.0, 9.0)):
    path(d_of([P(x, y, -20), P(x, y, 140)]), "ia-c", .14)
path(d_of([P(0, 0, -20), P(0, 0, 140)]), "ia-c", .18)

# ---------------------------------------------------------------- 2. from the top down (we look up: lower parts hide the bottoms of higher ones)
# mast and the dome's flat top
poly([(0, 0, 27.9), (0, 0, TOP_Z)], "ia-d", .7, 1.2)
poly([(-.8, 0, 28.4), (.8, 0, 28.4)], "ia-d", .6)
solid([(0, 0, 1.4, 27.3), (0, 0, 1.4, 27.9)], "ia-a", A, WA)
# melon dome: broad, ribbed, flat on top
def melon(u):
    z = 23.7 + 3.7 * u
    return max(1.35, 5.05 * math.sqrt(max(0.0, 1 - u ** 1.7)) * (1 + .03 * math.sin(math.pi * u))), z
dome(0, 0, melon, 18, "ia-a", A, WA, DT)
# band of small arched windows at the foot of the dome, under arched hoods
solid([(0, 0, 4.95, 22.0), (0, 0, 4.95, 23.75)], "ia-a", A, WA)
for k in range(14):
    t = 2 * math.pi * (k + .5) / 14
    arch_on_cyl(0, 0, 4.95, t, math.pi / 14 * .95, 23.1, 23.1, "ia-a", A, 1.2, rise=.85)     # hoods, continuous
    arch_on_cyl(0, 0, 4.95, t, math.pi / 14 * .38, 22.2, 23.0, "ia-d", .6, rise=.38)
# balustraded balcony ring
solid([(0, 0, 5.4, 20.5), (0, 0, 5.4, 22.0)], "ia-a", A, WA)
balusters(0, 0, 5.4, 20.9, 21.8, 90, "ia-d", .3)
ring(0, 0, 5.4, 20.9, "ia-a", A, 1.1); ring(0, 0, 5.4, 21.85, "ia-d", .55)
# round tower: three floors, small windows, small round balconies
solid([(0, 0, 4.7, 15.5), (0, 0, 4.7, 20.5)], "ia-a", A, WA)
for k in range(10):
    t = 2 * math.pi * (k + .5) / 10
    for z in (17.0, 18.3, 19.5):
        rect_on_cyl(0, 0, 4.7, t, .075, z, z + .75, "ia-d", .55)
    if k % 2 == 0:
        bx, by = 4.95 * math.cos(t), 4.95 * math.sin(t)
        if facing(bx, by, 18.1, math.cos(t), math.sin(t)):
            solid([(bx, by, .55, 17.95), (bx, by, .55, 18.25)], "ia-d", .7, 1.0)
for z in (16.9, 18.15, 19.35): ring(0, 0, 4.7, z, "ia-d", .28)
# crown of eight continuous semicircular arches, each with a small arched window
RC, ZA = 6.1, 14.2
half8 = math.pi / 8
for k in range(8):
    t = 2 * math.pi * k / 8 + math.pi / 8 + YAW
    if not facing(*on_cyl(0, 0, RC, t, ZA), math.cos(t), math.sin(t)): continue
    rise = RC * half8 * 1.02
    pts = [on_cyl(0, 0, RC, t - half8 * math.cos(u), ZA + rise * math.sin(u)) for u in [math.pi * j / 24 for j in range(25)]]
    poly(pts, "ia-a", A, 1.4, BG, True)
    inner = [on_cyl(0, 0, RC, t - half8 * .78 * math.cos(u), ZA + rise * .78 * math.sin(u)) for u in [math.pi * j / 24 for j in range(25)]]
    poly(inner, "ia-d", .5)
    arch_on_cyl(0, 0, RC, t, half8 * .22, ZA + .1, ZA + 1.3, "ia-d", .65, rise=.42)
solid([(0, 0, RC, 13.8), (0, 0, RC, ZA)], "ia-a", A, WA)
# balustrade on top of the level of the "organ pipes"
SB = 7.4
prism(SB, 12.9, 13.8, "ia-f", A, 1.2)
for (nx, ny) in faces(SB):
    for i in range(1, 40):
        x = -SB + 2 * SB * i / 40; poly([on_face(nx, ny, SB, x, 12.95), on_face(nx, ny, SB, x, 13.75)], "ia-d", .3)
# the level with round bays hanging like organ pipes
SC = 7.1
prism(SC, 6.6, 12.9, "ia-f", A, WA)
for (nx, ny) in faces(SC):
    for xc in (-4.6, 0.0, 4.6):
        rect_on_face(nx, ny, SC, xc, .45, 10.6, 11.9, "ia-d", .5)
        rect_on_face(nx, ny, SC, xc, .45, 8.4, 9.7, "ia-d", .5)
    for xc in (-5.9, -3.3, 3.3, 5.9):
        cx, cy = on_face(nx, ny, SC + .25, xc, 0)[:2]
        solid([(cx, cy, .9, 8.3), (cx, cy, .9, 12.5)], "ia-a", A, WA)
        solid([(cx, cy, .9, 8.3)], "ia-a", A, WA, extra=[(cx, cy, 7.0)])          # pointed foot
        for z in (9.8, 11.2): ring(cx, cy, .9, z, "ia-d", .45)
        rect_on_cyl(cx, cy, .9, math.atan2(ny, nx), .35, 10.2, 11.0, "ia-d", .5)
# the wider two-storey level: three great arched bays per face
SA = 8.0
prism(SA + .35, 6.0, 6.6, "ia-f", A, WA)                                               # cornice
prism(SA, -0.0, 6.0, "ia-f", A, WA)
for (nx, ny) in faces(SA):
    for xc in (-3.0, 0.0, 3.0):
        arch_on_face(nx, ny, SA, xc, 1.35, 2.6, 4.3, "ia-d", .7, 1.1)                    # archivolt
        arch_on_face(nx, ny, SA, xc, 1.05, 2.6, 4.3, "ia-d", .4)
        arch_on_face(nx, ny, SA, xc, .42, 3.0, 4.5, "ia-d", .6, rise=.42)                 # window
        line_on_face(nx, ny, SA, xc - .65, xc + .65, 2.9, "ia-d", .8, 1.6)               # small balcony
        rect_on_face(nx, ny, SA, xc, .4, .4, 1.9, "ia-d", .55)
    line_on_face(nx, ny, SA, -SA, SA, 2.3, "ia-d", .35)
# corner turrets: pointed ribbed domes, dormers, two levels of windows with small balconies
TR = 2.3
def ogive(u):
    a = u * math.pi / 2
    return 2.2 * math.cos(a) ** 1.7 if u < 1 else 0.0, 8.2 + 3.5 * math.sin(a)
def turret(cx, cy):
    t_out = math.atan2(cy, cx)
    poly([(cx, cy, 11.7), (cx, cy, 12.6)], "ia-d", .7, 1.1)
    dome(cx, cy, ogive, 10, "ia-a", A, WA, DT, n=18)
    solid([(cx, cy, 2.2, 6.9), (cx, cy, 2.2, 8.25)], "ia-a", A, WA)                    # dormer zone
    for k in range(7):
        t = t_out + (k - 3) * math.pi / 5.5
        arch_on_cyl(cx, cy, 2.2, t, .11, 7.1, 7.7, "ia-d", .6, rise=.24)
    solid([(cx, cy, TR + .35, 6.4), (cx, cy, TR + .35, 6.9)], "ia-a", A, WA)           # cornice
    solid([(cx, cy, TR, -0.2), (cx, cy, TR, 6.4)], "ia-a", A, WA)
    for k in range(7):
        t = t_out + (k - 3) * math.pi / 5.5
        arch_on_cyl(cx, cy, TR, t, .12, 3.6, 4.9, "ia-d", .6, rise=.27)
        rect_on_cyl(cx, cy, TR, t, .11, .5, 2.0, "ia-d", .5)
        tc = t + math.pi / 11
        if facing(*on_cyl(cx, cy, TR, tc, 3), math.cos(tc), math.sin(tc)):
            poly([on_cyl(cx, cy, TR + .06, tc, 2.4), on_cyl(cx, cy, TR + .06, tc, 6.3)], "ia-d", .4)   # colonnettes
        bx, by = cx + (TR + .3) * math.cos(t), cy + (TR + .3) * math.sin(t)
        if facing(bx, by, 3.2, math.cos(t), math.sin(t)):
            solid([(bx, by, .38, 3.0), (bx, by, .38, 3.45)], "ia-d", .7, 1.0)                 # small balconies
    ring(cx, cy, TR, 2.4, "ia-d", .4)
corners = sorted([(SA, SA), (SA, -SA), (-SA, SA), (-SA, -SA)], key=lambda c: -math.hypot(C[0] - c[0], C[1] - c[1]))
for (cx, cy) in corners:
    if (cx, cy) != (-SA, -SA): turret(cx, cy)
# the square shaft below (floors with plain windows)
S = 9.0
prism(S, -26, -0.9, "ia-f", A, WA)
for (nx, ny) in faces(S):
    for xc in (-7.0, -3.5, 3.5, 7.0): poly([on_face(nx, ny, S, xc, -26), on_face(nx, ny, S, xc, -1.2)], "ia-d", .45)   # pilasters
    for xc in (-5.25, -1.75, 1.75, 5.25):
        arch_on_face(nx, ny, S, xc, .4, -3.2, -2.3, "ia-d", .55, rise=.4)
        for k in range(5):
            z0 = -6.5 - 2.9 * k
            rect_on_face(nx, ny, S, xc, .4, z0, z0 + 1.5, "ia-d", .55)
            line_on_face(nx, ny, S, xc - .6, xc + .6, z0 + 1.85, "ia-d", .6, 1.4)   # window cornices
            line_on_face(nx, ny, S, xc - .5, xc + .5, z0 - .1, "ia-d", .45)
# the great balcony, wrapping around the turrets
SBal = 9.3
prism(SBal, -0.9, 0.4, "ia-f", A, WA)
for (nx, ny) in faces(SBal):
    for i in range(1, 46):
        x = -SBal + 2 * SBal * i / 46; poly([on_face(nx, ny, SBal, x, -0.45), on_face(nx, ny, SBal, x, 0.35)], "ia-d", .3)
    line_on_face(nx, ny, SBal, -SBal, SBal, -0.45, "ia-d", .6)
for (cx, cy) in corners:
    if (cx, cy) == (-SA, -SA): continue
    solid([(cx, cy, TR + 1.05, -0.9), (cx, cy, TR + 1.05, 0.4)], "ia-a", A, WA)
    balusters(cx, cy, TR + 1.05, -0.45, 0.35, 48, "ia-d", .3)
    ring(cx, cy, TR + 1.05, -0.45, "ia-d", .6)
# clusters of short round "legs" hanging under the turrets
for (cx, cy) in corners:
    if (cx, cy) == (-SA, -SA): continue
    t_out = math.atan2(cy, cx)
    legs = sorted([t_out + d for d in (-1.0, 0.0, 1.0)], key=lambda t: -math.hypot(C[0] - cx - 1.9 * math.cos(t), C[1] - cy - 1.9 * math.sin(t)))
    for t in legs:
        lx, ly = cx + 1.9 * math.cos(t), cy + 1.9 * math.sin(t)
        ln = 3.6 if abs(t - t_out) < .1 else 2.7
        solid([(lx, ly, .85, -0.9), (lx, ly, .85, -0.9 - ln)], "ia-a", A, WA)
        ring(lx, ly, .85, -1.6, "ia-d", .45); ring(lx, ly, 1.0, -1.25, "ia-d", .5)

# ---------------------------------------------------------------- the red accent: the warning light on the mast
lx_, ly_ = P(0, 0, TOP_Z)
out.append('<style>.hs-red{animation:hs-red 3.6s ease-in-out infinite}@keyframes hs-red{0%,100%{opacity:.2}50%{opacity:1}}'
           '@media (prefers-reduced-motion: reduce){.hs-red{animation:none;opacity:1}}</style>')
out.append(f'<circle class="hs-red" cx="{lx_:.1f}" cy="{ly_:.1f}" r="10" fill="#C8102E"></circle>')

# ---------------------------------------------------------------- labels
T = 'font-family="IBM Plex Mono, monospace" font-size="20" fill="#111111" fill-opacity="0.6"'
out.append(f'<text class="ia-t" x="24" y="{hy-14:.0f}" {T}>@@HORIZON@@</text>')
for v in (vx, vy):
    if 40 < v[0] < W - 60: out.append(f'<text class="ia-t" x="{v[0]+18:.0f}" y="{v[1]-18:.0f}" {T}>@@VP@@</text>')
out.append(f'<text class="ia-t" x="2076" y="56" text-anchor="end" {T}>PALACIO SALVO · 1928</text>')
svg = (f'<svg width="100%" height="100%" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" '
       f'aria-label="Dibujo en perspectiva de la torre del Palacio Salvo que se dibuja a sí mismo" style="display: block">'
       f'<rect width="{W}" height="{H}" fill="{BG}"></rect>' + "".join(out) + '</svg>')
import os
LABELS = {"es": {"@@HORIZON@@": "LÍNEA DE HORIZONTE", "@@VP@@": "PV"}, "en": {"@@HORIZON@@": "HORIZON LINE", "@@VP@@": "VP"}}
for lang, words in LABELS.items():
    s = svg
    for k, v in words.items(): s = s.replace(k, v)
    open(os.path.join(sys.argv[1], f"hero-salvo.{lang}.svg"), "w").write(s + "\n")
print("F", round(F), "horizon", round(hy), "VPs", [round(c) for c in vx], [round(c) for c in vy], "paths", len(out), "bytes", len(svg))
