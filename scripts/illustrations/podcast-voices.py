# Diálogos IdEA (the podcast): several voices as lines. They enter from the left and the right at
# different heights (different speakers, different languages), meet and weave together in the middle
# (the conversation), and part again. One voice is red. Two drawings:
#   podcast-voices.svg       wide (2100 × 900) for the Podcast page; the red voice traces itself
#   podcast-cover-art.svg    square (1000 × 1000) art for the podcast's cover, still; the title is
#                            added by scripts/podcast/cover.mjs
# Run: python3 scripts/illustrations/podcast-voices.py src/assets/illustrations
import math, os, sys
INK, GRID, BG, RED = "#111111", "#C9C9C2", "#F4F4F0", "#C8102E"
# each voice: offset at the edges (in units of the half-spread), weaving amplitude, wavelength, phase
VOICES = [(-1.00, .34, .62, 0.0), (-0.45, .40, .48, 1.9), (0.40, .36, .55, 3.7), (1.00, .30, .70, 5.1), (0.05, .26, .40, 2.6)]
RED_VOICE = 1
def voice_y(i, t, spread):
    """t from 0 (left edge) to 1 (right edge); returns the vertical offset from the centre line."""
    off, amp, wl, ph = VOICES[i]
    meet = math.exp(-((t - .5) / .22) ** 2)                    # 1 in the middle, ~0 at the edges
    weave = amp * math.sin(2 * math.pi * t / wl * 1.6 + ph) * (.25 + .75 * math.exp(-((t - .5) / .26) ** 2))
    return spread * (off * (1 - meet) + weave)
def grid(W, H, step):
    out = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    out += [f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>' for x in range(0, W + 1, step)]
    out += [f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="0.6" opacity="0.5"/>' for y in range(0, H + 1, step)]
    return out
def voices(x0, x1, cy, spread, w, w_red, cls_red=""):
    out = []
    for i in range(len(VOICES)):
        pts = " ".join(f"{x0 + (x1 - x0) * k / 240:.1f},{cy + voice_y(i, k / 240, spread):.1f}" for k in range(241))
        red = i == RED_VOICE
        extra = f' class="{cls_red}" pathLength="1"' if red and cls_red else ""
        out.append(f'<polyline{extra} points="{pts}" fill="none" stroke="{RED if red else INK}" stroke-width="{w_red if red else w}" stroke-linecap="round" stroke-linejoin="round"/>')
    for i in range(len(VOICES)):                                  # a small dot where each voice begins
        side_left = i % 2 == 0 or i == RED_VOICE                 # the red voice starts on the left, where it begins to draw
        t = 0 if side_left else 1
        x = x0 if side_left else x1
        out.append(f'<circle cx="{x:.1f}" cy="{cy + voice_y(i, t, spread):.1f}" r="{w * 2.4:.1f}" fill="{RED if i == RED_VOICE else INK}"/>')
    return out
# the wide drawing for the page
W, H = 2100, 900
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" role="img" aria-label="">'] + grid(W, H, 75)
o.append(f'<line x1="0" y1="450" x2="{W}" y2="450" stroke="{INK}" stroke-width="0.6" opacity="0.45"/>')
o.append('<style>.pv-red{stroke-dasharray:1;stroke-dashoffset:1;animation:pv-red 14s ease-in-out infinite}'
         '@keyframes pv-red{0%{stroke-dashoffset:1;opacity:1}50%{stroke-dashoffset:0}84%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}'
         '@media (prefers-reduced-motion: reduce){.pv-red{animation:none;stroke-dashoffset:0}}</style>')
o += voices(260, 1840, 450, 300, 2.6, 4.0, "pv-red")
o.append("</svg>")
open(os.path.join(sys.argv[1], "podcast-voices.svg"), "w").write("\n".join(o) + "\n")
# the square art for the cover (the lower part; the title goes above)
S = 1000
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="100%" height="100%" role="img" aria-label="">'] + grid(S, S, 50)
o += voices(70, 930, 735, 150, 3.0, 5.0)
o.append("</svg>")
open(os.path.join(sys.argv[1], "podcast-cover-art.svg"), "w").write("\n".join(o) + "\n")
