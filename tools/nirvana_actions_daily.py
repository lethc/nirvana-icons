"""The everyday action icons that the first four sets left with the Sevi artwork.

Dolphin's split button ("Close" with view-left-close / view-right-close), tags, archives, users,
preferences, the places folders (recent, saved search, stash, tag), a few system and window
actions, and the symbolic go-* arrows that GTK file choosers ask for. `MORE` holds the new
drawings and `ALIASES` maps a name onto a drawing that already says the same thing, as in
nirvana_actions_more.py.

The symbolic arrows are the one exception to the stroked style. GTK recolours a *-symbolic icon by
overriding the fill of every path, and leaves strokes as drawn, so a stroked arrow would come out
filled and black. They are drawn as filled outlines instead (`outline`), which every toolkit paints
in the text colour.
"""
from math import cos, hypot, radians, sin

from nirvana_actions_more import FOLDER
from nirvana_shapes import FRAME, body, circle, rect

SQRT_HALF = .70710678


def _n(value):
    text = f'{value:.2f}'.rstrip('0').rstrip('.')
    return '0' if text in ('-0', '') else text


def _xy(point):
    return f'{_n(point[0])} {_n(point[1])}'


def rounded_polygon(points, radius):
    """A closed polygon whose corners are cut by quadratic curves of about `radius`."""
    count = len(points)
    commands = []
    for i, corner in enumerate(points):
        before, after = points[i-1], points[(i+1) % count]
        to_before = (before[0]-corner[0], before[1]-corner[1])
        to_after = (after[0]-corner[0], after[1]-corner[1])
        length_before, length_after = hypot(*to_before), hypot(*to_after)
        cut = min(radius, length_before/2, length_after/2)
        start = (corner[0]+to_before[0]/length_before*cut, corner[1]+to_before[1]/length_before*cut)
        end = (corner[0]+to_after[0]/length_after*cut, corner[1]+to_after[1]/length_after*cut)
        commands.append(('M' if i == 0 else 'L')+_xy(start)+'Q'+_xy(corner)+' '+_xy(end))
    return ''.join(commands)+'z'


def outline(polylines, width):
    """Strokes with round caps and joins as filled shapes: one capsule per segment.

    Every capsule runs the same way round, so the non-zero fill rule paints their union.
    """
    radius = width/2
    capsules = []
    for points in polylines:
        for start, end in zip(points, points[1:]):
            length = hypot(end[0]-start[0], end[1]-start[1])
            along = ((end[0]-start[0])/length, (end[1]-start[1])/length)
            side = (-along[1]*radius, along[0]*radius)
            a = (start[0]+side[0], start[1]+side[1])
            b = (end[0]+side[0], end[1]+side[1])
            c = (end[0]-side[0], end[1]-side[1])
            d = (start[0]-side[0], start[1]-side[1])
            capsules.append(f'M{_xy(a)}L{_xy(b)}A{_n(radius)} {_n(radius)} 0 0 0 {_xy(c)}'
                            f'L{_xy(d)}A{_n(radius)} {_n(radius)} 0 0 0 {_xy(a)}z')
    return ''.join(capsules)


def tag(cx=12, cy=12, scale=1.):
    """A price-tag outline pointing down and to the right, and the centre of its hole."""
    turn = radians(45)
    shape = [(-7, -4.2), (3.2, -4.2), (7, 0), (3.2, 4.2), (-7, 4.2)]

    def place(x, y):
        return (cx+scale*(x*cos(turn)-y*sin(turn))+scale*1.345, cy+scale*(x*sin(turn)+y*cos(turn))+scale*1.345)

    return rounded_polygon([place(x, y) for x, y in shape], 1.5*scale), place(-4.6, 0)


TAG, TAG_HOLE = tag()
TAG_PARTS = body(TAG) + [('d', circle(TAG_HOLE[0], TAG_HOLE[1], 1.05))]
SMALL_TAG = tag(12, 13.4, .5)[0]


def diagonal(points, centre=(12, 12)):
    """Points given along (u) and across (v) a line that runs up and to the right."""
    return [(centre[0]+(u+v)*SQRT_HALF, centre[1]+(v-u)*SQRT_HALF) for u, v in points]


def diagonal_line(u1, v1, u2, v2):
    start, end = diagonal([(u1, v1), (u2, v2)])
    return f'M{_xy(start)}L{_xy(end)}'


def diagonal_box(u1, u2, half_width, radius=1.2):
    return rounded_polygon(diagonal([(u1, -half_width), (u2, -half_width), (u2, half_width), (u1, half_width)]), radius)


def gear():
    points = []
    for tooth in range(8):
        centre = tooth*45
        for offset, ring in ((-17, 6.7), (-10, 8.9), (10, 8.9), (17, 6.7)):
            angle = radians(centre+offset)
            points.append((12+ring*cos(angle), 12+ring*sin(angle)))
    return rounded_polygon(points, .8)


ARCHIVE = body(rect(5, 3.5, 14, 17, 3)) + [('sd', 'M12 4.2V10.6')]
RIGHT_HALF = 'M12 4.5h5A3.5 3.5 0 0 1 20.5 8v8a3.5 3.5 0 0 1-3.5 3.5h-5z'
LEFT_HALF = 'M12 4.5H7A3.5 3.5 0 0 0 3.5 8v8A3.5 3.5 0 0 0 7 19.5h5z'
PERSON = [('s', circle(12, 8.2, 3.5)), ('s', 'M5.2 19.8v-.5a5.2 5.2 0 0 1 5.2-5.2h3.2a5.2 5.2 0 0 1 5.2 5.2v.5')]
PERSON_AND_LINES = [('s', circle(8.2, 8.2, 3)), ('s', 'M3.4 19.6v-.5a4.7 4.7 0 0 1 4.7-4.7h.2a4.7 4.7 0 0 1 4.7 4.7v.5'),
                    ('s', 'M15 7h5M15 11.6h5M16.5 16.2H20')]

SYMBOLIC_WIDTH = 2.1
CHEVRONS = {
    'go-up-symbolic': [[(5.4, 14.8), (12, 8.2), (18.6, 14.8)]],
    'go-down-symbolic': [[(5.4, 9.2), (12, 15.8), (18.6, 9.2)]],
    'go-previous-symbolic': [[(14.8, 5.4), (8.2, 12), (14.8, 18.6)]],
    'go-next-symbolic': [[(9.2, 5.4), (15.8, 12), (9.2, 18.6)]],
}
HOUSE = [[(3.6, 11.6), (12, 4.6), (20.4, 11.6)],
         [(5.8, 10), (5.8, 19.4), (9.8, 19.4), (9.8, 15), (14.2, 15), (14.2, 19.4), (18.2, 19.4), (18.2, 10)]]

MORE = {
    # The split buttons: the half that closes carries the red cross, the other keeps the faint body.
    'view-left-close': [('f', RIGHT_HALF), ('s', FRAME), ('s', 'M12 4.5v15'), ('n', 'M6.05 10.3l3.4 3.4M9.45 10.3l-3.4 3.4')],
    'view-right-close': [('f', LEFT_HALF), ('s', FRAME), ('s', 'M12 4.5v15'), ('n', 'M14.55 10.3l3.4 3.4M17.95 10.3l-3.4 3.4')],
    'view-unsplit-effect': body(FRAME) + [('s', 'M3.5 9.6h17')],
    'view-presentation': body(rect(3.5, 4, 17, 11.5, 3)) + [('s', 'M12 15.5v4M8.5 20h7M10.6 7.6v4.2l3.4-2.1z')],
    # tags
    'tag': TAG_PARTS,
    'tag-new': TAG_PARTS + [('s', 'M14.2 12.4v3.6M12.4 14.2H16')],
    'tag-delete': body(TAG, 'n') + [('d', circle(TAG_HOLE[0], TAG_HOLE[1], 1.05)), ('n', 'M12.6 12.6l3.2 3.2M15.8 12.6l-3.2 3.2')],
    'tag-edit': TAG_PARTS + [('s', 'M13 16.2l.5-2 3-3a1 1 0 0 1 1.4 1.4l-3 3z')],
    'tag-reset': TAG_PARTS + [('s', 'M5 19 19 5')],
    'tag-folder': body(FOLDER),
    # archives
    'archive': ARCHIVE,
    'archive-extract': ARCHIVE + [('s', 'M12 18.4v-4.6M9.8 16 12 13.8l2.2 2.2')],
    'archive-insert': ARCHIVE + [('s', 'M12 13.4v5M9.5 15.9h5')],
    'archive-remove': ARCHIVE + [('n', 'M9.5 15.9h5')],
    # people
    'user': PERSON,
    'user-properties': PERSON_AND_LINES,
    # preferences and system
    'preferences-system': body(gear()) + [('s', circle(12, 12, 2.5))],
    'preferences-activities': [('d', circle(5.5, 12, 1.5)), ('d', circle(12, 12, 1.5)), ('d', circle(18.5, 12, 1.5))],
    'preferences-other': body(circle(12, 12, 8.8)) + [('d', circle(8, 12, 1.1)), ('d', circle(12, 12, 1.1)), ('d', circle(16, 12, 1.1))],
    'system-upgrade': [('s', 'M5.8 12.6 12 6.4l6.2 6.2M5.8 18.4 12 12.2l6.2 6.2')],
    'window-shade': [('s', 'M5.5 5h13M6.2 17 12 11.2l5.8 5.8')],
    'window-unshade': [('s', 'M5.5 5h13M6.2 11.2 12 17l5.8-5.8')],
    # the network plug, joined and apart
    'network-connect': body(diagonal_box(-3.4, 3.4, 2.6)) + [('s', diagonal_line(3.4, -1.1, 6.6, -1.1)), ('s', diagonal_line(3.4, 1.1, 6.6, 1.1)),
                                                              ('s', diagonal_line(-3.4, 0, -8, 0))],
    'network-disconnect': body(diagonal_box(2.6, 8, 2.6)) + [('s', diagonal_line(2.6, -1.1, -.4, -1.1)), ('s', diagonal_line(2.6, 1.1, -.4, 1.1)),
                                                               ('s', diagonal_line(8, 0, 10, 0))]
        + body(diagonal_box(-8, -3.2, 2.6)) + [('s', diagonal_line(-8, 0, -10, 0)), ('n', 'M15.2 15.2l3.2 3.2M18.4 15.2l-3.2 3.2')],
    # places folders
    'folder-open-recent': body(FOLDER) + [('s', circle(12, 13.2, 3.1)), ('s', 'M12 11.6v1.8l1.3.8')],
    'folder-saved-search': body(FOLDER) + [('s', circle(11.3, 12.6, 2.4)), ('s', 'M13.1 14.4l2.3 2.3')],
    'folder-stash': body(FOLDER) + [('s', 'M12 10.8v4.6M9.8 13.4 12 15.6l2.2-2.2')],
    'folder-tag': body(FOLDER) + [('s', SMALL_TAG)],
    # symbolic arrows: filled outlines (see the module docstring)
    **{name: [('d', outline(lines, SYMBOLIC_WIDTH))] for name, lines in CHEVRONS.items()},
    'go-home-symbolic': [('d', outline(HOUSE, SYMBOLIC_WIDTH))],
    # dialog-warning-symbolic used to share the stroked warning: GTK would have filled it and lost the mark.
    'dialog-warning-symbolic': [('d', outline([[(12, 5.7), (19.6, 18.5), (4.4, 18.5), (12, 5.7)], [(12, 9.9), (12, 13.1)]], SYMBOLIC_WIDTH)),
                                ('d', circle(12, 15.7, 1.05))],
}

ALIASES = {
    'view-split-effect': 'view-split-left-right',
    'tag-addressbook': 'address-book-new',
    'tag-assigned': 'link',
    'tag-events': 'view-calendar',
    'tag-people': 'user',
    'tag-places': 'globe',
    'tag-properties': 'document-properties',
    'tag-recents': 'document-open-recent',
    'archive-insert-directory': 'folder-new',
    'user-identity': 'user',
    'user-others': 'system-users',
    'user-group-new': 'list-add-user',
    'user-group-delete': 'list-remove-user',
    'user-group-properties': 'user-properties',
    'preferences-desktop-user-password': 'object-locked',
    'preferences-system-session-services': 'system-run',
    'system-save-session': 'document-save',
    'system-switch-user': 'system-users',
    'go-left-symbolic': 'go-previous-symbolic',
    'go-right-symbolic': 'go-next-symbolic',
}
