# Drawings for program axes 1 (Vida digital) and 3 (Ética), in the style of the other axis
# drawings: light grid, main lines ~2.2, thin construction lines 0.7, dotted "2 10" for the machine.
# Run: python3 scripts/illustrations/sections-digital-ethics.py src/assets/illustrations/sections
import math, sys, os
W, H = 2100, 900
INK, GRID, BG = "#111111", "#C9C9C2", "#F4F4F0"
def start(label):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{label}">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    for x in range(0, W + 1, 75): o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
    for y in range(0, H + 1, 75): o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>')
    return o
def L(o, x1, y1, x2, y2, w=0.7, extra=""): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" {extra}/>')
def Pth(o, d, w=2.2, extra="", fill="none"): o.append(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
DOTS = 'stroke-dasharray="2 10"'

# ------------------------------------------------------------------ axis 1: a conversation thread
o = start("Conversación con un sistema")
o.append('<g transform="translate(-150 0)">')   # centre the composition
def bubble(x0, y0, x1, y1, side, machine, lines):
    r = 26
    if side == "left":    tail = f"L{x0+70} {y1} L{x0+38} {y1+34} L{x0+44} {y1}"
    else:                 tail = f"L{x1-44} {y1} L{x1-38} {y1+34} L{x1-70} {y1}"
    d = (f"M{x0+r} {y0} H{x1-r} A{r} {r} 0 0 1 {x1} {y0+r} V{y1-r} A{r} {r} 0 0 1 {x1-r} {y1} "
         + (f"H{x1-44} " if side == "right" else f"H{x0+70} ") )
    # draw the outline in one path, tail included
    if side == "left":
        d = (f"M{x0+r} {y0} H{x1-r} A{r} {r} 0 0 1 {x1} {y0+r} V{y1-r} A{r} {r} 0 0 1 {x1-r} {y1} H{x0+70} "
             f"L{x0+38} {y1+34} L{x0+44} {y1} H{x0+r} A{r} {r} 0 0 1 {x0} {y1-r} V{y0+r} A{r} {r} 0 0 1 {x0+r} {y0} Z")
    else:
        d = (f"M{x0+r} {y0} H{x1-r} A{r} {r} 0 0 1 {x1} {y0+r} V{y1-r} A{r} {r} 0 0 1 {x1-r} {y1} H{x1-44} "
             f"L{x1-38} {y1+34} L{x1-70} {y1} H{x0+r} A{r} {r} 0 0 1 {x0} {y1-r} V{y0+r} A{r} {r} 0 0 1 {x0+r} {y0} Z")
    Pth(o, d, 2.0 if machine else 2.4, DOTS if machine else "")
    for i, frac in enumerate(lines):
        y = y0 + 38 + i * 26
        L(o, x0 + 36, y, x0 + 36 + (x1 - x0 - 72) * frac, y, 1.2 if machine else 2.0, 'opacity="0.55"' if machine else "")
# axis of the conversation
L(o, 1010, 70, 1010, 830, 0.7, 'opacity="0.45"')
bubble(470, 96, 960, 196, "left", False, [0.85, 0.55])
bubble(1060, 250, 1600, 430, "right", True, [0.95, 0.9, 0.97, 0.88, 0.5])
bubble(470, 486, 900, 560, "left", False, [0.7])
bubble(1060, 614, 1600, 770, "right", True, [0.92, 0.96, 0.85, 0.6])
# the sources the answers draw on, and the one we decide to trust
def card(x, y, check):
    Pth(o, f"M{x} {y} H{x+150} V{y+110} H{x} Z", 1.6, fill=BG)
    for i in range(4): L(o, x + 18, y + 28 + i * 18, x + 132 - (40 if i == 3 else 0), y + 28 + i * 18, 0.7)
    cx, cy = x + 150, y
    o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
    if check:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{BG}" stroke="#C8102E" stroke-width="1.8"/>')
        Pth(o, f"M{cx-7} {cy} L{cx-2} {cy+6} L{cx+8} {cy-6}", 2.0, 'style="stroke:#C8102E"')
cards = [(1730, 236, False), (1760, 400, True), (1730, 566, False)]
for (x, y, ok) in cards: card(x, y, ok)
for (bx, by), (x, y, ok) in zip([(1600, 300), (1600, 380), (1600, 700)], cards):
    flow = ' class="dg-red" style="stroke:#C8102E"' if ok else ""
    Pth(o, f"M{bx} {by} C{bx+70} {by} {x-70} {y+55} {x} {y+55}", 2.0 if ok else 1.4, 'stroke-dasharray="4 8"' + flow)
    o.append(f'<circle cx="{x}" cy="{y+55}" r="4" fill="{"#C8102E" if ok else INK}"/>')
# the red accent: the dashes on the line to the trusted source flow toward it
o.append('<style>.dg-red{animation:dg-red 1.6s linear infinite}@keyframes dg-red{to{stroke-dashoffset:-24}}'
         '@media (prefers-reduced-motion: reduce){.dg-red{animation:none}}</style>')
o.append("</g>")
o.append("</svg>")
digital = "\n".join(o) + "\n"

# ------------------------------------------------------------------ axis 3: a balance scale
o = start("Balanza")
CX, FY, TILT, HALF = 1050, 214, math.radians(7), 400       # fulcrum; the beam tips toward the people
# construction: vertical axis, horizontal through the fulcrum, the angle of the tilt
L(o, CX, 60, CX, 840, 0.7, 'opacity="0.45"'); L(o, 560, FY, 1540, FY, 0.7, 'opacity="0.45"')
R = 380; a0, a1 = math.pi, math.pi + TILT
Pth(o, f"M{CX - R:.1f} {FY:.1f} A{R} {R} 0 0 0 {CX - R*math.cos(TILT):.1f} {FY + R*math.sin(TILT):.1f}", 1.2, 'stroke-dasharray="4 8"')
# stand
Pth(o, f"M{CX-160} 800 H{CX+160} L{CX+120} 770 H{CX-120} Z", 2.2)
L(o, CX - 14, 770, CX - 14, FY + 30, 2.2); L(o, CX + 14, 770, CX + 14, FY + 30, 2.2)
Pth(o, f"M{CX-34} {FY+30} H{CX+34} L{CX} {FY-6} Z", 2.2, fill=BG)
o.append(f'<circle cx="{CX}" cy="{FY}" r="9" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
# the scale, in motion. The beam, its end rings and the red needle turn together around the fulcrum;
# each pan follows its end of the beam, staying level. The scale starts tipped toward the box (the
# system) and swings once, right to left: the people's side goes down and wins. From then on it only
# rocks gently on the people's side, never tipping back. Still, tipped toward the people, for visitors
# who ask for less motion.
T = math.degrees(TILT)
SWING = [(0, T), (55, -(T + 3)), (78, -(T - 1.5)), (100, -T)]          # the one swing, 6 s (% of it, beam angle; + = right end down)
ROCK = [(0, -T), (100, -(T + 3.5))]                                    # then, for good, 5 s each way: always on the people's side
REST = -T
def end_shift(side, deg):                       # how far an end of the beam moves from level, at this angle
    a = math.radians(deg)
    return (side * (HALF * math.cos(a) - HALF), side * HALF * math.sin(a))
def frames(name, fn, steps):
    return f"@keyframes {name}{{" + "".join(f"{pc}%{{transform:{fn(d)}}}" for pc, d in steps) + "}"
rot = lambda d: f"rotate({d:.2f}deg)"
mv = lambda side: (lambda d: "translate({:.1f}px,{:.1f}px)".format(*end_shift(side, d)))
timing = lambda n: f"animation:{n}-swing 6s ease-in-out 0s 1 both,{n}-rock 5s ease-in-out 6s infinite alternate"
o.append('<style>'
         '.et-beam,.et-pan-l,.et-pan-r{transform-box:view-box}'
         f'.et-beam{{{timing("et-beam")}}}.et-pan-l{{{timing("et-pan-l")}}}.et-pan-r{{{timing("et-pan-r")}}}'
         + "".join(frames(f"{n}-{part}", fn, steps) for n, fn in (("et-beam", rot), ("et-pan-l", mv(-1)), ("et-pan-r", mv(1)))
                   for part, steps in (("swing", SWING), ("rock", ROCK))) +
         '@media (prefers-reduced-motion: reduce){.et-beam,.et-pan-l,.et-pan-r{animation:none}'
         f'.et-beam{{transform:{rot(REST)}}}.et-pan-l{{transform:{mv(-1)(REST)}}}.et-pan-r{{transform:{mv(1)(REST)}}}}}'
         '</style>')
# a small dial behind the needle (fixed)
for d in range(-25, 26, 5):
    a = math.radians(d); r0, r1 = 182, (204 if d % 10 == 0 else 194)
    L(o, CX + r0 * math.sin(a), FY - r0 * math.cos(a), CX + r1 * math.sin(a), FY - r1 * math.cos(a), 1.0, 'opacity="0.7"')
lx, ly, rx, ry = CX - HALF, FY, CX + HALF, FY            # the beam's ends, level; the movement does the tilting
def pan(ex, ey, side, drop=250, w=150):
    o.append(f'<g class="et-pan-{"l" if side < 0 else "r"}" style="transform:{mv(side)(REST)}">')
    py = ey + drop
    for dx in (-w, 0, w): L(o, ex, ey, ex + dx, py, 1.2)
    Pth(o, f"M{ex-w-10:.1f} {py:.1f} Q{ex:.1f} {py+70:.1f} {ex+w+10:.1f} {py:.1f} Z", 2.2, fill=BG)
    return py
# left pan: a small group of people
lpy = pan(lx, ly, -1)
for i, dx in enumerate((-96, -48, 0, 48, 96)):
    hx, base = lx + dx, lpy - 2
    tall = 54 if i % 2 == 0 else 46
    Pth(o, f"M{hx-19:.1f} {base:.1f} Q{hx-19:.1f} {base-tall+14:.1f} {hx:.1f} {base-tall+14:.1f} Q{hx+19:.1f} {base-tall+14:.1f} {hx+19:.1f} {base:.1f}", 2.0, fill=BG)
    o.append(f'<circle cx="{hx:.1f}" cy="{base-tall:.1f}" r="13" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
o.append("</g>")
# right pan: a closed box, the system, with its inner workings dotted
rpy = pan(rx, ry, 1)
bx, by, s = rx, rpy - 4, 104
front = f"M{bx-s/2:.1f} {by:.1f} V{by-s:.1f} H{bx+s/2:.1f} V{by:.1f} Z"
top = f"M{bx-s/2:.1f} {by-s:.1f} L{bx-s/2+30:.1f} {by-s-24:.1f} H{bx+s/2+30:.1f} L{bx+s/2:.1f} {by-s:.1f} Z"
side = f"M{bx+s/2:.1f} {by:.1f} V{by-s:.1f} L{bx+s/2+30:.1f} {by-s-24:.1f} V{by-24:.1f} Z"
for d in (side, top, front): Pth(o, d, 2.2, fill=BG)
# the algorithm: a flowchart decision (a diamond), a line coming in from above, two branches going out
cx_, cy_ = bx, by - s / 2 + 2; dw, dh = 20, 15
Pth(o, f"M{cx_:.1f} {cy_-dh:.1f} L{cx_+dw:.1f} {cy_:.1f} L{cx_:.1f} {cy_+dh:.1f} L{cx_-dw:.1f} {cy_:.1f} Z", 2.0)
Pth(o, f"M{cx_:.1f} {by-s+14:.1f} V{cy_-dh:.1f}", 2.0)                                                     # in
Pth(o, f"M{cx_-dw:.1f} {cy_:.1f} H{cx_-34:.1f} V{by-14:.1f} M{cx_+dw:.1f} {cy_:.1f} H{cx_+34:.1f} V{by-14:.1f}", 2.0)   # yes / no
for ax_ in (cx_ - 34, cx_ + 34): Pth(o, f"M{ax_-5:.1f} {by-21:.1f} L{ax_:.1f} {by-14:.1f} L{ax_+5:.1f} {by-21:.1f}", 2.0)   # arrowheads
o.append("</g>")
# the beam with its end rings and the red needle, turning as one piece
o.append(f'<g class="et-beam" style="transform-origin:{CX}px {FY}px;transform:{rot(REST)}">')
L(o, lx, ly, rx, ry, 3.0)
for (ex, ey) in ((lx, ly), (rx, ry)): o.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="7" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
o.append(f'<line x1="{CX}" y1="{FY}" x2="{CX}" y2="{FY - 172}" stroke="#C8102E" stroke-width="4" stroke-linecap="round"/>'
         f'<circle cx="{CX}" cy="{FY - 172}" r="8" fill="#C8102E"/>')
o.append(f'<circle cx="{CX}" cy="{FY}" r="9" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
o.append("</g>")
o.append("</svg>")
ethics = "\n".join(o) + "\n"

out = sys.argv[1]
open(os.path.join(out, "digital.svg"), "w").write(digital)
open(os.path.join(out, "ethics.svg"), "w").write(ethics)
