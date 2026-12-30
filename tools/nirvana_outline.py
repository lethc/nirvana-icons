"""Turn a stroked drawing into filled shapes, for the *-symbolic icons.

GTK recolours a symbolic icon by overriding the fill of every path and leaves strokes as drawn, so those
icons cannot use strokes. `outline_path` replaces each segment of a path by the closed shape its stroke
covers, round caps included: a capsule for a line, a ring sector for a circular arc. Every shape runs
clockwise, so the non-zero fill rule paints their union. Curves are cut into short lines.
"""
from math import acos, ceil, copysign, cos, degrees, hypot, pi, sin
import re

TOKEN = re.compile(r'([MmLlHhVvCcSsQqAaZz])|([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)')
ARGUMENTS = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'A': 7}
CURVE_STEPS = 8


def number(value):
    text = f'{value:.2f}'.rstrip('0').rstrip('.')
    return '0' if text in ('-0', '') else text


def point(value):
    return number(value[0])+' '+number(value[1])


def segments(path):
    """The path as ('line', start, end) and ('arc', centre, radius, first angle, last angle) pieces.

    Arc angles grow clockwise on screen, and the last one is always the larger.
    """
    result = []
    position = opening = (0., 0.)
    control = None
    for command, values in commands(path):
        relative = command.islower()
        kind = command.upper()
        if kind == 'Z':
            if hypot(position[0]-opening[0], position[1]-opening[1]) > 1e-6:
                result.append(('line', position, opening))
            position, control = opening, None
            continue
        ox, oy = position if relative else (0., 0.)
        if kind == 'H':
            end = (values[0]+ox, position[1])
        elif kind == 'V':
            end = (position[0], values[0]+oy)
        else:
            end = (values[-2]+ox, values[-1]+oy)
        if kind == 'M':
            opening, control = end, None
        elif kind in 'LHV':
            result.append(('line', position, end))
            control = None
        elif kind == 'A':
            result.extend(arc_pieces(position, end, values))
            control = None
        else:
            if kind == 'Q':
                q = (values[0]+ox, values[1]+oy)
                first = tuple(a+(b-a)*2/3 for a, b in zip(position, q))
                second = tuple(a+(b-a)*2/3 for a, b in zip(end, q))
            elif kind == 'S':
                first = tuple(2*a-b for a, b in zip(position, control)) if control else position
                second = (values[0]+ox, values[1]+oy)
            else:
                first, second = (values[0]+ox, values[1]+oy), (values[2]+ox, values[3]+oy)
            previous = position
            for step in range(1, CURVE_STEPS+1):
                t = step/CURVE_STEPS
                here = tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
                             for a, b, c, d in zip(position, first, second, end))
                result.append(('line', previous, here))
                previous = here
            control = second
        position = end
    return result


def commands(path):
    """Yield (letter, values) with the repeated and implicit commands spelled out."""
    letter, values = None, []
    for name, value in TOKEN.findall(path):
        if name:
            if values:
                raise ValueError('Incomplete path: '+path)
            letter = name
            if name in 'Zz':
                yield name, []
            continue
        if letter is None or letter in 'Zz':
            raise ValueError('Path without a command: '+path)
        values.append(float(value))
        if len(values) == ARGUMENTS[letter.upper()]:
            yield letter, values
            values = []
            letter = {'M': 'L', 'm': 'l'}.get(letter, letter)
    if values:
        raise ValueError('Incomplete path: '+path)


def arc_pieces(start, end, values):
    """An arc command as pieces: one arc when it is circular, short lines when it is an ellipse."""
    rx, ry, turned, large, sweep = values[0], values[1], values[2], bool(values[3]), bool(values[4])
    if abs(rx-ry) < 1e-6:
        arc = circular_arc(start, end, rx, large, sweep)
        return [arc] if arc else []
    if turned:
        raise ValueError('A turned ellipse cannot be outlined')
    # A circle once its height is stretched to its width.
    stretch = rx/ry
    arc = circular_arc((start[0], start[1]*stretch), (end[0], end[1]*stretch), rx, large, sweep)
    if not arc:
        return []
    _, centre, radius, first, last = arc
    steps = max(2, ceil((last-first)/(pi/12)))
    stops = [on_circle(centre, radius, first+(last-first)*step/steps) for step in range(steps+1)]
    stops = [(x, y/stretch) for x, y in stops]
    return [('line', a, b) for a, b in zip(stops, stops[1:])]


def circular_arc(start, end, rx, large, sweep):
    dx, dy = end[0]-start[0], end[1]-start[1]
    chord = hypot(dx, dy)
    if chord < 1e-6:
        return None
    radius = max(rx, chord/2)
    height = (radius*radius-chord*chord/4)**.5
    side = 1 if large != sweep else -1
    middle = ((start[0]+end[0])/2, (start[1]+end[1])/2)
    centre = (middle[0]-side*-dy/chord*height*-1, middle[1]-side*dx/chord*height*-1)

    def angle(p):
        x, y = (p[0]-centre[0])/radius, (p[1]-centre[1])/radius
        return copysign(acos(max(-1, min(1, x))), y)

    first, last = (angle(start), angle(end)) if sweep else (angle(end), angle(start))
    while last <= first:
        last += 2*pi
    return 'arc', centre, radius, first, last


def dashed(pieces, on, off):
    """The parts of the pieces that a dash pattern leaves drawn."""
    result = []
    travelled = 0.
    for piece in pieces:
        if piece[0] == 'line':
            length = hypot(piece[2][0]-piece[1][0], piece[2][1]-piece[1][1])
        else:
            length = piece[2]*(piece[4]-piece[3])
        position = 0.
        while length-position > 1e-6:
            phase = travelled % (on+off)
            step = min(length-position, (on if phase < on else on+off)-phase)
            # A step too short to see would never end.
            step = max(step, 1e-6)
            if phase < on:
                a, b = position/length, (position+step)/length
                if piece[0] == 'line':
                    start, end = piece[1], piece[2]
                    result.append(('line', *(tuple(s+(e-s)*t for s, e in zip(start, end)) for t in (a, b))))
                else:
                    turn = piece[4]-piece[3]
                    result.append(('arc', piece[1], piece[2], piece[3]+turn*a, piece[3]+turn*b))
            position += step
            travelled += step
    return result


def mirrored(path):
    """The path seen in a mirror, left for right, on the 24-unit canvas."""
    result = ''
    for command, values in commands(path):
        kind, edge = command.upper(), 0 if command.islower() else 24
        if kind == 'A':
            values = [*values[:2], -values[2], values[3], 1-values[4], edge-values[5], values[6]]
        elif kind == 'H':
            values = [edge-values[0]]
        elif kind not in 'VZ':
            values = [value if index % 2 else edge-value for index, value in enumerate(values)]
        result += command+' '.join(f'{value:.4f}'.rstrip('0').rstrip('.') for value in values)
    return result


def outline_path(path, width, dash=None):
    """The area a round-capped, round-joined stroke of `width` covers, as path data."""
    half = width/2
    shapes = []
    pieces = segments(path)
    for piece in dashed(pieces, *dash) if dash else pieces:
        if piece[0] == 'line':
            shapes.append(capsule(piece[1], piece[2], half))
        else:
            _, centre, radius, first, last = piece
            if radius <= half*1.02:
                # No room for an inner edge: short chords do the same job.
                steps = max(2, ceil((last-first)/(pi/6)))
                stops = [on_circle(centre, radius, first+(last-first)*i/steps) for i in range(steps+1)]
                shapes.extend(capsule(a, b, half) for a, b in zip(stops, stops[1:]))
            else:
                shapes.append(ring_sector(centre, radius, first, last, half))
    return ''.join(shapes)


def on_circle(centre, radius, angle):
    return centre[0]+radius*cos(angle), centre[1]+radius*sin(angle)


def capsule(start, end, half):
    length = hypot(end[0]-start[0], end[1]-start[1])
    along = ((end[0]-start[0])/length, (end[1]-start[1])/length) if length else (1., 0.)
    side = (along[1]*half, -along[0]*half)
    cap = f'A{number(half)} {number(half)} 0 0 1 '
    return (f'M{point((start[0]+side[0], start[1]+side[1]))}L{point((end[0]+side[0], end[1]+side[1]))}'
            f'{cap}{point((end[0]-side[0], end[1]-side[1]))}L{point((start[0]-side[0], start[1]-side[1]))}'
            f'{cap}{point((start[0]+side[0], start[1]+side[1]))}z')


def ring_sector(centre, radius, first, last, half):
    outer, inner = radius+half, radius-half
    large = int(degrees(last-first) > 180)
    cap = f'A{number(half)} {number(half)} 0 0 1 '
    return (f'M{point(on_circle(centre, outer, first))}A{number(outer)} {number(outer)} 0 {large} 1 '
            f'{point(on_circle(centre, outer, last))}{cap}{point(on_circle(centre, inner, last))}'
            f'A{number(inner)} {number(inner)} 0 {large} 0 {point(on_circle(centre, inner, first))}'
            f'{cap}{point(on_circle(centre, outer, first))}z')
