# Revista IdEA: contour lines that are wild on the left, straighten into a table in the middle
# (crossed by five vertical rules), and turn wild again on the right.
# Same look as the original drawing: 34 lines, 1.3 wide, on the light background.
# Run: python3 scripts/illustrations/revista-contours.py src/assets/illustrations/revista-contours.svg
import math, random, sys
random.seed(11)
W, H, N = 960, 720, 34
INK, BG = "#111111", "#F4F4F0"
TABLE_X = [392, 436, 480, 524, 568]                    # the five vertical rules, centred
CALM0, CALM1 = 352, 608                                 # between these the lines are straight
def smooth(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def wildness(x):                                        # 1 at the edges, 0 across the table
    if x <= CALM0: return smooth((CALM0 - x) / 170)
    if x >= CALM1: return smooth((x - CALM1) / 170)
    return 0.0
# bumps that push neighbouring lines together and apart, like contours on a map
# The right side's bumps are drawn at random; the left side mirrors them, turned upside down
# and shifted, so both sides are equally lively without being copies.
right = [(random.uniform(660, 950), random.uniform(80, H - 80), random.uniform(50, 110), random.uniform(60, 140),
          random.choice((-1, 1)) * random.uniform(80, 150)) for _ in range(8)]
left = [(W - cx, (H - cy + 140) % H, sx, sy, -a) for (cx, cy, sx, sy, a) in right]
bumps = right + left
def y_at(x, base):
    d = sum(a * math.exp(-((x - cx) / sx) ** 2 - ((base - cy) / sy) ** 2) for cx, cy, sx, sy, a in bumps)
    return base + d * wildness(x)
o = [f'<svg width="100%" height="100%" preserveAspectRatio="xMidYMid slice" viewBox="0 0 {W} {H}" role="img" aria-label="" style="display:block">',
     f'<rect width="{W}" height="{H}" fill="{BG}"></rect>']
for i in range(N):
    base = 40 + i * (640 / (N - 1))
    pts = " ".join(f"{x},{y_at(x, base):.1f}" for x in range(0, W + 1, 8))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="1.3"></polyline>')
# the red accent: one line traces itself in red from left to right, holds, fades, and starts again
RED_LINE = 17
pts = " ".join(f"{x},{y_at(x, 40 + RED_LINE * (640 / (N - 1))):.1f}" for x in range(0, W + 1, 8))
o.append('<style>.rv-red{stroke-dasharray:1;stroke-dashoffset:1;animation:rv-red 16s ease-in-out infinite}'
         '@keyframes rv-red{0%{stroke-dashoffset:1;opacity:1}45%{stroke-dashoffset:0}82%{stroke-dashoffset:0;opacity:1}95%,100%{stroke-dashoffset:0;opacity:0}}'
         '@media (prefers-reduced-motion: reduce){.rv-red{animation:none;stroke-dashoffset:0}}</style>')
o.append(f'<polyline class="rv-red" pathLength="1" points="{pts}" fill="none" stroke="#C8102E" stroke-width="2.2"></polyline>')
for x in TABLE_X:
    o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{INK}" stroke-width="1.3"></line>')
o.append("</svg>")
open(sys.argv[1], "w").write("\n".join(o) + "\n")
