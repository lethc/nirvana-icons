#!/usr/bin/env python3
"""Draw the coloured folders (folder-red, folder-green...) from the blue one.

File managers offer these names when a folder gets its own colour (Dolphin's "New folder" dialog
and its properties, for one); without them each choice looks like the plain folder. The finished
SVGs are kept in icons/ like the rest of the artwork; run this only to draw them again:

  python3 tools/nirvana_folders.py

Colours are changed in OKLCH, which keeps the perceived light and shade of the original drawing
whatever the hue. Yellow and orange are lifted, since at the blue's lightness they turn to mud.
"""
import math
from pathlib import Path
import re

ICONS = Path(__file__).resolve().parents[1]/'icons'
COLOUR = re.compile(r'#([0-9a-fA-F]{6})\b')
# Hue of the drawing's blue, around which its own small hue changes turn.
REFERENCE = 262.0
# name: (hue, chroma factor, lightness: above 0 towards white, below 0 towards black,
#        turn of the hue in the shadows, in degrees)
COLOURS = {
    'red': (25, 1.05, -.06, 0),
    'orange': (55, 1.00, .18, -14),
    'yellow': (92, 1.00, .46, -26),
    'green': (148, .95, .04, 6),
    'cyan': (208, .85, .14, 10),
    'violet': (300, 1.00, -.04, 0),
    'magenta': (350, 1.10, .02, 0),
    'brown': (50, .46, -.22, 0),
    'grey': (262, .09, 0, 0),
    'black': (262, .08, -.38, 0),
}
# The folder as it is drawn: build_theme.py makes folder-blue an alias of folder.
ORIGINAL = 'blue'
NAMES = tuple('folder-'+name for name in (*COLOURS, ORIGINAL))


def _linear(value):
    return value/12.92 if value <= .04045 else ((value+.055)/1.055)**2.4


def _gamma(value):
    value = min(1., max(0., value))
    return 12.92*value if value <= .0031308 else 1.055*value**(1/2.4)-.055


def oklch(red, green, blue):
    """Lightness, chroma and hue (degrees) of an sRGB colour with channels in 0..1."""
    red, green, blue = _linear(red), _linear(green), _linear(blue)
    long = (.4122214708*red+.5363325363*green+.0514459929*blue)**(1/3)
    medium = (.2119034982*red+.6806995451*green+.1073969566*blue)**(1/3)
    short = (.0883024619*red+.2817188376*green+.6299787005*blue)**(1/3)
    a = 1.9779984951*long-2.4285922050*medium+.4505937099*short
    b = .0259040371*long+.7827717662*medium-.8086757660*short
    return (.2104542553*long+.7936177850*medium-.0040720468*short, math.hypot(a, b),
            math.degrees(math.atan2(b, a)) % 360)


def from_oklch(lightness, chroma, hue):
    """An sRGB colour; the chroma is reduced until it fits the gamut."""
    for _ in range(80):
        a, b = chroma*math.cos(math.radians(hue)), chroma*math.sin(math.radians(hue))
        long = (lightness+.3963377774*a+.2158037573*b)**3
        medium = (lightness-.1055613458*a-.0638541728*b)**3
        short = (lightness-.0894841775*a-1.2914855480*b)**3
        rgb = (4.0767416621*long-3.3077115913*medium+.2309699292*short,
               -1.2684380046*long+2.6097574011*medium-.3413193965*short,
               -.0041960863*long-.7034186147*medium+1.7076147010*short)
        if all(-.001 <= value <= 1.001 for value in rgb):
            return tuple(map(_gamma, rgb))
        chroma *= .97
    return (_gamma(lightness**3),)*3


def painted(text, name):
    """The SVG of the blue folder in the colour `name`."""
    target, factor, lift, turn = COLOURS[name]

    def paint(match):
        lightness, chroma, hue = oklch(*(int(match[1][i:i+2], 16)/255 for i in (0, 2, 4)))
        shade = max(0., min(1., (.72-lightness)/.35))
        lightness = lightness+(1-lightness)*lift if lift > 0 else lightness*(1+lift)
        colour = from_oklch(lightness, chroma*factor, (target+(hue-REFERENCE)*.5+turn*shade) % 360)
        return '#%02x%02x%02x' % tuple(round(value*255) for value in colour)

    return COLOUR.sub(paint, text).replace('<title>Folder</title>', f'<title>{name.title()} Folder</title>')


def draw(icons=ICONS):
    original = (icons/'folder_image.svg').read_text()
    for name in COLOURS:
        (icons/f'folder-{name}_image.svg').write_text(painted(original, name))
    return sorted(COLOURS)


if __name__ == '__main__':
    print('Drawn: '+', '.join(draw()))
