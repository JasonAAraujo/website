# Investigación: a punched card carrying the program's name in real punch-card code
# (one column per character, IBM 029 style), in Spanish or English, with "MONTEVIDEO, URUGUAY"
# printed at the bottom right and a slow red punch that travels down the column of the final
# "8" of "2028" and settles on row 8, where that digit is punched.
# Run: python3 scripts/illustrations/program-punchcard.py src/assets/illustrations
import os, sys
HEAD = {"es": "INTELIGENCIA ARTIFICIAL Y CULTURA 2027-2028", "en": "ARTIFICIAL INTELLIGENCE AND CULTURE 2027-2028"}
PLACE = "MONTEVIDEO, URUGUAY"
INK, CARD, DIGIT, RED = "#111111", "#F4F0E4", "#8A8478", "#C8102E"
ROWS = [12, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]                      # top to bottom
def col_x(c): return 65.25 + c * 10.5
ROW_Y = [209.0, 236.2, 263.3, 290.5, 317.7, 344.8, 372.0, 399.2, 426.3, 453.5, 480.7, 507.8]   # as on the original card
def row_y(r): return ROW_Y[ROWS.index(r)]
DIGIT_Y = [276.4, 303.6, 330.8, 357.9, 385.1, 412.2, 439.4, 466.6, 493.8, 520.9]   # printed digits, rows 0-9
def punches(ch):
    if ch.isdigit(): return [int(ch)]
    if "A" <= ch <= "I": return [12, ord(ch) - ord("A") + 1]
    if "J" <= ch <= "R": return [11, ord(ch) - ord("J") + 1]
    if "S" <= ch <= "Z": return [0, ord(ch) - ord("S") + 2]
    return {" ": [], "-": [11], ",": [0, 8, 3], ".": [12, 8, 3]}[ch]
def card(lang):
    head = HEAD[lang]
    o = [f'<svg width="100%" height="100%" preserveAspectRatio="xMidYMid slice" viewBox="0 0 960 720" role="img" aria-label="" style="display:block">',
         f'<rect width="960" height="720" fill="{INK}"></rect>',
         f'<path d="M58 162 L930 162 L930 558 L30 558 L30 190 Z" fill="{CARD}"></path>']
    holes = set()
    for c, ch in enumerate(head):
        if ch != " ": o.append(f'<text x="{col_x(c):.1f}" y="178.0" font-family="IBM Plex Mono, monospace" font-size="9.5" fill="{INK}" text-anchor="middle">{ch}</text>')
        for r in punches(ch):
            holes.add((c, r)); o.append(f'<rect x="{col_x(c) - 3.05:.1f}" y="{row_y(r):.1f}" width="6.1" height="19.2" fill="{INK}"></rect>')
    for r in range(10):
        for c in range(80):
            if (c, r) not in holes:
                o.append(f'<text x="{col_x(c):.1f}" y="{DIGIT_Y[r]:.1f}" font-family="IBM Plex Mono, monospace" font-size="7" fill="{DIGIT}" text-anchor="middle">{r}</text>')
    # printed place, bottom right
    o.append(f'<text x="{col_x(79) + 3:.1f}" y="546.0" font-family="IBM Plex Mono, monospace" font-size="9.5" letter-spacing="1.2" fill="{INK}" text-anchor="end">{PLACE}</text>')
    # the red punch: down the column of the last "8", settling on row 8
    c8 = len(head) - 1; x = col_x(c8) - 3.05; y_end = row_y(8); y_start = row_y(12) - 26
    o.append(f'<style>.pc-red{{animation:pc-red 14s ease-in-out infinite}}'
             f'@keyframes pc-red{{0%{{transform:translateY({y_start - y_end:.1f}px);opacity:0}}6%{{opacity:1}}'
             f'55%,82%{{transform:translateY(0);opacity:1}}94%,100%{{transform:translateY(0);opacity:0}}}}'
             f'@media (prefers-reduced-motion: reduce){{.pc-red{{animation:none;opacity:1}}}}</style>')
    o.append(f'<rect class="pc-red" x="{x:.1f}" y="{y_end:.1f}" width="6.1" height="19.2" rx="1.5" fill="{RED}"></rect>')
    o.append("</svg>")
    return "\n".join(o) + "\n"
if __name__ == "__main__":
    for lang in ("es", "en"):
        open(os.path.join(sys.argv[1], f"program-punchcard.{lang}.svg"), "w").write(card(lang))
