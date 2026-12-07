# Program axis 2: the English twin of the words drawing. It keeps the Spanish drawing's grid and
# layout and replaces the words (PENSAMIENTO, COMPRENSIÓN, CREATIVIDAD, AUTORÍA, OBRA) with their
# English counterparts, each followed by dots that shrink toward the right, as in the original.
# Run: python3 scripts/illustrations/section-concepts-en.py src/assets/illustrations/sections
import os, re, sys
d = sys.argv[1]
es = open(os.path.join(d, "concepts.es.svg")).read()
WORDS = ["THOUGHT", "UNDERSTANDING", "CREATIVITY", "AUTHORSHIP", "WORK"]
FONT = 'font-family="ui-monospace, Menlo, Consolas, monospace" font-size="56" fill="#111111" text-anchor="middle"'
accent = re.search(r'<g id="accent">.*?</g><!-- /accent -->', es, flags=re.S)        # the red accent, on the 4-letter row
es = es.replace(accent.group(0), "") if accent else es
base = re.sub(r'<text[^>]*>[^<]*</text>\n?|<circle[^>]*/>\n?', '', es).replace("</svg>", "")
out = []
for k, word in enumerate(WORDS):
    y = 210 + 125 * k
    for i, ch in enumerate(word): out.append(f'<text x="{330 + 54 * i}" y="{y}" {FONT}>{ch}</text>')
    xs = list(range(330 + 54 * len(word), 1681, 54))
    r0 = 4.9 + (11 - len(word)) * 0.28                     # shorter words start with larger dots, as in the original
    for j, x in enumerate(xs):
        r = r0 + (1.2 - r0) * j / max(1, len(xs) - 1)
        out.append(f'<circle cx="{x}" cy="{y - 18}" r="{r:.1f}" fill="#111111"/>')
open(os.path.join(d, "concepts.en.svg"), "w").write(base + "\n".join(out) + ("\n" + accent.group(0) if accent else "") + "\n</svg>\n")
