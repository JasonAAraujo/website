# Eventos: a seminar table seen from above (a floor plan), with chairs, papers and cups,
# and dashed lines of conversation between the seats. Same style as the program drawings:
# light grid, black lines of 2.2 / 1.2 / 0.6, dashes "4 8".
# Run: python3 scripts/illustrations/events-seminar.py src/assets/illustrations/events-seminar.svg
import math, sys
W, H, CX, CY = 2100, 900, 1050, 450
INK, GRID, BG = "#111111", "#C9C9C2", "#F4F4F0"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Mesa de seminario">',
     f'<rect width="{W}" height="{H}" fill="{BG}"/>']
for x in range(0, W + 1, 75): o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
for y in range(0, H + 1, 75): o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
def ln(x1, y1, x2, y2, w=1.2, extra=""): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{w}" {extra}/>')
def pth(d, w=1.2, extra="", fill="none"): o.append(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" {extra}/>')
o.append(f'<g transform="translate({CX} {CY}) scale(1.5) translate({-CX} {-CY})">')
# construction: axes and a dashed orbit around the table
ln(-300, CY, 2400, CY, 0.6, 'opacity="0.6"'); ln(CX, -200, CX, 1100, 0.6, 'opacity="0.6"')
o.append(f'<ellipse cx="{CX}" cy="{CY}" rx="540" ry="262" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 8" opacity="0.5"/>')
# the table: a long rounded table, with an inner line
TX0, TX1, TY0, TY1, RAD = 700, 1400, 340, 560, 110
def rrect(x0, y0, x1, y1, r): return f"M{x0+r} {y0} H{x1-r} A{r} {r} 0 0 1 {x1} {y0+r} V{y1-r} A{r} {r} 0 0 1 {x1-r} {y1} H{x0+r} A{r} {r} 0 0 1 {x0} {y1-r} V{y0+r} A{r} {r} 0 0 1 {x0+r} {y0} Z"
pth(rrect(TX0, TY0, TX1, TY1, RAD), 2.2, fill=BG)
pth(rrect(TX0 + 16, TY0 + 16, TX1 - 16, TY1 - 16, RAD - 16), 0.6)
# seats: five along each side, one at each end; (x, y, direction the sitter faces)
seats = [(x, 270, 90) for x in (790, 920, 1050, 1180, 1310)] + [(x, 630, -90) for x in (790, 920, 1050, 1180, 1310)] + [(605, CY, 0), (1495, CY, 180)]
def chair(x, y, ang):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    def T(px, py): return (x + px * c - py * s, y + px * s + py * c)    # px: toward the table
    seat = [T(-30, -32), T(30, -32), T(30, 32), T(-30, 32)]
    pth("M" + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in seat) + " Z", 2.2, 'stroke-linejoin="round"', fill=BG)
    back = [T(-44, -36), T(-44, 36)]
    ln(*back[0], *back[1], 2.2, 'stroke-linecap="round"')
    for py in (-36, 36): ln(*T(-44, py), *T(-30, py), 1.2)
for (x, y, a) in seats: chair(x, y, a)
# the red accent: one seat at a time turns red, going round the table (two seconds each)
o.append('<style>.ev-red{opacity:0;animation:ev-red 24s ease-in-out infinite}'
         '@keyframes ev-red{0%{opacity:0}2%,7.5%{opacity:1}10%,100%{opacity:0}}'
         '@media (prefers-reduced-motion: reduce){.ev-red{animation:none}.ev-red.first{opacity:1}}</style>')
for k, i in enumerate((0, 1, 2, 3, 4, 11, 9, 8, 7, 6, 5, 10)):
    x, y, ang = seats[i]
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    def T(px, py): return (x + px * c - py * s, y + px * s + py * c)
    seat = [T(-30, -32), T(30, -32), T(30, 32), T(-30, 32)]
    first = " first" if k == 0 else ""
    o.append(f'<g class="ev-red{first}" style="animation-delay:{2 * k}s">'
             f'<path d="M' + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in seat) + f' Z" fill="#C8102E" fill-opacity="0.12" stroke="#C8102E" stroke-width="2.2" stroke-linejoin="round"/>'
             f'<line x1="{T(-44,-36)[0]:.1f}" y1="{T(-44,-36)[1]:.1f}" x2="{T(-44,36)[0]:.1f}" y2="{T(-44,36)[1]:.1f}" stroke="#C8102E" stroke-width="2.2" stroke-linecap="round"/></g>')
# papers and cups in front of each seat
def paper(x, y, ang, tilt):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    px, py = x + 92 * c, y + 92 * s
    t = math.radians(ang + tilt); ct, st = math.cos(t), math.sin(t)
    pts = [(px + u * ct - v * st, py + u * st + v * ct) for (u, v) in ((-20, -15), (20, -15), (20, 15), (-20, 15))]
    pth("M" + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts) + " Z", 1.2, fill=BG)
    for v in (-6, 1, 8):                                   # lines of text on the sheet
        ln(px - 12 * ct - v * st, py - 12 * st + v * ct, px + 12 * ct - v * st, py + 12 * st + v * ct, 0.6)
    cx, cy = px + 34 * math.cos(t + 1.2), py + 34 * math.sin(t + 1.2)
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
for i, (x, y, a) in enumerate(seats): paper(x, y, a, (-8, 6, -4, 10, -6, 5)[i % 6])
# the conversation: dashed arcs between seats, crossing the table
def toward(i, d=56):
    x, y, a = seats[i]; return (x + d * math.cos(math.radians(a)), y + d * math.sin(math.radians(a)))
for (i, j, bend) in ((0, 8, 60), (2, 6, -50), (4, 10, 70), (11, 1, -40), (7, 3, 40), (9, 11, -60), (5, 2, 30)):
    (x1, y1), (x2, y2) = toward(i), toward(j)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
    qx, qy = mx - dy / L * bend, my + dx / L * bend
    pth(f"M{x1:.1f} {y1:.1f} Q{qx:.1f} {qy:.1f} {x2:.1f} {y2:.1f}", 1.2, 'stroke-dasharray="4 8"')
    for (px, py) in ((x1, y1), (x2, y2)): o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{INK}"/>')
o.append("</g>")
o.append("</svg>")
# inside the enlarged group, divide line widths and dashes by 1.5 so they match the other drawings
import re
svg = "\n".join(o); head, sep, body = svg.partition('<g transform=')
body = re.sub(r'stroke-width="([0-9.]+)"', lambda m: f'stroke-width="{float(m.group(1)) / 1.5:.2f}"', body)
body = body.replace('stroke-dasharray="4 8"', 'stroke-dasharray="2.67 5.33"')
svg = head + sep + body
open(sys.argv[1], "w").write(svg + "\n")
