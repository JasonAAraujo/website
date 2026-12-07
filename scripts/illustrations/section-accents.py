# The red accents of three program-axis drawings that are fixed files (not made by a program):
#   axis 2 (concepts.es.svg): a red dot travels along the dots after OBRA, shrinking and fading;
#   axis 4 (diversity.svg): a red point circles the globe slowly along its dashed orbit;
#   axis 5 (human.svg): a red dot moves back and forth along a measuring line, between the
#   human profile and its dotted double.
# Each accent sits in <g id="accent">…</g>; running this again replaces it.
# Then run section-concepts-en.py, which carries the axis 2 accent over to the English drawing.
# Run: python3 scripts/illustrations/section-accents.py src/assets/illustrations/sections
import os, re, sys
RED = "#C8102E"
RM = "@media (prefers-reduced-motion: reduce)"
ACCENTS = {
  "concepts.es.svg": (
    f'<style>.cc-red{{animation:cc-red 12s ease-in infinite}}'
    f'@keyframes cc-red{{0%{{transform:translateX(0) scale(1);opacity:1}}80%{{opacity:.9}}100%{{transform:translateX(1080px) scale(.2);opacity:0}}}}'
    f'{RM}{{.cc-red{{animation:none}}}}</style>'
    f'<circle class="cc-red" cx="600" cy="692" r="8" fill="{RED}" style="transform-box:fill-box;transform-origin:center"/>'),
  "diversity.svg": (
    f'<style>.dv-red{{transform-box:view-box;transform-origin:1050px 450px;animation:dv-red 48s linear infinite}}'
    f'@keyframes dv-red{{to{{transform:rotate(360deg)}}}}{RM}{{.dv-red{{animation:none}}}}</style>'
    f'<g class="dv-red"><circle cx="1050" cy="65" r="9" fill="{RED}"/></g>'),
  "human.svg": (
    f'<style>.hm-red{{animation:hm-red 9s ease-in-out infinite alternate}}'
    f'@keyframes hm-red{{from{{transform:translateX(0)}}to{{transform:translateX(480px)}}}}{RM}{{.hm-red{{animation:none}}}}</style>'
    f'<line x1="905" y1="410" x2="1385" y2="410" stroke="{RED}" stroke-width="1.4" stroke-dasharray="2 8" stroke-linecap="round"/>'
    f'<circle class="hm-red" cx="905" cy="410" r="8" fill="{RED}"/>'),
}
d = sys.argv[1]
for name, accent in ACCENTS.items():
    p = os.path.join(d, name); s = open(p).read()
    s = re.sub(r'\n?<g id="accent">.*?</g><!-- /accent -->', '', s, flags=re.S)
    s = s.replace("</svg>", f'<g id="accent">{accent}</g><!-- /accent -->\n</svg>')
    open(p, "w").write(s)
