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
            arc = circular_arc(position, end, values[0], values[1], bool(values[3]), bool(values[4]))
            if arc:
                result.append(arc)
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


def circular_arc(start, end, rx, ry, large, sweep):
    if abs(rx-ry) > 1e-6:
        raise ValueError('Only circular arcs can be outlined')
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


def outline_path(path, width):
    """The area a round-capped, round-joined stroke of `width` covers, as path data."""
    half = width/2
    shapes = []
    for piece in segments(path):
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
