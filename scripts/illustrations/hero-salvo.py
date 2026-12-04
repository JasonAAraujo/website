# Run: python3 scripts/illustrations/hero-salvo.py src/assets/illustrations/hero-salvo.svg
# Palacio Salvo: close-up of the tower in three-point perspective.
# Same animation classes as before: ia-c construction, ia-f the square shaft,
# ia-a round tower, turrets and dome, ia-d details, ia-t labels.
# Shapes follow the official description: above floor 19 a circular tower of six
# levels with four turret-like projections and eight continuous semicircular
# arches, crowned by a hemispherical dome with a lantern (farola).
import math, sys
W, H = 2100, 900
INK, BG = "#111111", "#F4F4F0"
# ---- camera (metres; z up; tower axis at x = y = 0, top of the main block at z = 0)
DIST, YAW, EYE, AIM, F = 64.0, math.radians(33), 22.0, 41.0, 1500.0
CX, HZY = 1050.0, 840.0
CY = HZY - F * (AIM - EYE) / DIST
C = (DIST * math.cos(YAW), DIST * math.sin(YAW), EYE)
f0 = (-math.cos(YAW), -math.sin(YAW), 0.0)
R = (f0[1] * 1 - 0, -(f0[0] * 1 - 0), 0.0)
p = math.atan2(AIM - EYE, DIST)
FW = (f0[0] * math.cos(p), f0[1] * math.cos(p), math.sin(p))
UP = (-f0[0] * math.sin(p), -f0[1] * math.sin(p), math.cos(p))
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def P(x, y, z):
    v = (x - C[0], y - C[1], z - C[2]); zc = dot(v, FW)
    return (CX + F * dot(v, R) / zc, CY - F * dot(v, UP) / zc)
def VPdir(d):
    zc = dot(d, FW); return (CX + F * dot(d, R) / zc, CY - F * dot(d, UP) / zc)
def facing(x, y, z, nx, ny, nz=0.0):        # is a surface with this normal turned to the camera?
    return (x - C[0]) * nx + (y - C[1]) * ny + (z - C[2]) * nz < 0
out = []
def d_of(pts, close=False):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + (" Z" if close else "")
def path(d, cls, op, w=1.0, fill="none"):
    out.append(f'<path d="{d}" pathLength="1" class="{cls}" fill="{fill}" stroke="{INK}" stroke-opacity="{op}" stroke-width="{w}"></path>')
def poly(pts3, cls, op, w=1.0, fill="none", close=False): path(d_of([P(*q) for q in pts3], close), cls, op, w, fill)
def hull(pts):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in pts))
    def half(seq):
        h = []
        for q in seq:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (q[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0]) <= 0: h.pop()
            h.append(q)
        return h
    lo, up = half(pts), half(pts[::-1]); return lo[:-1] + up[:-1]
def circ(cx, cy, r, z, n=72): return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
def ring(cx, cy, r, z, cls, op, w=1.0):     # the part of a horizontal circle facing the camera
    seg = []
    for i in range(145):
        t = 2 * math.pi * i / 144; x, y = cx + r * math.cos(t), cy + r * math.sin(t)
        if facing(x, y, z, math.cos(t), math.sin(t)): seg.append((x, y, z))
        elif len(seg) > 1: poly(seg, cls, op, w); seg = []
        else: seg = []
    if len(seg) > 1: poly(seg, cls, op, w)
def cylinder(cx, cy, r, z0, z1, cls, op, w):
    path(d_of(hull([P(*q) for q in circ(cx, cy, r, z0) + circ(cx, cy, r, z1)]), True), cls, op, w, BG)
def dome(cx, cy, r, z0, cls, op, w, hgt=None):
    hgt = hgt or r; pts = []
    for j in range(0, 13):
        a = math.pi / 2 * j / 12
        pts += circ(cx, cy, r * math.cos(a), z0 + hgt * math.sin(a), 48)
    path(d_of(hull([P(*q) for q in pts]), True), cls, op, w, BG)
def meridians(cx, cy, r, z0, n, cls, op, hgt=None):
    hgt = hgt or r
    for k in range(n):
        t = 2 * math.pi * (k + 0.5) / n
        if not facing(cx + r * math.cos(t), cy + r * math.sin(t), z0, math.cos(t), math.sin(t)): continue
        poly([(cx + r * math.cos(a) * math.cos(t), cy + r * math.cos(a) * math.sin(t), z0 + hgt * math.sin(a)) for a in [math.pi / 2 * j / 16 for j in range(17)]], cls, op)

A, WA, DT = .9, 1.5, .5
# ---- 1. construction: horizon, two vanishing points, rays; verticals leaning to a third point above
vl, vr = VPdir((1, 0, 0)), VPdir((0, 1, 0))
hy = (vl[1] + vr[1]) / 2
path(f"M0 {hy:.1f} L{W} {hy:.1f}", "ia-c", .35)
for v in (vl, vr):
    if 0 < v[0] < W: path(f"M{v[0]-14:.1f} {v[1]:.1f} L{v[0]+14:.1f} {v[1]:.1f} M{v[0]:.1f} {v[1]-14:.1f} L{v[0]:.1f} {v[1]+14:.1f}", "ia-c", .6, 1.2)
S = 9.0
for (x, y) in ((S, S), (S, -S), (-S, S)):
    for z in (0, 24):
        a = P(x, y, z)
        for v in (vl, vr):
            if (v is vl and y == S and x == -S) or (v is vr and x == S and y == -S): continue
            path(d_of([a, v]), "ia-c", .22)
    path(d_of([P(x, y, -4), P(x, y, 140)]), "ia-c", .15)        # verticals leaning toward the zenith
path(d_of([P(0, 0, -4), P(0, 0, 140)]), "ia-c", .18)            # axis of the tower

# ---- back to front: back turret, round tower, dome, side and front turrets, square shaft
TR, TD, Z19, ZT = 1.25, 6.45, 24.0, 45.6          # turret radius, distance from axis, start, top
RR, ZR = 6.2, 44.0                               # round tower radius, top
angles = [math.radians(a) for a in (0, 90, 180, 270)]
cam_ang = math.atan2(C[1], C[0])
order = sorted(angles, key=lambda t: math.cos(t - cam_ang))  # farthest first
def turret(t):
    x, y = TD * math.cos(t), TD * math.sin(t)
    # seen from below, each part hides the bottom of the part above it: draw top to bottom
    poly([(x, y, ZT + TR * 1.25), (x, y, ZT + TR * 1.25 + 2.2)], "ia-d", .7)
    dome(x, y, TR, ZT, "ia-a", A, WA, hgt=TR * 1.25)
    cylinder(x, y, TR, Z19, ZT, "ia-a", A, WA)
    for z in (30.6, 37.2): ring(x, y, TR, z, "ia-d", .35)
    ring(x, y, TR + .3, ZT, "ia-a", A, WA)
    for lv in (26, 32.6, 39.2):                  # slit windows facing out
        nx, ny = math.cos(t), math.sin(t)
        if facing(x + TR * nx, y + TR * ny, lv, nx, ny):
            px, py = x + TR * nx, y + TR * ny
            poly([(px, py, lv), (px, py, lv + 4.2)], "ia-d", DT)
def is_front(t): return facing(TD * math.cos(t), TD * math.sin(t), 30, math.cos(t), math.sin(t))
for t in order:
    if not is_front(t): turret(t)
# mast, lantern (farola), hemispherical dome with ribs
ZD = ZR + 1.1; ZL = ZD + RR - .2
poly([(0, 0, ZL + 3.6), (0, 0, ZL + 9)], "ia-d", .7, 1.2)
dome(0, 0, 1.25, ZL + 2.6, "ia-a", A, WA, hgt=1.0)
cylinder(0, 0, 1.0, ZL - .4, ZL + 2.6, "ia-a", A, WA)
for k in range(4):
    t = 2 * math.pi * k / 4 + cam_ang - math.pi / 4
    poly([(math.cos(t), math.sin(t), ZL), (math.cos(t), math.sin(t), ZL + 2.2)], "ia-d", DT)
dome(0, 0, RR - .2, ZD, "ia-a", A, WA)
meridians(0, 0, RR - .2, ZD, 12, "ia-d", DT)
# cornice, then the round tower: six levels and eight continuous semicircular arches
cylinder(0, 0, RR + .7, ZR, ZD, "ia-a", A, WA)
cylinder(0, 0, RR, Z19, ZR, "ia-a", A, WA)
ring(0, 0, RR + .7, ZR, "ia-a", A, WA)
for i in range(1, 6): ring(0, 0, RR, Z19 + (ZR - Z19) * i / 6, "ia-d", .3)
AZ0, AZ1 = Z19 + (ZR - Z19) * 3 / 6, ZR - 0.7                       # arches over levels 4-6
half = math.radians(15.5)                  # two arches between each pair of turrets
for k in range(8):
    t = math.radians(90 * (k // 2) + 45 + (-17 if k % 2 == 0 else 17))
    if not facing(RR * math.cos(t), RR * math.sin(t), AZ0, math.cos(t), math.sin(t)): continue
    rise = RR * half * 0.9
    pts = [(RR * math.cos(t - half), RR * math.sin(t - half), AZ0), (RR * math.cos(t - half), RR * math.sin(t - half), AZ1 - rise)]
    for j in range(1, 16):
        u = math.pi * j / 16; tt = t - half * math.cos(u)
        pts.append((RR * math.cos(tt), RR * math.sin(tt), AZ1 - rise + rise * math.sin(u)))
    pts += [(RR * math.cos(t + half), RR * math.sin(t + half), AZ1 - rise), (RR * math.cos(t + half), RR * math.sin(t + half), AZ0)]
    poly(pts, "ia-a", A, 1.2)
    for lv in (Z19 + 2, Z19 + 5.3, Z19 + 8.6):     # windows on the lower levels
        poly([(RR * math.cos(t), RR * math.sin(t), lv), (RR * math.cos(t), RR * math.sin(t), lv + 1.9)], "ia-d", DT, 2.2)
for t in order:
    if is_front(t): turret(t)
# balustrade on the terrace of the shaft
BS = S + .6
def visible_faces():
    faces = []
    for (nx, ny) in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        if facing(nx * S, ny * S, 12, nx, ny): faces.append((nx, ny))
    return faces
def face_pts(nx, ny, s, z0, z1):
    if nx: a, b = (nx * s, -s), (nx * s, s)
    else: a, b = (-s, ny * s), (s, ny * s)
    return [(a[0], a[1], z0), (a[0], a[1], z1), (b[0], b[1], z1), (b[0], b[1], z0)]
for (nx, ny) in visible_faces():
    q = face_pts(nx, ny, BS, Z19 + 1.2, Z19 + 2.4); poly(q, "ia-f", .8, 1.2, BG, True)
    for i in range(1, 24):
        u = i / 24; x = q[0][0] + (q[3][0] - q[0][0]) * u; y = q[0][1] + (q[3][1] - q[0][1]) * u
        poly([(x, y, Z19 + 1.2), (x, y, Z19 + 2.4)], "ia-d", .4)
# square shaft, floors 11-18, with cornice
for (nx, ny) in visible_faces():
    poly(face_pts(nx, ny, S, 0, Z19), "ia-f", A, WA, BG, True)
    poly(face_pts(nx, ny, S + .8, Z19, Z19 + 1.2), "ia-f", A, WA, BG, True)
    poly(face_pts(nx, ny, S + .5, Z19 - 1.0, Z19), "ia-d", .45)
    q = face_pts(nx, ny, S, 0, Z19)
    def at(u, z): return (q[0][0] + (q[3][0] - q[0][0]) * u, q[0][1] + (q[3][1] - q[0][1]) * u, z)
    for u in (0.07, 0.38, 0.62, 0.93): poly([at(u, 0), at(u, Z19 - 1)], "ia-d", DT)   # pilasters
    for i in range(1, 8): poly([at(0.07, 3 * i), at(0.93, 3 * i)], "ia-d", .28)        # floors
    for c in (0.22, 0.31, 0.45, 0.55, 0.69, 0.78):                                    # paired windows
        for i in range(8):
            z0, z1 = 3 * i + .7, 3 * i + 2.4
            if i == 7:   # arched windows on the top floor
                r = 0.035; pts = [at(c - r, z0), at(c - r, z1 - .5)] + [at(c - r * math.cos(math.pi * j / 10), z1 - .5 + .9 * math.sin(math.pi * j / 10)) for j in range(1, 10)] + [at(c + r, z1 - .5), at(c + r, z0)]
                poly(pts, "ia-d", DT)
            else: poly([at(c - .035, z0), at(c - .035, z1), at(c + .035, z1), at(c + .035, z0)], "ia-d", DT, close=True)
        for i in (2, 5):                                                             # balconies
            poly([at(c - .06, 3 * i + .35), at(c + .06, 3 * i + .35)], "ia-d", .7, 1.6)
# top of the main block, below the tower

# ---- labels
T = 'font-family="IBM Plex Mono, monospace" font-size="20" fill="#111111" fill-opacity="0.6"'
out.append(f'<text class="ia-t" x="24" y="{hy-14:.0f}" {T}>LÍNEA DE HORIZONTE</text>')
for v in (vl, vr):
    if 40 < v[0] < W - 60: out.append(f'<text class="ia-t" x="{v[0]+18:.0f}" y="{v[1]-18:.0f}" {T}>PV</text>')
out.append(f'<text class="ia-t" x="2076" y="56" text-anchor="end" {T}>PALACIO SALVO · 1928</text>')
svg = (f'<svg width="100%" height="100%" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" '
       f'aria-label="Dibujo en perspectiva de la torre del Palacio Salvo que se dibuja a sí mismo" style="display: block">'
       f'<rect width="{W}" height="{H}" fill="{BG}"></rect>' + "".join(out) + '</svg>')
open(sys.argv[1], "w").write(svg + "\n")
print("vanishing points", [round(c) for c in vl], [round(c) for c in vr], "top", [round(c) for c in P(0, 0, ZL + 9)], "base", [round(c) for c in P(S, S, 0)])
