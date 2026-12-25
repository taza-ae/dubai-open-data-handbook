#!/usr/bin/env python3
"""Draws docs/img/dubai-property-law-timeline.svg: eight turning points picked from dubai-property-law-timeline.
The wording follows the what_changed column of that dataset. Standard library only."""
import os
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "img", "dubai-property-law-timeline.svg")
CARDS = [  # year label, acts, two lines, colour
    ("2006", "Law 7 and Regulation 3 of 2006", ["The property register; freehold for", "non-UAE nationals in set areas"], "#0B1D33"),
    ("2007", "Laws 8 and 16 of 2007", ["Escrow accounts for off-plan", "projects; the regulator RERA created"], "#0D9488"),
    ("2007 to 2008", "Laws 26 of 2007 and 33 of 2008", ["The landlord and tenant law:", "renewal, notice, eviction grounds"], "#0284C7"),
    ("2008", "Law 13 of 2008", ["The interim register for", "off-plan sales"], "#4F46E5"),
    ("2013", "Decree 26 of 2013", ["The Rental Disputes", "Settlement Centre"], "#DC2626"),
    ("2013", "Resolution 30, Decree 43 of 2013", ["The 4% fee on a registered sale;", "cap on rent increases, 0% to 20%"], "#F97316"),
    ("2019", "Laws 4 and 6 of 2019", ["RERA's role restated; jointly owned", "property and service charges"], "#0D9488"),
    ("2026", "Laws 3 and 4 of 2026", ["Quality and safety of buildings;", "shared housing"], "#0B1D33"),
]
W, H, AXIS, CW, CH = 1200, 560, 308, 240, 112
e = lambda s: s.replace("&", "&amp;")
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" role="img" aria-label="Dubai property law, eight turning points from 2006 to 2026">',
     f'<rect width="{W}" height="{H}" fill="#F8FAFC" rx="16"/>', f'<rect width="{W}" height="104" fill="#0B1D33" rx="16"/>', f'<rect y="80" width="{W}" height="24" fill="#0B1D33"/>',
     '<text x="48" y="46" fill="#FFFFFF" font-size="26" font-weight="700">Dubai property law: eight turning points</text>',
     '<text x="48" y="78" fill="#94A3B8" font-size="15">Picked from the 53 laws, decrees and resolutions of the dubai-property-law-timeline dataset</text>',
     '<text x="1152" y="46" text-anchor="end" fill="#FFFFFF" font-size="22" font-weight="800">taza<tspan fill="#F97316">.ae</tspan></text>',
     f'<line x1="60" y1="{AXIS}" x2="1140" y2="{AXIS}" stroke="#CBD5E1" stroke-width="4" stroke-linecap="round"/>']
for i, (year, acts, lines, col) in enumerate(CARDS):
    cx = 160 + 125 * i
    up = i % 2 == 0
    x = cx - CW / 2
    y = AXIS - 36 - CH if up else AXIS + 36
    o.append(f'<line x1="{cx}" y1="{AXIS - 10 if up else AXIS + 10}" x2="{cx}" y2="{y + CH if up else y}" stroke="{col}" stroke-width="2" stroke-dasharray="4 3"/>')
    o.append(f'<circle cx="{cx}" cy="{AXIS}" r="11" fill="{col}" stroke="#F8FAFC" stroke-width="3"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" fill="#FFFFFF" stroke="{col}" stroke-width="1.5" rx="10"/>')
    bw = 22 + 8 * len(year)
    o.append(f'<rect x="{x + 12}" y="{y + 12}" width="{bw}" height="22" fill="{col}" rx="5"/>')
    o.append(f'<text x="{x + 12 + bw / 2}" y="{y + 28}" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">{year}</text>')
    o.append(f'<text x="{x + 12}" y="{y + 56}" fill="#0F172A" font-size="13" font-weight="700">{e(acts)}</text>')
    for k, t in enumerate(lines):
        o.append(f'<text x="{x + 12}" y="{y + 78 + 17 * k}" fill="#475569" font-size="12">{e(t)}</text>')
o.append('<text x="48" y="532" fill="#0B1D33" font-size="13" font-weight="600">Source: Taza (https://taza.ae), dubai-handbook chapter 3, from dubai-property-law-timeline · official texts: Dubai Legislation Portal · CC BY 4.0</text>'.replace("dubai-handbook chapter 3, from ", ""))
o.append("</svg>")
open(OUT, "w").write("\n".join(o) + "\n")
print("wrote", OUT)
