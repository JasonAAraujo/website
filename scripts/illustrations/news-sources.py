# Noticias: three overlapping newspaper pages, each with a short passage marked; dashed lines
# carry the passages to a single summary card (Spanish and English blocks, three checks).
# Same style as the program drawings: light grid, black lines of 2.2 / 1.2 / 0.6, dashes "4 8".
# Run: python3 scripts/illustrations/news-sources.py src/assets/illustrations/news-sources.svg
import math, sys
W, H = 2100, 900
INK, GRID, BG = "#111111", "#C9C9C2", "#F4F4F0"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Periódicos y resumen">',
     f'<rect width="{W}" height="{H}" fill="{BG}"/>']
for x in range(0, W + 1, 75): o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
for y in range(0, H + 1, 75): o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
def ln(a, b, w=1.2, extra=""): o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{INK}" stroke-width="{w}" {extra}/>')
def poly(pts, w=1.2, fill="none", extra=""):
    o.append(f'<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f' Z" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" {extra}/>')
# construction: a light horizontal axis
ln((120, 450), (1980, 450), 0.6, 'opacity="0.6"')

anchors = []
def sheet(cx, cy, rot, mark_col, mark_row, seed):
    a = math.radians(rot); c, s = math.cos(a), math.sin(a)
    def T(u, v): return (cx + u * c - v * s, cy + u * s + v * c)
    HW, HH = 190, 250
    poly([T(-HW, -HH), T(HW, -HH), T(HW, HH), T(-HW, HH)], 2.2, BG)
    ln(T(-HW + 18, -HH + 46), T(HW - 18, -HH + 46), 2.2)                      # masthead rules
    ln(T(-HW + 18, -HH + 54), T(HW - 18, -HH + 54), 0.6)
    ln(T(-HW + 70, -HH + 28), T(HW - 70, -HH + 28), 1.2)                      # name of the paper
    ln(T(-HW + 22, -HH + 84), T(HW - 22, -HH + 84), 2.2)                      # headline, two lines
    ln(T(-HW + 22, -HH + 102), T(HW - 120, -HH + 102), 2.2)
    cols = [(-HW + 22, -HW + 132), (-55, 55), (HW - 132, HW - 22)]
    for k, (u0, u1) in enumerate(cols):
        top = -HH + 132
        if k == 1:                                                           # a picture box
            poly([T(u0, top), T(u1, top), T(u1, top + 90), T(u0, top + 90)], 0.6)
            ln(T(u0, top), T(u1, top + 90), 0.6); ln(T(u1, top), T(u0, top + 90), 0.6)
            top += 104
        rows = int((HH - 22 - top) // 15)
        for r in range(rows):
            v = top + r * 15
            short = (r + seed + k) % 7 == 6
            ln(T(u0, v), T(u1 - (40 if short else 0), v), 0.6)
            if k == mark_col and r == mark_row:                             # the marked passage
                poly([T(u0 - 6, v - 9), T(u1 + 6, v - 9), T(u1 + 6, v + 15 * 2 + 9), T(u0 - 6, v + 15 * 2 + 9)], 1.2)
                anchors.append(T(u1 + 6, v + 15))
    return T
sheet(470, 440, -6, 0, 6, 1)
sheet(700, 455, 3, 0, 10, 3)
sheet(930, 445, -2, 2, 4, 5)
# the summary card
X0, X1, Y0, Y1, R = 1440, 1880, 255, 645, 22
o.append(f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" rx="{R}" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
def block(y, n):
    ln((X0 + 34, y), (X0 + 210, y), 2.2)
    for i in range(n): ln((X0 + 34, y + 26 + 16 * i), (X1 - 34 - (70 if i == n - 1 else 0), y + 26 + 16 * i), 0.6)
block(Y0 + 44, 5)
ln((X0 + 34, Y0 + 186), (X1 - 34, Y0 + 186), 0.6, 'stroke-dasharray="4 8"')
block(Y0 + 216, 5)
for i in range(3):                                                           # three checks
    cx, cy = X0 + 52 + i * 46, Y1 - 40
    o.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<path d="M{cx-6} {cy} L{cx-1.5} {cy+5} L{cx+7} {cy-6}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
# dashed lines from each marked passage to the card
for i, (ax, ay) in enumerate(anchors):
    tx, ty = X0, Y0 + 110 + i * 85
    o.append(f'<path d="M{ax:.1f} {ay:.1f} C{ax+260:.1f} {ay:.1f} {tx-260:.1f} {ty:.1f} {tx:.1f} {ty:.1f}" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 8"/>')
    for (px, py) in ((ax, ay), (tx, ty)): o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="{INK}"/>')
# the red accent: a red dot travels from the first marked passage along its dashed line to the card,
# and the first check lights up red when it arrives (every 9 seconds)
(ax, ay) = anchors[0]; tx, ty = X0, Y0 + 110
route = f"M{ax:.1f} {ay:.1f} C{ax+260:.1f} {ay:.1f} {tx-260:.1f} {ty:.1f} {tx:.1f} {ty:.1f}"
cx, cy = X0 + 52, Y1 - 40
o.append('<style>.nw-check{opacity:0;animation:nw-check 9s ease-in-out infinite}@keyframes nw-check{0%,58%{opacity:0}64%,90%{opacity:1}100%{opacity:0}}'
         '@media (prefers-reduced-motion: reduce){.nw-check{animation:none;opacity:1}.nw-dot{display:none}}</style>')
o.append(f'<circle class="nw-dot" r="7" fill="#C8102E"><animateMotion dur="9s" repeatCount="indefinite" path="{route}" keyPoints="0;1;1" keyTimes="0;0.6;1" calcMode="linear"/></circle>')
o.append(f'<g class="nw-check"><circle cx="{cx}" cy="{cy}" r="14" fill="{BG}" stroke="#C8102E" stroke-width="1.6"/>'
         f'<path d="M{cx-6} {cy} L{cx-1.5} {cy+5} L{cx+7} {cy-6}" fill="none" stroke="#C8102E" stroke-width="1.6"/></g>')
o.append("</svg>")
open(sys.argv[1], "w").write("\n".join(o) + "\n")
