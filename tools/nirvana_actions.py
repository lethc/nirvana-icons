"""Rounded two-tone action icons for the file-manager menus, in both variants.

The Sevi action icons that Nirvana-Interface carries are straight, hairline Breeze-like
shapes. Dolphin's global menu and its context menus ask for about sixty of them by name
(edit-copy, tab-new, view-filter, ...). This module draws those names again on a 24 px grid
with round caps and joins, soft rounded corners and a faint tinted body, and installs them as
`actions/scalable` in Nirvana-Light and Nirvana-Dark. A scalable directory listed first wins
over the fixed sizes of the same theme, and over the inherited Sevi files, for the names
drawn here; every other action icon is left as it was.

Each shape names one of four paints, and the colour comes from the standard KDE palette
classes, so a Qt application can still recolour them to its own palette:

  s   stroke in the text colour          f   faint body fill in the text colour
  sd  the same stroke, dashed            d   solid fill in the text colour
  n   stroke in the negative (destructive) colour; nf: its faint body fill
"""
import configparser
import io
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET

from nirvana_dark import write_override

INK = {'Light': '#232629', 'Dark': '#eeeeec'}
NEGATIVE = {'Light': '#d93a46', 'Dark': '#ff7b72'}
STROKE = 1.6
BODY_OPACITY = .16
LINE = {'fill': 'none', 'stroke': 'currentColor', 'stroke-width': str(STROKE),
        'stroke-linecap': 'round', 'stroke-linejoin': 'round'}
DASH = (2.2, 2.9)
PAINT = {
    's': ('ColorScheme-Text', LINE),
    'sd': ('ColorScheme-Text', dict(LINE, **{'stroke-dasharray': '%s %s' % DASH})),
    'f': ('ColorScheme-Text', {'fill': 'currentColor', 'fill-opacity': str(BODY_OPACITY), 'stroke': 'none'}),
    'd': ('ColorScheme-Text', {'fill': 'currentColor', 'stroke': 'none'}),
    'n': ('ColorScheme-NegativeText', LINE),
    'nf': ('ColorScheme-NegativeText', {'fill': 'currentColor', 'fill-opacity': str(BODY_OPACITY), 'stroke': 'none'}),
}


from nirvana_shapes import FRAME, body, circle, rect  # noqa: F401  (the drawings use them)

# name -> list of (paint, path data). Shapes keep to x, y in 3..21.
ICONS = {
    'application-exit': [('n', 'M10 4.5H7A3 3 0 0 0 4 7.5v9A3 3 0 0 0 7 19.5h3'), ('n', 'M10.5 12H20M16 8l4 4-4 4')],
    'bookmark-new': body('M8.5 3.8h7A2.5 2.5 0 0 1 18 6.3v13.4a.6.6 0 0 1-.95.5L12 16.6l-5.05 3.6a.6.6 0 0 1-.95-.5V6.3A2.5 2.5 0 0 1 8.5 3.8z')
        + [('s', 'M12 7.6v5.2M9.4 10.2h5.2')],
    'bookmark-new-list': body('M7 4h4a2 2 0 0 1 2 2v13.3a.5.5 0 0 1-.8.4L9 17.3l-3.2 2.4a.5.5 0 0 1-.8-.4V6a2 2 0 0 1 2-2z')
        + [('s', 'M16 8h4M16 12h4M16 16h4')],
    'bookmarks': [('s', 'M9.5 3.8H16A2.5 2.5 0 0 1 18.5 6.3V17')]
        + body('M6.5 6.8h6.5A2.5 2.5 0 0 1 15.5 9.3v10.4a.6.6 0 0 1-.95.5L9.8 16.9l-4.75 3.3a.6.6 0 0 1-.95-.5V9.3A2.5 2.5 0 0 1 6.6 6.8z'),
    'character-set': [('s', 'M3.8 19 8.4 6.5 13 19M5.4 14.6h6'), ('s', circle(17.6, 15.2, 2.6)), ('s', 'M20.2 12.6V19')],
    'compass': body(circle(12, 12, 8.8)) + body('M15.7 8.3l-2.2 5.2-5.2 2.2 2.2-5.2z'),
    'configure': [('s', 'M4 7h8M18 7h2M4 12h2M12 12h8M4 17h9M19 17h1')]
        + body(circle(15, 7, 2.6)) + body(circle(9, 12, 2.6)) + body(circle(16, 17, 2.6)),
    'configure-shortcuts': body(rect(3.2, 6, 17.6, 12, 3.4))
        + [('d', circle(7, 10, .9)), ('d', circle(10.4, 10, .9)), ('d', circle(13.8, 10, .9)), ('d', circle(17.2, 10, .9)), ('s', 'M8 14.4h8')],
    'configure-toolbars': body(rect(3.2, 5, 17.6, 14, 3.4))
        + [('s', 'M3.2 10.2h17.6'), ('d', circle(6.8, 7.6, .9)), ('d', circle(10, 7.6, .9)), ('s', 'M7 14.6h6')],
    'dialog-scripts': body(FRAME) + [('s', 'M8 10.2l2.8 2.3L8 14.8M13 15h3.6')],
    'document-open-folder': [('s', 'M4 17.4V7.6A2.6 2.6 0 0 1 6.6 5h2.8l2 2.4h5A2.6 2.6 0 0 1 19 10v1.2')]
        + body('M3.9 18.3l1.9-5.6a2.2 2.2 0 0 1 2.1-1.5H19.8a1.2 1.2 0 0 1 1.1 1.6l-1.7 5.2a2.3 2.3 0 0 1-2.2 1.6H5.2a1.3 1.3 0 0 1-1.3-1.3z'),
    'document-properties': body('M7.5 3.8h6l5.2 5.2v9.5a2.7 2.7 0 0 1-2.7 2.7H7.5a2.7 2.7 0 0 1-2.7-2.7V6.5a2.7 2.7 0 0 1 2.7-2.7z')
        + [('s', 'M13.5 3.9v3.6a1.5 1.5 0 0 0 1.5 1.5h3.6M8.4 13.2h7.2M8.4 16.6h4.6')],
    'documentinfo': body(circle(12, 12, 8.8)) + [('s', 'M12 11v5.4'), ('d', circle(12, 7.9, 1.05))],
    'edit-clear-history': [('s', 'M4.2 12a7.8 7.8 0 1 0 2.4-5.6M4 4.6v4.2h4.2M12 7.8v4.4l3 1.8')],
    'edit-copy': [('s', 'M15.5 8V7A3 3 0 0 0 12.5 4H7A3 3 0 0 0 4 7v5.5A3 3 0 0 0 7 15.5h1')]
        + body(rect(8.5, 8.5, 11.5, 11.5, 3)),
    'edit-cut': [('s', 'M6.8 4 16.6 14.2M17.2 4 7.4 14.2'), ('s', circle(6.8, 17.4, 2.7)), ('s', circle(17.2, 17.4, 2.7))],
    'edit-delete': body('M6.4 8.2l.85 10.1A2.6 2.6 0 0 0 9.85 20.7h4.3a2.6 2.6 0 0 0 2.6-2.4l.85-10.1', 'n')
        + [('n', 'M4.5 7.6h15M9.6 7.6V5.9A1.5 1.5 0 0 1 11.1 4.4h1.8a1.5 1.5 0 0 1 1.5 1.5v1.7M10.2 11.5v5.2M13.8 11.5v5.2')],
    'edit-duplicate': [('s', 'M8.5 7.4V7A3 3 0 0 1 11.5 4H17a3 3 0 0 1 3 3v5.5a3 3 0 0 1-3 3h-.9')]
        + body(rect(4, 8.5, 11.5, 11.5, 3)) + [('s', 'M9.75 11.7v5.1M7.2 14.25h5.1')],
    'edit-find': body(circle(10.5, 10.5, 6.4)) + [('s', 'M15.4 15.4 20.2 20.2')],
    'edit-paste': body(rect(5, 5.2, 14, 15.6, 3.2)) + body(rect(8.8, 3, 6.4, 4.4, 1.7)) + [('s', 'M8.8 12.4h6.4M8.8 15.9h4.2')],
    'edit-redo': [('s', 'M19.5 9.5H10a5 5 0 0 0 0 10h4M15.6 5.4l4 4.1-4 4.1')],
    'edit-undo': [('s', 'M4.5 9.5H14a5 5 0 0 1 0 10h-4M8.4 5.4l-4 4.1 4 4.1')],
    'edit-rename': body('M4.6 19.4l.9-3.9L16 5a2.1 2.1 0 0 1 3 0l.1.1a2.1 2.1 0 0 1 0 3L8.5 18.5z')
        + [('s', 'M14.2 6.9l3 3M12.5 20.2H20')],
    'edit-select-all': [('sd', rect(4, 4, 16, 16, 4))] + body(rect(8.6, 8.6, 6.8, 6.8, 2)),
    'edit-select-invert': [('f', 'M12 4H8a4 4 0 0 0-4 4v8a4 4 0 0 0 4 4h4z'), ('sd', rect(4, 4, 16, 16, 4))],
    'edit-select-text': [('s', 'M8.6 4.6h6.8M8.6 19.4h6.8M12 4.6v14.8')],
    'go-home': [('s', 'M3.6 11.6 10.9 5.2a1.7 1.7 0 0 1 2.2 0l7.3 6.4')]
        + body('M5.6 10.2v8.3A1.5 1.5 0 0 0 7.1 20h9.8a1.5 1.5 0 0 0 1.5-1.5v-8.3L12 4.9z') + [('s', 'M10 20v-4.4a2 2 0 0 1 4 0V20')],
    'go-next': [('s', 'M4.8 12h14.4M13.4 6.2 19.2 12l-5.8 5.8')],
    'go-previous': [('s', 'M19.2 12H4.8M10.6 6.2 4.8 12l5.8 5.8')],
    'go-up': [('s', 'M12 19.2V4.8M6.2 10.6 12 4.8l5.8 5.8')],
    'help-contents': body('M12 6.6C10.4 5 7.9 4.5 4.6 4.8v13.5c3.3-.3 5.8.2 7.4 1.8 1.6-1.6 4.1-2.1 7.4-1.8V4.8c-3.3-.3-5.8.2-7.4 1.8z')
        + [('s', 'M12 6.6v13.5')],
    'help-contextual': body(circle(12, 12, 8.8)) + [('s', 'M9.4 9.6a2.7 2.7 0 1 1 3.9 2.4c-.9.5-1.3 1.1-1.3 2'), ('d', circle(12, 17, 1.05))],
    'help-donate-eur': body('M12 19.8S4.4 15.4 4.4 9.9A4.3 4.3 0 0 1 12 7.3a4.3 4.3 0 0 1 7.6 2.6C19.6 15.4 12 19.8 12 19.8z'),
    'list-add': [('s', 'M12 5v14M5 12h14')],
    'object-unlocked': body(rect(5, 10.6, 14, 9.6, 3.2)) + [('s', 'M8.4 10.6V8.2a3.6 3.6 0 0 1 6.9-1.4'), ('s', 'M12 14.6v2.2')],
    'process-stop': body(circle(12, 12, 8.8), 'n') + body(rect(9, 9, 6, 6, 1.6), 'n'),
    'quickwizard': [('s', 'M4.6 19.4 14.2 9.8')] + body('M16.4 3.6l.9 2.3 2.3.9-2.3.9-.9 2.3-.9-2.3-2.3-.9 2.3-.9z')
        + [('s', 'M18.6 14.2v3.2M17 15.8h3.2M6.4 4.6v2.6M5.1 5.9h2.6')],
    'search': body(circle(10.5, 10.5, 6.4)) + [('s', 'M15.4 15.4 20.2 20.2')],
    'show-menu': [('s', 'M4.6 7h14.8M4.6 12h14.8M4.6 17h8.6')],
    'swap-panels': body(rect(3.5, 5.5, 7.6, 13, 2.6)) + [('s', rect(12.9, 5.5, 7.6, 13, 2.6))],
    'system-run': body(rect(3.5, 4.5, 17, 15, 4.2)) + [('s', 'M10.2 8.9v6.2l5-3.1z')],
    'tab-close': body(circle(12, 12, 8.8), 'n') + [('n', 'M9.2 9.2l5.6 5.6M14.8 9.2l-5.6 5.6')],
    'tab-new': body('M4 8.9A2.9 2.9 0 0 1 6.9 6h3.3l1.5 2h5.4A2.9 2.9 0 0 1 20 10.9v6.2a2.9 2.9 0 0 1-2.9 2.9H6.9A2.9 2.9 0 0 1 4 17.1z')
        + [('s', 'M12 11.4v5.2M9.4 14h5.2')],
    'tools-report-bug': body('M12 8.2c-2.6 0-4.4 1.9-4.4 4.6S9.4 19.6 12 19.6s4.4-4.3 4.4-6.8S14.6 8.2 12 8.2z')
        + [('s', 'M9.4 8.4a2.6 2.6 0 0 1 5.2 0M12 11.4v8M7.6 12.6H4M16.4 12.6H20M8 16.4l-3 1.8M16 16.4l3 1.8M8.4 9.8 5.6 7.8M15.6 9.8l2.8-2')],
    'trash-empty': body('M6.4 8.2l.85 10.1A2.6 2.6 0 0 0 9.85 20.7h4.3a2.6 2.6 0 0 0 2.6-2.4l.85-10.1')
        + [('s', 'M4.5 7.6h15M9.6 7.6V5.9A1.5 1.5 0 0 1 11.1 4.4h1.8a1.5 1.5 0 0 1 1.5 1.5v1.7M10.2 11.5v5.2M13.8 11.5v5.2')],
    'view-choose': body(rect(3.5, 4.5, 17, 15, 3.5)) + [('s', 'M3.5 9.6h17'), ('d', circle(6.4, 7.05, .8)), ('s', 'M8.4 13.4h7.2M8.4 16.2h4.2')],
    'view-file-columns': body(FRAME) + [('s', 'M9.2 4.5v15M14.8 4.5v15')],
    'view-filter': body('M4.6 5.4h14.8a.6.6 0 0 1 .46 1L14 13.2V18a.7.7 0 0 1-.38.62l-2.7 1.35A.7.7 0 0 1 9.9 19.3v-6.1L4.14 6.4a.6.6 0 0 1 .46-1z'),
    'view-group': body(rect(4, 4, 16, 6.4, 2.6)) + [('s', rect(4, 13.6, 16, 6.4, 2.6))],
    'view-hidden': body('M3 12s3.2-6 9-6 9 6 9 6-3.2 6-9 6-9-6-9-6z') + [('s', circle(12, 12, 2.6)), ('s', 'M4.6 4.6l14.8 14.8')],
    'view-visible': body('M3 12s3.2-6 9-6 9 6 9 6-3.2 6-9 6-9-6-9-6z') + [('s', circle(12, 12, 2.6))],
    'view-list-details': [('d', circle(5.2, 7, 1.3)), ('d', circle(5.2, 12, 1.3)), ('d', circle(5.2, 17, 1.3)), ('s', 'M10 7h10M10 12h10M10 17h10')],
    'view-list-icons': body(rect(4, 4, 7, 7, 2.2)) + body(rect(13, 4, 7, 7, 2.2)) + body(rect(4, 13, 7, 7, 2.2)) + body(rect(13, 13, 7, 7, 2.2)),
    'view-list-tree': [('d', circle(5.2, 6, 1.4)), ('s', 'M5.2 8v8.4a1.6 1.6 0 0 0 1.6 1.6H9.5M5.2 12.2H9.5M10 6h10M12 12.2h8M12 18h8')],
    'view-preview': body(FRAME) + [('d', circle(9, 9.8, 1.4)), ('s', 'M4.2 16.6l4.4-4.3a1.6 1.6 0 0 1 2.2 0l2.9 2.8 1.6-1.6a1.6 1.6 0 0 1 2.2 0l2.3 2.3')],
    'view-refresh': [('s', 'M19.4 12a7.4 7.4 0 0 1-12.9 5M5.2 20v-3.6h3.6M4.6 12a7.4 7.4 0 0 1 12.9-5M18.8 4v3.6h-3.6')],
    'view-restore': [('s', 'M4.4 12a7.6 7.6 0 1 0 2.3-5.4M4.2 4.4v4.2h4.2')],
    'view-sidetree': [('f', 'M9.5 4.5H7a3.5 3.5 0 0 0-3.5 3.5v8A3.5 3.5 0 0 0 7 19.5h2.5z'), ('s', FRAME), ('s', 'M9.5 4.5v15')],
    'view-sort': [('s', 'M7 5v14M3.8 15.8 7 19l3.2-3.2M14 7h6M14 12h4.5M14 17h3')],
    'view-split-left-right': [('f', 'M12 4.5h5A3.5 3.5 0 0 1 20.5 8v8a3.5 3.5 0 0 1-3.5 3.5h-5z'), ('s', FRAME), ('s', 'M12 4.5v15')],
    'window-new': body(FRAME) + [('s', 'M3.5 9.6h17M12 11.9v4.8M9.6 14.3h4.8')],
}


# The families beyond Dolphin's menus, and the names that share a drawing (nirvana_actions_more.py).
import nirvana_actions_code as _code  # noqa: E402
import nirvana_actions_daily as _daily  # noqa: E402
import nirvana_actions_graphics as _graphics  # noqa: E402
import nirvana_actions_more as _more  # noqa: E402

# The drawing sets that follow the Dolphin one, in the order they win a name: the first to draw it keeps it.
SETS = (_more, _graphics, _code, _daily)

# Every name that shares another icon's drawing, and what it shares.
ALIASES = {}
for _set in SETS:
    for _name, _source in _set.ALIASES.items():
        ALIASES.setdefault(_name, _source)


def _merge():
    for module in SETS:
        for name, shapes in module.MORE.items():
            ICONS.setdefault(name, shapes)
    pending = dict(ALIASES)
    while pending:
        # An alias may name another alias, so resolve until nothing more can be.
        done = [name for name, source in pending.items() if source in ICONS]
        if not done:
            raise KeyError('aliases of undrawn icons: ' + ', '.join(sorted(set(pending.values()) - set(ICONS))))
        for name in done:
            ICONS.setdefault(name, ICONS[pending.pop(name)])


_merge()


def document(shapes, mode, paints=PAINT):
    """A drawing as an SVG document, with the palette classes KDE applications recolour."""
    root = ET.Element('svg', {'xmlns': 'http://www.w3.org/2000/svg', 'version': '1.1', 'viewBox': '0 0 24 24',
                              'width': '24', 'height': '24'})
    style = ET.SubElement(root, 'style', {'id': 'current-color-scheme', 'type': 'text/css'})
    style.text = '.ColorScheme-Text{color:%s}.ColorScheme-NegativeText{color:%s}' % (INK[mode], NEGATIVE[mode])
    for paint, path in shapes:
        klass, attributes = paints[paint]
        ET.SubElement(root, 'path', dict(attributes, **{'class': klass, 'd': path}))
    return ET.tostring(root, encoding='unicode')+'\n'


def svg(name, mode):
    return document(ICONS[name], mode)


def read_index(path):
    index = configparser.ConfigParser(interpolation=None, strict=False)
    index.optionxform = str
    index.read(path)
    return index


# The finished files, committed: installing copies them and draws nothing. `--export` rewrites them
# from ICONS (the source of the drawings), and a test checks the two never drift apart.
PREBUILT = Path(__file__).resolve().parent.parent/'interface-icons/actions'


def export(destination=PREBUILT):
    """Write every icon of both variants to destination/<Light|Dark>/<name>.svg; return the count."""
    return export_icons(destination, ICONS, svg)


def export_icons(destination, names, svg):
    count = 0
    for mode in INK:
        folder = Path(destination)/mode
        folder.mkdir(parents=True, exist_ok=True)
        for stale in folder.glob('*.svg'):
            if stale.stem not in names:
                stale.unlink()
        for name in names:
            (folder/(name+'.svg')).write_text(svg(name, mode))
            count += 1
    return count


def icon_bytes(name, mode, prebuilt=PREBUILT):
    """The icon as installed: the committed file when there is one, else drawn from ICONS."""
    path = Path(prebuilt)/mode/(name+'.svg')
    return path.read_bytes() if path.is_file() else svg(name, mode).encode()


def apply_actions(themes, modes=('Light', 'Dark'), prebuilt=PREBUILT):
    """Install the rounded icons as actions/scalable in each variant; return the count written."""
    themes = Path(themes)
    count = 0
    for mode in modes:
        if mode not in INK:
            raise ValueError('Invalid icon mode: '+mode)
        theme = themes/('Nirvana-'+mode)
        if not theme.is_dir():
            continue
        for name in ICONS:
            write_override(theme/'actions/scalable'/(name+'.svg'), icon_bytes(name, mode, prebuilt))
            count += 1
        index = read_index(theme/'index.theme')
        # First in the list: on a size tie the earlier directory wins, and these must beat the
        # fixed-size Sevi files that the light overlay puts in the same theme.
        directories = [d for d in index['Icon Theme'].get('Directories', '').split(',') if d and d != 'actions/scalable']
        index['Icon Theme']['Directories'] = ','.join(['actions/scalable']+directories)
        index['actions/scalable'] = {'Size': '16', 'MinSize': '12', 'MaxSize': '512', 'Type': 'Scalable', 'Context': 'Actions'}
        output = io.StringIO()
        index.write(output, space_around_delimiters=False)
        write_override(theme/'index.theme', output.getvalue().encode())
        replace_fixed_sizes(theme, mode, index, prebuilt)
    return count


def replace_fixed_sizes(theme, mode, index, prebuilt=PREBUILT):
    """Put the rounded drawing over the same-named Sevi file of every fixed-size actions directory.

    A directory of exactly the size an application asks for beats a scalable one: Qt shows Sevi's hairline
    icons at 22 px (Dolphin's toolbar) in the light variant, which keeps the fixed sizes of the light
    overlay, however early `actions/scalable` is listed. The SVG scales, so one drawing fits every size.
    The dark variant has no fixed directories and is left as it is.
    """
    replaced = 0
    for section in index.sections():
        entry = index[section]
        if entry.get('Context', '').lower() != 'actions' or entry.get('Type', 'Threshold') == 'Scalable':
            continue
        folder = theme/section
        if not folder.is_dir():
            continue
        for name in ICONS:
            if (folder/(name+'.svg')).is_file():
                write_override(folder/(name+'.svg'), icon_bytes(name, mode, prebuilt))
                replaced += 1
    return replaced


def refresh_caches(themes, modes=('Light', 'Dark')):
    """Rebuild the icon-theme.cache of each variant that has one; return the themes that could not be.

    GTK, and Qt after it, trust that cache for as long as the theme's top directory is unchanged, and
    adding files to actions/scalable does not touch it: without this the new icons are never looked up.
    """
    tool = shutil.which('gtk-update-icon-cache')
    failed = []
    for mode in modes:
        theme = Path(themes)/('Nirvana-'+mode)
        if not tool or not (theme/'icon-theme.cache').is_file():
            continue
        if subprocess.run([tool, '-f', '-t', str(theme)], capture_output=True).returncode:
            failed.append(theme.name)
    return failed


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Install the rounded action icons into installed Nirvana themes.')
    parser.add_argument('--export', action='store_true', help='rewrite the committed SVGs in interface-icons/actions from ICONS and stop')
    parser.add_argument('--themes', default=str(Path.home()/'.local/share/icons'), help='icon themes directory')
    parser.add_argument('--mode', choices=('Light', 'Dark'), action='append', help='variant (default: both)')
    arguments = parser.parse_args()
    if arguments.export:
        print(export(), 'icons exported to', PREBUILT)
        raise SystemExit
    chosen = tuple(arguments.mode or ('Light', 'Dark'))
    print(apply_actions(arguments.themes, chosen), 'icons written')
    for name in refresh_caches(arguments.themes, chosen):
        print('warning: gtk-update-icon-cache failed for', name)
