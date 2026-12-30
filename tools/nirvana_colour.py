"""The icons that need a colour of their own: emblems, large device icons, dialogs, categories and spinners.

An emblem sits on top of any file icon, so it is a coloured disc with a white sign, and a large device or
category icon is a rounded tile in the proportions of the Deepin application icons. The signs are the same
line drawings as everywhere else. These files are the same in both variants.
"""
from math import cos, pi, sin
import xml.etree.ElementTree as ET

from nirvana_actions import ICONS
from nirvana_actions_more import PAGE
from nirvana_outline import number
from nirvana_parts import dot, like, line, small
from nirvana_programs import PROGRAMS
from nirvana_shapes import circle, rect
from nirvana_status import names

# Two stops of each colour, top and bottom.
COLOURS = {
    'blue': ('#4d9bff', '#1f6fe5'), 'teal': ('#35c4c0', '#128f94'), 'green': ('#43c97c', '#168f52'), 'yellow': ('#ffcb3d', '#e79a06'),
    'orange': ('#ffa24a', '#e56b12'), 'red': ('#ff7a73', '#d43440'), 'pink': ('#ff86b8', '#d83f82'), 'purple': ('#a98bff', '#6f49dc'),
    'grey': ('#98a1ae', '#5e6877'), 'dark': ('#5b6472', '#2d333d'),
}
MIDDLE = '#858b95'


def document(parts, size=24, defs=(), natural=None):
    root = ET.Element('svg', {'xmlns': 'http://www.w3.org/2000/svg', 'version': '1.1', 'viewBox': f'0 0 {size} {size}',
                              'width': str(natural or size), 'height': str(natural or size)})
    if defs:
        ET.SubElement(root, 'defs').extend(defs)
    for attributes in parts:
        ET.SubElement(root, 'path', attributes)
    return ET.tostring(root, encoding='unicode')+'\n'


def gradient(colour, top, bottom):
    element = ET.Element('linearGradient', {'id': 'c', 'gradientUnits': 'userSpaceOnUse', 'x1': '12', 'y1': str(top), 'x2': '12', 'y2': str(bottom)})
    for offset, value in zip('01', COLOURS[colour]):
        ET.SubElement(element, 'stop', {'offset': offset, 'stop-color': value})
    return element


def white(shapes, width, faint='.28'):
    parts = []
    for paint, path in shapes:
        if paint in ('f', 'nf', 'm'):
            parts.append({'fill': '#fff', 'fill-opacity': faint, 'd': path})
        elif paint in ('d', 'dn'):
            parts.append({'fill': '#fff', 'd': path})
        else:
            parts.append({'fill': 'none', 'stroke': '#fff', 'stroke-width': str(width), 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'd': path})
    return parts


def emblem(colour, shapes, width=2.4):
    ground = [{'fill': '#fff', 'd': circle(12, 12, 11)}, {'fill': 'url(#c)', 'd': circle(12, 12, 9.8)}]
    return document(ground+white(shapes, width), defs=[gradient(colour, 2, 22)])


def tile(colour, shapes, scale=.66, width=1.35):
    """A settings tile. It declares the size of the Deepin applications: some launchers and docks
    draw an SVG at the size it declares and then stretch it."""
    ground = [{'fill': 'url(#c)', 'd': rect(2.6, 2.6, 18.8, 18.8, 4.3)},
              {'fill': 'none', 'stroke': '#fff', 'stroke-opacity': '.22', 'stroke-width': '.35', 'd': rect(2.8, 2.8, 18.4, 18.4, 4.1)}]
    return document(ground+white(small(shapes, 12, 12, scale), width), defs=[gradient(colour, 2.6, 21.4)], natural=768)


# --- signs for emblems, bold enough for 8 px
PLUS = line('M12 7.4v9.2M7.4 12h9.2')
MINUS = line('M7.4 12h9.2')
CROSS = line('M8.6 8.6l6.8 6.8M15.4 8.6l-6.8 6.8')
TICK = line('M7.4 12.4l3.2 3.2 6-6.8')
BANG = line('M12 6.6v6.2') + dot(12, 16.8, 1.4)
QUERY = line('M9.2 9.4a2.9 2.9 0 1 1 4.3 2.6c-1 .6-1.5 1.1-1.5 2') + dot(12, 17.4, 1.4)
INFORMATION = line('M12 11.4v5.6') + dot(12, 7.4, 1.45)
LOCKED = [('d', rect(7.4, 11, 9.2, 6.6, 1.6))] + line('M9.4 11V9.4a2.6 2.6 0 0 1 5.2 0V11')
UNLOCKED = [('d', rect(7.4, 11, 9.2, 6.6, 1.6))] + line('M9.4 11V9a2.6 2.6 0 0 1 5-.9')
TURN = line('M16.8 11a5 5 0 0 0-9-2.2M7.2 13a5 5 0 0 0 9 2.2M7.4 6v3h3M16.6 18v-3h-3')
STAR = 'M12 5.8l1.9 3.9 4.3.6-3.1 3 .7 4.3-3.8-2-3.8 2 .7-4.3-3.1-3 4.3-.6z'
ARROW = line('M7.4 15.8c0-3.4 2-5.2 5.4-5.2h3.4M13.6 7.4l3.2 3.2-3.2 3.2')
EMBLEMS = {}
for _names, _colour, _sign in (
        ('emblem-added emblem-rabbitvcs-added vcs-added', 'green', PLUS),
        ('checkmark emblem-checked emblem-default emblem-success emblem-rabbitvcs-normal vcs-normal emblem-{dropbox-uptodate,insync-synced,insync-synced-callbacks,insync-synced-callbacks-active,rabbitvcs-read_only}', 'green', TICK),
        ('emblem-documents', 'blue', small(PAGE, 12, 12, .62)), ('emblem-downloads', 'blue', line('M12 6.8v8M8.6 11.8l3.4 3.4 3.4-3.4M8.2 17.6h7.6')),
        ('emblem-synchronizing emblem-dropbox-syncing emblem-insync-syncing{,-shared}', 'teal', TURN),
        ('emblem-error emblem-unreadable emblem-dropbox-unsyncable emblem-insync-error{,-shared} emblem-rabbitvcs-eerror', 'red', CROSS),
        ('emblem-encrypted-locked emblem-rabbitvcs-locked', 'orange', LOCKED), ('emblem-encrypted-unlocked', 'green', UNLOCKED),
        ('emblem-locked emblem-nowrite emblem-readonly', 'grey', LOCKED), ('emblem-unlocked', 'grey', UNLOCKED),
        ('emblem-favorite', 'red', [('d', 'M12 17.6c-3.6-2.6-5.6-4.8-5.6-7.2a2.9 2.9 0 0 1 5.6-1 2.9 2.9 0 0 1 5.6 1c0 2.4-2 4.6-5.6 7.2z')]),
        ('emblem-generic', 'blue', dot(12, 12, 3)), ('emblem-important', 'red', BANG), ('emblem-information', 'blue', INFORMATION),
        ('emblem-shared emblem-insync-synced-shared', 'green', dot(8.4, 12, 1.9) + dot(15.4, 8.4, 1.9) + dot(15.4, 15.6, 1.9) + line('M8.4 12l7-3.6M8.4 12l7 3.6')),
        ('emblem-link emblem-symbolic-link', 'blue', ARROW), ('emblem-mail', 'blue', small(like('mail-message'), 12, 12, .62)),
        ('emblem-mounted', 'grey', [('d', 'M12 7l4.8 5.6H7.2z')] + line('M7.8 16.4h8.4')), ('emblem-unmounted', 'grey', [('d', 'M8 7.6l6 4.4-6 4.4z')] + line('M16.6 7.8v8.4')),
        ('emblem-new', 'purple', [('d', STAR)]), ('emblem-noread emblem-unavailable', 'grey', CROSS), ('emblem-package', 'orange', small(like('package-x-generic'), 12, 12, .6)),
        ('emblem-pause', 'grey', line('M9.6 8v8M14.4 8v8')), ('emblem-photos', 'pink', small(ICONS['insert-image'], 12, 12, .62)), ('emblem-question', 'purple', QUERY),
        ('emblem-rabbitvcs-calculating vcs-update-required', 'blue', line('M12 17V7.4M8 11l4-4 4 4')),
        ('emblem-rabbitvcs-{complicated,conflicted,modified,obstructed} vcs-conflicting vcs-locally-modified-unstaged emblem-warning', 'orange', BANG),
        ('emblem-remove emblem-rabbitvcs-{deleted,ignored} vcs-removed', 'red', MINUS), ('emblem-rabbitvcs-unversioned vcs-locally-modified', 'purple', line('M7.6 16.4l.8-3.4 6-6 2.6 2.6-6 6z')),
        ('emblem-system', 'dark', small(like('emblem-system'), 12, 12, .62)), ('emblem-urgent', 'red', line('M12 6.8V12l3.2 2')), ('emblem-web', 'blue', small(ICONS['globe'], 12, 12, .64)),
        ('rating', 'yellow', [('d', STAR)]), ('rating-unrated', 'grey', [('d', STAR)]),
        ('dialog-{apply,ok}', 'green', TICK), ('dialog-{cancel,error}', 'red', CROSS), ('dialog-information', 'blue', INFORMATION), ('dialog-question', 'purple', QUERY),
        ('dialog-warning', 'orange', BANG), ('dialog-password gtk-dialog-authentication', 'yellow', LOCKED), ('dialog-password-publicshare', 'teal', LOCKED),
        ('dialog-window-scale', 'blue', line('M8 13v3h3M16 11V8h-3M8.4 15.6l7.2-7.2')), ('image-loading', 'grey', line('M12 6.8V12l3.2 2')), ('image-missing', 'red', line('M8 8l8 8'))):
    for _name in names(_names):
        EMBLEMS[_name] = emblem(_colour, _sign)

# --- large devices: the colour, the line drawing and the names
TILES = {}


def draw(colour, shapes, text):
    for name in names(text):
        TILES[name] = tile(colour, shapes)


draw('green', PROGRAMS['soundcard'], 'audio-card soundcard yast_soundcard')
draw('green', PROGRAMS['battery'], 'battery gnome-dev-battery')
draw('green', PROGRAMS['gnome-dev-pci'], 'gnome-dev-pci network-card')
draw('blue', PROGRAMS['audio-headphones'], 'audio-headphones audio-headset')
draw('blue', PROGRAMS['bluetooth'], 'blueman-device bluetooth network-bluetooth')
draw('blue', PROGRAMS['network-wireless'], 'gnome-dev-wavelan network-wireless nm-device-wireless')
draw('blue', PROGRAMS['tablet'], 'blueman-handheld cs-tablet input-tablet tablet')
draw('blue', PROGRAMS['laptop'], 'blueman-laptop computer-laptop laptop')
draw('blue', PROGRAMS['video-television'], 'video-television')
draw('blue', PROGRAMS['modem'], 'modem network-modem')
draw('blue', PROGRAMS['network-card'], 'gnome-dev-pci network-card')
draw('grey', PROGRAMS['mouse'], '''blueman-mouse blueman-pointing cs-mouse gnome-dev-mouse-ball gnome-dev-mouse-optical gnome-mouse gnome-mouse-properties gnome-settings-mouse
     input-mouse input_device_settings kmousetool mouse preferences-desktop-mouse preferences-desktop-peripherals preferences_desktop_mouse
     xfce-mouse yast_mouse''')
draw('grey', PROGRAMS['touchpad'], 'input-touchpad touchpad touchpad-indicator')
draw('grey', PROGRAMS['input-dialpad'], 'input-dialpad')
draw('grey', PROGRAMS['network-rj11-female'], 'network-rj11-female')
draw('grey', PROGRAMS['network-rj45-female'], 'network-rj45-female')
draw('grey', PROGRAMS['gnome-dev-ethernet'], 'gnome-dev-ethernet network_fs')
draw('purple', PROGRAMS['input-gaming'], 'input-gamepad input-gaming')
draw('purple', PROGRAMS['music-player'], 'gnome-dev-ipod multimedia-player music-player')
draw('red', PROGRAMS['audio-input-microphone'], 'audio-input-microphone')
draw('orange', PROGRAMS['audio-speakers'], 'audio-speakers blueman-loudspeaker')
draw('orange', PROGRAMS['camera-video'], 'camera-video')
draw('teal', PROGRAMS['camera-web'], 'camera-web')
draw('teal', PROGRAMS['gnome-dev-printer-new'], 'gnome-dev-printer-new')
draw('dark', PROGRAMS['drive-partition'], 'drive-partition')
draw('dark', PROGRAMS['drive-multipartition'], 'drive-multipartition')
# --- categories
for _colour, _drawing, _names in (('blue', 'view-list-icons', 'applications-all'), ('purple', 'code-context', 'applications-development'), ('green', 'applications-education', 'applications-education'),
                                  ('teal', 'insert-math-expression', 'applications-education-mathematics'), ('red', 'input-gaming', 'applications-games'), ('pink', 'palette', 'applications-graphics'),
                                  ('blue', 'globe', 'applications-internet'), ('orange', 'audio-x-generic', 'applications-multimedia'), ('teal', 'applications-office', 'applications-office'),
                                  ('grey', 'applications-other', 'applications-other'), ('dark', 'tools', 'applications-utilities')):
    draw(_colour, like(_drawing), _names)
draw('blue', PROGRAMS['bluetooth'], 'blueman')
draw('grey', PROGRAMS['gnome-dev-ethernet'], 'network-wired network-workgroup')

# --- spinners, in a grey that shows on light and dark alike
SPINNERS = {}


def strokes(parts):
    return [{'fill': 'none', 'stroke': MIDDLE, 'stroke-width': '2.2', 'stroke-linecap': 'round', 'stroke-opacity': f'{opacity:.2f}', 'd': path} for opacity, path in parts]


def arc(start, sweep, cx=12, cy=12, r=8.2):
    """Part of a circle; angles are in turns, clockwise from the top."""
    ends = [(cx+r*sin(2*pi*turn), cy-r*cos(2*pi*turn)) for turn in (start, start+sweep)]
    (ax, ay), (bx, by) = ends
    return f'M{number(ax)} {number(ay)}A{number(r)} {number(r)} 0 {int(sweep > .5)} 1 {number(bx)} {number(by)}'


for _stage, _pieces in ((1, 1), (2, 2), (3, 3)):
    # One, two or three pieces going round: the steps of a connection being made.
    for _frame in range(11):
        _turn = _frame/11/_pieces
        _parts = [(1, arc(_turn+_piece/_pieces, .55/_pieces if _pieces > 1 else .3)) for _piece in range(_pieces)]
        SPINNERS[f'nm-stage{_stage:02d}-connecting{_frame+1:02d}'] = document(strokes([(.25, circle(12, 12, 8.2)), *_parts]))
for _frame in range(14):
    SPINNERS[f'nm-vpn-connecting{_frame+1:02d}'] = SPINNERS[f'nm-stage01-connecting{_frame%11+1:02d}']
SPINNERS['process-idle'] = SPINNERS['gnome-spinner-rest'] = document([])


def film(size=24, columns=8, rows=4):
    """The frames of the working spinner side by side, as desktops read process-working; the first is empty."""
    root = ET.Element('svg', {'xmlns': 'http://www.w3.org/2000/svg', 'version': '1.1', 'viewBox': f'0 0 {columns*size} {rows*size}',
                              'width': str(columns*size), 'height': str(rows*size)})
    for frame in range(1, columns*rows):
        x, y = frame % columns*size+size/2, frame//columns*size+size/2
        turn = (frame-1)/(columns*rows-1)
        for attributes in strokes([(.25, circle(x, y, size*.34)), (1, arc(turn, .3, x, y, size*.34))]):
            ET.SubElement(root, 'path', attributes)
    return ET.tostring(root, encoding='unicode')+'\n'


for _name in ('gnome-spinner', 'process-working'):
    SPINNERS[_name] = film()

COLOUR = {**TILES, **EMBLEMS}
