#!/usr/bin/env python3
"""Fill in the rest of the layout with our drawings and the original Deepin icons.

The actions, the status icons and the symbols have their own modules. This one takes what programs ask for
besides: the icons of nirvana_programs.py in one colour, the coloured emblems, devices and spinners of
nirvana_colour.py, and the originals of nirvana_originals.py and nirvana_applications.py. Every file is
written where interface-icons/layout.json puts it, which decides the sizes at which an icon is coloured or
plain. The drawings are made while building; there are no committed copies.
"""
import os
import shutil
from pathlib import Path

import nirvana_actions as actions
import nirvana_applications as applications
import nirvana_colour as colour
import nirvana_originals as originals
import nirvana_status as status
from nirvana_dark import write_override
from nirvana_parts import like
from nirvana_places import INK, SYMBOLS as PLACES, recolor
from nirvana_programs import PROGRAMS

SMALL = ('16', '22', '24')


def drawing(name):
    return PROGRAMS[name] if name in PROGRAMS else like(name)


# Small copies of icons that Deepin has only in colour, and old names, with the drawing they take.
SMALL_NAMES = {
    'network-wireless-disconnected': 'notification-network-wireless-disconnected',
    'folder': 'folder folder_open folder-open stock_open inode-directory gnome-fs-directory-accept folder-remote-open', 'go-home': 'user-home user-home-open', 'folder-cloud': 'folder-cloud',
    'folder-documents-sidebar': 'folder-documents folder-documents-open', 'edit-download': 'folder-downloads folder-download-open', 'audio-x-generic': 'folder-music folder-music-open',
    'insert-image': 'folder-pictures folder-pictures-open photo', 'folder-videos-sidebar': 'folder-videos folder-videos-open', 'stock_shared-by-me': 'folder-publicshare folder-publicshare-open',
    'document-new-from-template': 'folder-templates folder-templates-open', 'video-display': 'desktop user-desktop folder-desktop monitor', 'network-wired': 'network-workgroup',
    'drive-cdrom': 'drive-optical', 'media-cdrom': 'media-optical media-cdr media-cdrw media-dvd', 'media-flash-sd-mmc': 'media-flash', 'camera-photo': 'camera',
    'network-server': 'network-server', 'blueman-scanner': 'scanner', 'foreign_green': 'amarok_change_language', 'edit-find': 'find-location gnome-searchtool', 'thunderbolt-acquiring-symbolic': 'flash', 'insert-text': 'font',
    'system-lock-screen': 'gnome-lockscreen lock', 'adjustlevels': 'lighttable', 'view-task': 'stock_task', 'document-properties': 'viewps viewdvi viewpdf document-single documentation',
    'view-pim-calendar': 'akonadiconsole', 'bookmark-new': 'bookmarks-organize', 'color-profile': 'color-management kstars_colors', 'dialog-information': 'gtk-about stock_about yum-indicator-info', 'color-picker': 'gtk-select-color',
    'folder-cloud-sidebar': 'raindrop', 'text-frame-link': 'stock_new-text', 'math1': 'viewbib', 'appointment-new': 'clock', 'configure': 'cvc-configure', 'extension': 'libpeas-plugin', 'flag': 'mark-location',
    'mail-message-new': 'message-new stock_mail-compose', 'audio-volume-high': 'multimedia-volume-control xfce4-mixer-no-muted', 'package-x-generic': 'package', 'view-refresh': 'reload system-restart', 'amarok_lyrics': 'source-playlist',
    'media-playlist-shuffle': 'source-smart-playlist', 'view-list-details': 'stock_view-details', 'xml-node-duplicate': 'viewhtml', 'view-media-playlist': 'view-media-config', 'vscode-symbolic': 'vscode', 'fcitx-wubi-panel': 'fcitx-wbpy',
    'edit-paste': 'clipit-trayicon', 'utilities-terminal': 'yakuake', 'flameshot-tray': 'flameshot', 'manjaro-settings-manager': 'manjaro manjaro-welcome start-here-manjaro', 'mailspring-tray-full-newitems': 'xfce-newmail',
    'mail-message': 'xfce-nomail', 'rotation-allowed-symbolic': 'screen-rotate-auto-on', 'rotation-locked-symbolic': 'screen-rotate-auto-off',
}


def by_name(groups):
    return {name: source for source, names in groups.items() for name in names.split()}


# What is drawn in one colour, and the application tiles.
LINES = {**{name: drawing(source) for name, source in by_name(SMALL_NAMES).items()}, **PROGRAMS, **{name: status.filled(drawing(source)) for name, source in by_name(applications.SYMBOLS).items()}}
TILES = {name: colour.tile(paint, drawing(source)) for (paint, source), names in applications.TILES.items() for name in names.split()}


def split(section):
    context, _, size = section.partition('/')
    return context.removesuffix('@2x'), size


def takes_lines(section, entry):
    context, size = split(section)
    return size == 'symbolic' or context in ('actions', 'status') or (context in ('devices', 'places') and size in SMALL)


def line_svg(name, mode):
    return actions.document(LINES[name], mode, status.PAINT)


def coloured(section, name):
    """The SVG that takes the place of a coloured file, or None."""
    context, size = split(section)
    if context == 'animations':
        return colour.SPINNERS.get(name)
    if context == 'emblems' or (context, size) == ('status', '32'):
        return colour.EMBLEMS.get(name)
    if context == 'categories' or (context, size) in (('devices', 'scalable'), ('places', '48')):
        return colour.TILES.get(name)
    return TILES.get(name) or colour.TILES.get(name) if context == 'apps' and size != 'symbolic' else None


NATIVE = {('apps', 'scalable'): 'apps', ('apps', '32'): 'apps', ('devices', 'scalable'): 'devices', ('places', '48'): 'places', ('mimes', '48'): 'mimetypes'}


def artwork(native, context, name):
    """A Deepin file: the vector, else the largest image, else None."""
    vector = native/context/'scalable'/(name+'.svg')
    if vector.is_file():
        return vector
    images = [path for path in (native/context).glob('*/'+name+'.png') if path.parent.name.isdigit()]
    return max(images, key=lambda path: int(path.parent.name), default=None)


def original(native, section, name):
    """The Deepin file that fills in a file, or None.

    The one that the lists give, or else the one of the same name, which the variants show already.
    """
    context = NATIVE.get(split(section))
    if context is None:
        return None
    listed = 'apps/'+applications.LINKS[name] if context == 'apps' and name in applications.LINKS else originals.LINKS.get(name) if context != 'apps' else None
    return artwork(native, *(listed.split('/') if listed else (context, name)))


def replace_coloured(theme, native):
    count = 0
    for directory in sorted(path for path in theme.glob('*/*') if path.is_dir() and split(path.relative_to(theme).as_posix())[1] != 'symbolic'):
        section = directory.relative_to(theme).as_posix()
        for path in sorted(directory.iterdir()):
            if path.suffix not in ('.svg', '.png') or (path.is_symlink() and '/Nirvana/' in os.readlink(path)):
                continue
            source = original(native, section, path.stem)
            drawn = coloured(section, path.stem) if source is None else None
            if drawn is not None:
                # The spinners were images; the drawing is a vector for every size.
                write_override(path.with_suffix('.svg') if path.suffix == '.svg' else path.parent/(path.stem+'.svg'), drawn.encode())
                if path.suffix == '.png':
                    path.unlink()
            elif source is not None:
                path.unlink()
                link = path.parent/(path.stem+source.suffix)
                link.unlink(missing_ok=True)
                # Final sibling path, independent of staging.
                link.symlink_to(Path('../../../Nirvana')/source.relative_to(native))
            else:
                continue
            count += 1
    return count


def place_symbol(section, name):
    """The Deepin symbol that nirvana_places.py gives to a name in one colour, as (context, name), or None."""
    size = split(section)[1]
    if size == 'symbolic':
        return PLACES.get(name)
    if size in SMALL:
        for start, symbol in (('user-trash', 'user-trash-symbolic'), ('drive-harddisk', 'drive-harddisk-symbolic'),
                              ('drive-removable-media', 'drive-harddisk-symbolic'), ('computer', 'computer-symbolic')):
            if name.startswith(start):
                return PLACES[symbol]
    return None


def replace_places(theme, mode, fallback):
    """The Deepin symbols of the places, over the copies that nirvana_places.py leaves at other scales."""
    count = 0
    for path in sorted([*theme.glob('places*/*/*.svg'), *theme.glob('devices*/*/*.svg'), *theme.glob('actions*/symbolic/*.svg')]):
        found = place_symbol(path.parent.relative_to(theme).as_posix(), path.stem)
        source = found and fallback/found[0]/'16'/(found[1]+'.svg')
        if source and source.is_file():
            write_override(path, recolor(source, INK[mode]))
            count += 1
    return count


def prune(theme):
    """Remove the directories that the index does not list: nothing can show what is in them."""
    entry = actions.read_index(theme/'index.theme')['Icon Theme']
    listed = set(filter(None, (entry.get('Directories', '')+','+entry.get('ScaledDirectories', '')).split(',')))
    if not listed:
        return
    for directory in list(theme.glob('*/*')):
        if directory.is_dir() and directory.relative_to(theme).as_posix() not in listed:
            shutil.rmtree(directory)


def apply_rest(themes, modes=('Light', 'Dark'), interface=None):
    """Fill in the files that are left; return the count written."""
    themes = Path(themes)
    count = status.replace_icons(themes, modes, LINES, lambda name, mode: line_svg(name, mode).encode(), takes_lines, interface)
    count += status.replace_icons(themes, modes, actions.ICONS, lambda name, mode: actions.icon_bytes(name, mode, actions.PREBUILT), takes_lines, interface)
    for mode in modes:
        theme = themes/status.HOLDER[mode]
        if (theme/'index.theme').is_file():
            prune(theme)
            count += replace_coloured(theme, themes/'Nirvana')
            count += replace_places(theme, mode, themes/'Nirvana-Fallback')
    return count
