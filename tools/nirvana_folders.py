#!/usr/bin/env python3
"""Draw the folders in other colours (folder-red...) and with a symbol (folder-cloud...) from the plain one.

File managers offer these names when a folder gets its own colour (Dolphin's "New folder" dialog
and its properties, for one); without them each choice looks like the plain folder. The finished
SVGs are kept in icons/ like the rest of the artwork; run this only to draw them again:

  python3 tools/nirvana_folders.py

Colours are changed in OKLCH, which keeps the perceived light and shade of the original drawing
whatever the hue. Yellow and orange are lifted, since at the blue's lightness they turn to mud.
The symbols are white shapes on the front, like those of folder-music or folder-videos.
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

INK = 'fill="url(#symbol)"'
CUT = INK+' fill-rule="evenodd"'
LINE = 'fill="none" stroke="url(#symbol)" stroke-linecap="round" stroke-linejoin="round"'
# name: (title, shapes centred on the front, around 408,450). The holes let the folder show through.
SYMBOLS = {
    'cloud': ('Cloud', (
        f'<path d="M352 546A66 66 0 0 1 343 414.600A90 90 0 0 1 514 429.500A60 60 0 0 1 492 546Z" {INK} />',)),
    'development': ('Development', (
        f'<path d="M346 378L270 450L346 522M470 378L546 450L470 522M438 348L378 552" stroke-width="28" {LINE} />',)),
    'games': ('Games', (
        '<path d="M330 354H486C536 354 556 406 567 476C575 530 557 558 530 558C503 558 492 534 472 506H344'
        'C324 534 313 558 286 558C259 558 241 530 249 476C260 406 280 354 330 354Z'
        'M324 392V418H298V442H324V468H348V442H374V418H348V392Z'
        f'M446 448A17 17 0 1 0 480 448A17 17 0 1 0 446 448ZM486 412A17 17 0 1 0 520 412A17 17 0 1 0 486 412Z" {CUT} />',)),
    'mail': ('Mail', (
        f'<path d="M288 348H528Q558 348 558 378V522Q558 552 528 552H288Q258 552 258 522V378Q258 348 288 348Z" {INK} />',
        '<path d="M274 366L386 464Q408 482 430 464L542 366" fill="none" stroke="#2b7cf9" stroke-width="18"'
        ' stroke-linejoin="round" />')),
    'print': ('Print', (
        f'<path d="M342 324H474Q486 324 486 336V384H330V336Q330 324 342 324Z" {INK} />',
        '<path d="M288 402H528Q558 402 558 432V504Q558 528 534 528H510V474H306V528H282Q258 528 258 504V432'
        f'Q258 402 288 402ZM502 438A12 12 0 1 0 526 438A12 12 0 1 0 502 438Z" {CUT} />',
        f'<path d="M324 492H492V564Q492 582 474 582H342Q324 582 324 564ZM354 516V528H462V516ZM354 546V558H426V546Z" {CUT} />')),
    'tar': ('Compressed', (
        '<path d="'+''.join(f'M{356+52*(row % 2)} {228+30*row}h52v30h-52Z' for row in range(7))+f'" {INK} />',
        f'<path d="M372 450H444Q466 450 466 472V560Q466 596 430 596H386Q350 596 350 560V472Q350 450 372 450Z'
        f'M392 516Q382 516 382 526V552Q382 566 396 566H420Q434 566 434 552V526Q434 516 424 516Z" {CUT} />')),
    'temp': ('Temporary', (
        f'<path d="M322 318H494M322 582H494" stroke-width="28" {LINE} />',
        '<path d="M344 330V378C344 418 390 428 390 450C390 472 344 482 344 522V570M472 330V378C472 418 426 428 426 450'
        f'C426 472 472 482 472 522V570" stroke-width="22" {LINE} />',
        f'<path d="M370 386H446C440 412 408 420 408 440C408 420 376 412 370 386ZM366 560C368 526 392 512 408 496C424 512 448 526 450 560Z" {INK} />')),
    'important': ('Important', (
        '<path d="M552 450A144 144 0 1 0 264 450A144 144 0 1 0 552 450Z'
        f'M408 354C424 354 434 366 433 382L427 470C426 482 418 490 408 490C398 490 390 482 389 470L383 382C382 366 392 354 408 354Z'
        f'M430 526A22 22 0 1 0 386 526A22 22 0 1 0 430 526Z" {CUT} />',)),
}
GRADIENT = '''    <linearGradient id="symbol" gradientUnits="userSpaceOnUse" x1="408" y1="306" x2="408" y2="594">
      <stop offset="0" stop-color="#ffffff" />
      <stop offset="0.5" stop-color="#dfedff" />
      <stop offset="1" stop-color="#add0ff" />
    </linearGradient>
'''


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


def marked(text, name):
    """The SVG of the plain folder with the symbol `name` on its front."""
    title, shapes = SYMBOLS[name]
    text = text.replace('<title>Folder</title>', f'<title>{title} Folder</title>')
    text = text.replace('  </defs>\n', GRADIENT+'  </defs>\n')
    return text.replace('</svg>', ''.join(f'  {shape}\n' for shape in shapes)+'</svg>')


def draw(icons=ICONS):
    original = (icons/'folder_image.svg').read_text()
    for name in COLOURS:
        (icons/f'folder-{name}_image.svg').write_text(painted(original, name))
    for name in SYMBOLS:
        (icons/f'folder-{name}_image.svg').write_text(marked(original, name))
    return sorted([*COLOURS, *SYMBOLS])


if __name__ == '__main__':
    print('Drawn: '+', '.join(draw()))
