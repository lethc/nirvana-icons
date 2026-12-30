"""What the larger sets of drawings are put together from: scaled copies, corner marks and letters."""
from nirvana_actions import ICONS
from nirvana_outline import commands
from nirvana_shapes import body, circle, rect


def placed(shapes, scale=1., dx=0., dy=0.):
    """The drawing scaled about the corner of the canvas and then moved. Strokes keep their width."""
    return [(paint, moved(path, scale, scale, dx, dy)) for paint, path in shapes]


def moved(path, sx, sy, dx, dy):
    result = ''
    for command, values in commands(path):
        kind = command.upper()
        ox, oy = (0, 0) if command.islower() else (dx, dy)
        if kind == 'A':
            values = [values[0]*sx, values[1]*sy, *values[2:5], values[5]*sx+ox, values[6]*sy+oy]
        elif kind == 'H':
            values = [values[0]*sx+ox]
        elif kind == 'V':
            values = [values[0]*sy+oy]
        else:
            values = [value*sy+oy if index % 2 else value*sx+ox for index, value in enumerate(values)]
        result += command+' '.join(f'{value:.2f}'.rstrip('0').rstrip('.') for value in values)
    return result


def small(shapes, x, y, scale=.5):
    """A reduced copy centred on x, y."""
    return placed(shapes, scale, x-12*scale, y-12*scale)


def line(path, paint='s'):
    return [(paint, path)]


def dot(x, y, radius=1.1, paint='d'):
    return [(paint, circle(x, y, radius))]


# Corner marks, centred on 18.6, 18.4.
MARKS = {
    'plus': line('M18.6 15.8V21M16 18.4h5.2'),
    'minus': line('M16 18.4h5.2'),
    'cross': line('M16.7 16.5l3.8 3.8M20.5 16.5l-3.8 3.8'),
    'tick': line('M15.8 18.6l1.9 1.9 3.6-4'),
    'up': line('M18.6 21v-5.2M16.4 17.8l2.2-2.2 2.2 2.2'),
    'down': line('M18.6 15.6v5.2M16.4 18.8l2.2 2.2 2.2-2.2'),
    'right': line('M15.8 18.4H21M18.8 16.2l2.2 2.2-2.2 2.2'),
    'left': line('M21.2 18.4H16M18.2 16.2 16 18.4l2.2 2.2'),
    'pencil': line('M16 21l.5-2.1 3.3-3.3 1.6 1.6-3.3 3.3z'),
    'lock': [('d', rect(15.6, 17.8, 6, 4.4, 1.3)), ('s', 'M17.1 17.8v-1a1.5 1.5 0 0 1 3 0v1')],
    'bang': line('M18.6 14.8v3.4') + dot(18.6, 21),
    'query': line('M16.8 16.2a1.8 1.8 0 1 1 2.7 1.6c-.6.4-.9.7-.9 1.2') + dot(18.6, 21.4, 1),
    'dot': dot(18.6, 18.4, 2.2),
    'red-dot': dot(18.6, 18.4, 2.2, 'dn'),
    'play': line('M17.2 16v4.8l4-2.4z', 'd'),
    'pause': line('M17.3 16.2v4.4M20.1 16.2v4.4'),
    'stop': [('d', rect(16.6, 16.4, 4.2, 4.2, 1))],
    'clock': line(circle(18.4, 18.4, 3)) + line('M18.4 17v1.5l1 .6'),
    'turn': line('M21 17.2a2.9 2.9 0 1 0 .2 2M21.4 15.4v2.2h-2.2'),
    'gear': line(circle(18.6, 18.4, 1.7)) + line('M18.6 15.4v.6M18.6 20.8v.6M15.6 18.4h.6M21 18.4h.6'),
    'star': line('M18.6 15.2l1 2.1 2.3.3-1.7 1.6.4 2.3-2-1.1-2 1.1.4-2.3-1.7-1.6 2.3-.3z', 'd'),
    'link': line('M17.6 18.4h2M17 16.8h-.4a1.6 1.6 0 0 0 0 3.2h.4M20.2 16.8h.4a1.6 1.6 0 0 1 0 3.2h-.4'),
    'eye': line('M15.6 18.4c1.8-2.6 4.2-2.6 6 0-1.8 2.6-4.2 2.6-6 0z') + dot(18.6, 18.4, .9),
    'wave': line('M16 17.4c.9-1 1.7-1 2.6 0s1.7 1 2.6 0M16 20c.9-1 1.7-1 2.6 0s1.7 1 2.6 0'),
}


def badge(shapes, mark):
    """The drawing a little smaller, towards the top left, with a mark in the other corner."""
    return placed(shapes, .76, .4, .4) + MARKS[mark]


# A narrow alphabet of strokes, each letter in a box of 4 by 6.
LETTERS = {
    'A': 'M0 6 2 0 4 6M.8 4h2.4', 'B': 'M0 3H2.2a1.5 1.5 0 0 0 0-3H0V6H2.5a1.5 1.5 0 0 0 0-3',
    'C': 'M4 1C3.4 .3 2.8 0 2.2 0 .8 0 0 1.2 0 3s.8 3 2.2 3c.6 0 1.2-.3 1.8-1', 'D': 'M0 0h1.4C3.2 0 4 1.2 4 3S3.2 6 1.4 6H0z',
    'E': 'M3.6 0H0v6h3.6M0 3h3', 'F': 'M3.6 0H0v6M0 3h3', 'G': 'M4 1C3.4 .3 2.8 0 2.2 0 .8 0 0 1.2 0 3s.8 3 2.2 3C3.4 6 4 5.2 4 4V3.4H2.4',
    'H': 'M0 0v6M4 0v6M0 3h4', 'I': 'M2 0v6', 'J': 'M3.4 0v4.2C3.4 5.4 2.8 6 1.8 6 .8 6 .2 5.4 0 4.6', 'K': 'M0 0v6M3.8 0 0 3.6M1.4 2.4 4 6',
    'L': 'M0 0v6h3.6', 'M': 'M0 6V0l2 3.4L4 0v6', 'N': 'M0 6V0l4 6V0', 'O': 'M2 0C.8 0 0 1.2 0 3s.8 3 2 3 2-1.2 2-3S3.2 0 2 0z',
    'P': 'M0 6V0h2.2a1.7 1.7 0 0 1 0 3.4H0', 'Q': 'M2 0C.8 0 0 1.2 0 3s.8 3 2 3 2-1.2 2-3S3.2 0 2 0zM2.6 4.4 4 6.4', 'R': 'M0 6V0h2.2a1.7 1.7 0 0 1 0 3.4H0M2 3.4 4 6',
    'S': 'M3.8 1C3.3 .3 2.7 0 2 0 .9 0 .2 .6 .2 1.5 .2 3.4 3.8 2.6 3.8 4.5 3.8 5.4 3.1 6 2 6 1.2 6 .5 5.7 0 5', 'T': 'M0 0h4M2 0v6',
    'U': 'M0 0v3.8C0 5.2 .8 6 2 6s2-.8 2-2.2V0', 'V': 'M0 0l2 6 2-6', 'W': 'M0 0l1 6 1-4.4L3 6l1-6', 'X': 'M0 0l4 6M4 0 0 6', 'Y': 'M0 0l2 3 2-3M2 3v3', 'Z': 'M0 0h4L0 6h4',
    '0': 'M2 0C.8 0 0 1.2 0 3s.8 3 2 3 2-1.2 2-3S3.2 0 2 0z', '1': 'M.6 1.3 2.2 0v6', '2': 'M.2 1.4C.4 .5 1.1 0 2 0c1.1 0 1.8 .7 1.8 1.6C3.8 3 1.6 4.2 0 6h4',
    '3': 'M.2 .6C.7 .2 1.3 0 2 0c1 0 1.7 .6 1.7 1.4S3 2.8 1.6 2.8C3 2.8 3.9 3.4 3.9 4.4 3.9 5.4 3.1 6 2 6 1.2 6 .5 5.8 0 5.3', '4': 'M3 6V0L0 4.2h4',
    '5': 'M3.6 0H.6L.3 2.6C.8 2.3 1.3 2.2 1.8 2.2 3.1 2.2 3.9 3 3.9 4.1S3.1 6 1.8 6C1.1 6 .5 5.8 0 5.4', '6': 'M3.4 .4C1.4 .4 0 2 0 4.1 0 5.3 .8 6 2 6s2-.8 2-1.9S3.2 2.3 2 2.3C1.1 2.3 .4 2.7 0 3.6',
    '8': 'M2 2.8C.9 2.8 .3 2.2 .3 1.4S1 0 2 0s1.7 .6 1.7 1.4S3.1 2.8 2 2.8zM2 2.8C.8 2.8 0 3.5 0 4.4S.8 6 2 6s2-.7 2-1.6S3.2 2.8 2 2.8z',
    '%': 'M3.8 .4 .2 5.6M.9 0a.9 .9 0 1 0 .01 0zM3.1 4.2a.9 .9 0 1 0 .01 0z', '+': 'M0 3h4M2 1v4', '-': 'M.4 3h3.2', '.': 'M2 6h.01', '/': 'M3.6 0 .4 6', '#': 'M1.4 .4 .8 5.6M3.2 .4 2.6 5.6M.2 2h3.8M0 4h3.8',
    '$': 'M3.6 1.4C3.2 .9 2.7 .7 2 .7 1 .7 .4 1.2 .4 1.9 .4 3.6 3.7 2.7 3.7 4.3 3.7 5 3 5.4 2 5.4 1.2 5.4 .6 5.2 .2 4.6M2 -.3V6.3', '?': 'M.3 1.5C.4 .6 1 0 2 0s1.8 .6 1.8 1.6C3.8 2.8 2 3 2 4.2M2 6h.01', '!': 'M2 0v3.8M2 6h.01',
    '=': 'M.2 2h3.6M.2 4.2h3.6', '~': 'M0 3.4C.7 2.4 1.4 2.4 2 3s1.3 .6 2-.4', ' ': '',
}


def word(text, x=12, y=12, height=8., gap=1.5, paint='s', stretch=1.):
    """Capital letters centred on x, y."""
    size = height/6
    step = 4*size*stretch+gap*size
    left = x-(step*len(text)-gap*size)/2
    path = ''.join(moved(LETTERS[letter], size*stretch, size, left+index*step, y-height/2)
                   for index, letter in enumerate(text) if LETTERS[letter])
    return [(paint, path)]


def tile(shapes):
    """A rounded frame around a sign."""
    return body(rect(3.4, 3.4, 17.2, 17.2, 4)) + shapes


def _existing():
    import nirvana_status
    import nirvana_symbols
    drawings = nirvana_symbols.DRAWINGS+nirvana_status.DRAWINGS
    found = {name.removesuffix('-symbolic'): shapes for shapes, names in drawings for name in names}
    found.update({name: shapes for shapes, names in drawings for name in names})
    found.update(ICONS)
    return found


EXISTING = {}


def like(name):
    """The drawing that another name already has."""
    if not EXISTING:
        EXISTING.update(_existing())
    return EXISTING[name]
