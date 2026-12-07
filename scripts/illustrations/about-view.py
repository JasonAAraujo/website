# Acerca: the view from the Palacio Salvo over the Plaza Independencia, the city, the port,
# the bay and the Cerro, drawn as a line sketch after the photo that was on the page.
# Same style as the other drawings: light grid; heavier lines near, lighter lines far.
# Run: python3 scripts/illustrations/about-view.py src/assets/illustrations/about-view.svg
import math, random, sys
random.seed(7)
W, H = 2100, 900
INK, GRID, BG = "#111111", "#C9C9C2", "#F4F4F0"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Montevideo desde el Palacio Salvo">',
     f'<rect width="{W}" height="{H}" fill="{BG}"/>']
for x in range(0, W + 1, 75): o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
for y in range(0, H + 1, 75): o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
def L(x1, y1, x2, y2, w=0.7, op=1.0): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>')
def P(d, w=1.2, fill="none", op=1.0, extra=""): o.append(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}" {extra}/>')
def rect(x0, y0, x1, y1, w=1.2, fill=BG, op=1.0): P(f"M{x0} {y0} H{x1} V{y1} H{x0} Z", w, fill, op)

# ---- far: the bay, the far shore and the Cerro with its fortress
HZ = 300
L(560, HZ, W, HZ, 0.7, .55)
P(f"M1320 {HZ} C1430 {HZ-8} 1520 {HZ-52} 1600 {HZ-62} C1680 {HZ-70} 1720 {HZ-46} 1800 {HZ-30} C1880 {HZ-16} 1980 {HZ-10} {W} {HZ-8}", 1.2, op=.8)
rect(1588, HZ - 78, 1616, HZ - 62, 1.0, op=.8); L(1602, HZ - 78, 1602, HZ - 92, 1.0, .8)        # fortress and lighthouse
for i, y in enumerate((322, 340, 362, 388)):                                                  # water
    x0 = 600 + 40 * i; L(x0 + 30, y, x0 + 220, y, 0.6, .45); L(x0 + 420, y, x0 + 700, y, 0.6, .45); L(x0 + 900, y, x0 + 1180, y, 0.6, .45)
# port: container cranes (A-frames with booms) and tall harbour cranes
def gantry(x, h=70):
    y = HZ + 10
    P(f"M{x-14} {y} L{x} {y-h} L{x+14} {y} M{x-7} {y-h/2} H{x+7}", 1.0, op=.75)
    L(x - 30, y - h + 6, x + 40, y - h + 6, 1.0, .75)
for x in (880, 912, 944, 976, 1092, 1124): gantry(x, 76 if x < 1000 else 64)
def tall_crane(x, h):
    y = 430
    L(x, y, x, y - h, 1.0, .75); L(x - 10, y - h + 30, x + 8, y - h, 1.0, .75)
    L(x - 70, y - h + 10, x + 30, y - h + 10, 1.0, .75); L(x - 70, y - h + 10, x, y - h + 40, 0.6, .6)
for (x, h) in ((1630, 210), (1880, 190), (2040, 230)): tall_crane(x, h)
L(1700, 432, 2100, 432, 0.7, .5)                                                              # the quay

# ---- middle: the city descending to the port (far blocks first)
def block(x0, y0, x1, y1, rows, cols, w=1.0, op=.85, win=.5):
    rect(x0, y0, x1, y1, w, op=op)
    if rows:
        for r in range(rows):
            y = y0 + 16 + r * (y1 - y0 - 24) / rows
            for c in range(cols):
                cx = x0 + 10 + c * (x1 - x0 - 20) / cols
                ww = (x1 - x0 - 20) / cols * .5
                if random.random() > .1: L(cx, y, cx + ww, y, 1.6, win * .7)
far = [(640, 360, 760, 430), (770, 340, 880, 430), (980, 350, 1060, 430), (1210, 380, 1330, 450), (1340, 370, 1440, 450), (1450, 400, 1600, 470), (1780, 430, 1900, 500), (1910, 420, 2060, 500)]
for (x0, y0, x1, y1) in far: block(x0, y0, x1, y1, 3, 5, 0.8, .6, .35)
block(880, 330, 990, 480, 6, 4, 1.0, .75, .45)                                               # mid-rise near the port
block(1060, 380, 1200, 470, 3, 6, 0.9, .7, .4)
block(1600, 470, 1760, 560, 3, 6, 0.9, .7, .4)
block(1760, 500, 2100, 600, 4, 12, 1.0, .75, .45)
# the large block in the centre and the tall slim tower beside it
block(870, 470, 1170, 860, 15, 10, 1.4, 1.0, .6)
block(1290, 400, 1380, 860, 20, 2, 1.4, 1.0, .5)
L(1380, 400, 1400, 410, 1.2); L(1400, 410, 1400, 860, 1.2)
block(1420, 470, 1590, 860, 13, 5, 1.4, 1.0, .6)
block(1590, 610, 1880, 900, 9, 9, 1.4, 1.0, .6)
# the building with the small dome, lower right
rect(1860, 760, 2100, 900, 1.4)
P("M1940 760 V730 H2020 V760", 1.4, BG); P("M1950 730 C1950 676 2010 676 2010 730", 1.6, BG); L(1980, 690, 1980, 666, 1.2)
for x in (1880, 1920, 1960, 2000, 2040, 2080):
    P(f"M{x} 860 V815 C{x} 800 {x+22} 800 {x+22} 815 V860", 0.9, op=.7)
# ---- near: the Plaza Independencia with its palm trees
P("M880 900 C930 845 1020 820 1130 818 C1240 816 1330 840 1400 880", 1.2)
P("M960 900 C1010 860 1080 848 1150 848 C1230 848 1290 862 1330 900", 0.8, op=.8)
def palm(x, y, h, lean):
    tx, ty = x + lean, y - h
    P(f"M{x} {y} Q{x+lean*.2} {y-h*.6} {tx} {ty}", 1.4)
    for a in (-160, -125, -95, -60, -25, 10):
        r = math.radians(a); ex, ey = tx + 46 * math.cos(r), ty + 30 * math.sin(r) + 22
        P(f"M{tx} {ty} Q{tx + 30*math.cos(r):.1f} {ty + 26*math.sin(r) - 8:.1f} {ex:.1f} {ey:.1f}", 1.2)
for (x, y, h, lean) in ((960, 900, 150, -10), (1100, 860, 150, -6), (1200, 900, 120, 4)): palm(x, y, h, lean)
# the green accent: the tallest palm draws itself (trunk, then the fronds one by one), then sways for good:
# the whole tree leans from its base while the fronds flutter around the top of the trunk
GREEN = "#2E7D4F"
x, y, h, lean = 1010, 880, 190, 8
tx, ty = x + lean, y - h
o.append('<style>'
         '.ab-draw{stroke-dasharray:1;stroke-dashoffset:1;animation:ab-draw 1.4s ease-out forwards}'
         '@keyframes ab-draw{to{stroke-dashoffset:0}}'
         '.ab-tree{transform-box:view-box;animation:ab-tree 5.5s ease-in-out 3s infinite alternate}'
         '@keyframes ab-tree{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}'
         '.ab-fronds{transform-box:view-box;animation:ab-fronds 3.2s ease-in-out 3s infinite alternate}'
         '@keyframes ab-fronds{from{transform:rotate(-12deg)}to{transform:rotate(10deg)}}'
         '@media (prefers-reduced-motion: reduce){.ab-draw{animation:none;stroke-dashoffset:0}.ab-tree,.ab-fronds{animation:none}}'
         '</style>')
o.append(f'<g class="ab-tree" style="transform-origin:{x}px {y}px">')
o.append(f'<path class="ab-draw" pathLength="1" d="M{x} {y} Q{x+lean*.2} {y-h*.6} {tx} {ty}" fill="none" stroke="{GREEN}" stroke-width="3.4" stroke-linecap="round"/>')
o.append(f'<g class="ab-fronds" style="transform-origin:{tx}px {ty}px">')
for k, a in enumerate((-160, -125, -95, -60, -25, 10)):
    r = math.radians(a); ex, ey = tx + 52 * math.cos(r), ty + 34 * math.sin(r) + 24
    o.append(f'<path class="ab-draw" style="animation-delay:{1.3 + 0.25 * k:.2f}s" pathLength="1" '
             f'd="M{tx} {ty} Q{tx + 34*math.cos(r):.1f} {ty + 29*math.sin(r) - 9:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{GREEN}" stroke-width="3.0" stroke-linecap="round"/>')
o.append("</g></g>")
# ---- nearest: the Salvo's own stonework on the left
P("M0 900 V560 H330 V900", 2.2, BG)                                                         # a wall below, with a rail
L(30, 600, 300, 600, 1.2); L(300, 600, 300, 900, 1.2)
P("M330 0 V900 H760 V0", 2.2, BG)                                                           # the mass of the tower
def arch(cx, top, w, bottom, lw):
    r = w / 2
    P(f"M{cx-r} {bottom} V{top+r} A{r} {r} 0 0 1 {cx+r} {top+r} V{bottom}", lw)
for (cx, w) in ((440, 160), (640, 160)):                                                     # two arched windows, nested
    arch(cx, 60, w, 430, 2.2); arch(cx, 84, w - 44, 430, 1.4); arch(cx, 120, w - 104, 400, 1.4)
    L(cx - (w - 104) / 2, 400, cx + (w - 104) / 2, 400, 1.4)
P("M340 470 H750 M340 486 H750", 1.4)                                                         # cornice
arch(560, 560, 160, 900, 2.2); arch(560, 590, 104, 860, 1.4)                                  # the tall shuttered window
for y in range(650, 860, 14): L(512, y, 608, y, 0.6, .7)
P("M700 900 V740 C700 700 820 700 820 740 V900", 2.2, BG)                                     # a round balcony at the corner
for x in range(712, 812, 14): L(x, 760, x, 900, 0.8, .8)
L(700, 760, 820, 760, 1.4)
P("M760 0 V470 C800 500 800 560 760 600", 1.8)                                               # the curve of the turret's corbel
o.append("</svg>")
open(sys.argv[1], "w").write("\n".join(o) + "\n")
