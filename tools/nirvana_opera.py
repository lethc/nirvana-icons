#!/usr/bin/env python3
"""Draw the icons of the other Opera editions for Linux from the plain one: GX, Developer and Beta.

Deepin ships only the Opera icon. Opera GX is the outline of the same three curves in its own red; the
other two are Opera with a label, like Deepin's own Edge Beta and Dev. The finished SVGs are kept in
icons/ like the rest of the artwork; run this only to draw them again:

  python3 tools/nirvana_opera.py

There are no clip paths and no text: Qt draws neither of them as librsvg does.
"""
from math import cos, hypot, pi, sin
from pathlib import Path
import re

ICONS = Path(__file__).resolve().parents[1]/'icons'
CENTRE = 384
RADIUS = 224
LINE = 32
# The edge of the front ribbon: the middle of its line.
RIBBON = (436.3, 165, 197.4)
INK = '#10151d'
B = 'M0 0V92H28A23 23 0 0 0 28 44H0M0 0H25A22 22 0 0 1 25 44'
LABELS = {
    'beta': ('#4fe3ff', 360, B+'M82 0V92H128M82 0H128M82 45H121M146 0H206M176 0V92M218 92L251 0L284 92M230 62H272'),
    'developer': ('#9bef0f', 308, 'M0 0V92H20A46 46 0 0 0 20 0ZM98 0V92H144M98 0H144M98 45H137M164 0L198 92L232 0'),
}


def ribbon_ends():
    """Where the line of the ribbon meets the ring; past there it would stick out of the disc."""
    x, rx, ry = RIBBON
    steps = (pi*i/3000 for i in range(3001))
    angle = next(a for a in steps if hypot(x+rx*cos(a)-CENTRE, ry*sin(a)) <= RADIUS-LINE/2)
    return x+rx*cos(angle), ry*sin(angle)


def ring():
    x, y = ribbon_ends()
    _, rx, ry = RIBBON
    line = f'fill="none" stroke="url(#ring)" stroke-width="{LINE}"'
    return (f'  <circle cx="{CENTRE}" cy="{CENTRE}" r="{RADIUS-LINE/2:g}" {line} />\n'
            f'  <path d="M{x:.2f} {CENTRE-y:.2f}A{rx} {ry} 0 1 0 {x:.2f} {CENTRE+y:.2f}" {line} />\n'
            '  <path d="M418 212C468 226 507.8 300 507.8 384S468 542 418 556C452 526 467 462 467 384S452 242 418 212Z" fill="url(#ring)" />\n')


def label(colour, width, letters):
    left = 700-width
    return (f'  <rect x="{left}" y="548" width="{width}" height="164" rx="34" fill="#0d1522" fill-opacity=".18" />\n'
            f'  <rect x="{left}" y="540" width="{width}" height="164" rx="34" fill="{colour}" />\n'
            f'  <path transform="translate({left+38} 576)" d="{letters}" fill="none" stroke="{INK}" stroke-width="17" '
            'stroke-linecap="round" stroke-linejoin="round" />\n')


def titled(text, title, description):
    text = re.sub(r'(<title[^>]*>).*?(</title>)', rf'\g<1>{title}\2', text)
    return re.sub(r'(<desc[^>]*>).*?(</desc>)', rf'\g<1>{description}\2', text)


def drawings(original):
    """{icon name: SVG} of the three editions."""
    head, tail = original[:original.index('</g>')+5], '</svg>\n'
    gradient = ('    <linearGradient id="ring" x1="384" y1="160" x2="384" y2="608" gradientUnits="userSpaceOnUse">\n'
                '      <stop offset="0" stop-color="#ff3d6b" />\n      <stop offset="1" stop-color="#e3063b" />\n    </linearGradient>\n  </defs>')
    result = {'opera-gx': titled(head.replace('</defs>', gradient.lstrip(), 1), 'Opera GX',
                                 'The outline of the Opera ribbon in the red of GX, on the same pale tile.')+ring()+tail}
    for edition, parts in LABELS.items():
        result['opera-'+edition] = titled(original[:original.rindex('</svg>')], 'Opera '+edition.capitalize(),
                                          f'The Opera icon with a label for the {edition} edition.')+label(*parts)+tail
    return result


def draw(icons=ICONS):
    made = drawings((icons/'opera_image.svg').read_text())
    for name, text in made.items():
        (icons/(name+'_image.svg')).write_text(text)
    return sorted(made)


if __name__ == '__main__':
    print('Drawn: '+', '.join(draw()))
