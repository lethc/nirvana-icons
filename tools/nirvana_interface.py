"""Compose both variants from the Nirvana artwork and the rounded interface icons.

interface-icons/layout.json says which names go in which directory: the sizes at which an icon is plain, and the
one at which it is in colour. The files start empty and the drawing modules fill them in.
"""
import configparser
import io
import json
from pathlib import Path
import tempfile

from nirvana_places import apply_places

INTERFACE = 'Nirvana-Interface'
LAYOUT = Path(__file__).resolve().parents[1]/'interface-icons/layout.json'
CONTEXTS = {'apps': 'Applications', 'places': 'Places', 'devices': 'Devices',
            'mimetypes': 'MimeTypes'}

def directory_order(directory):
    """Fixed-size directories before scalable ones: on a tie, the first listed wins."""
    return (directory.endswith('/scalable'), directory)


def read_index(path):
    index = configparser.ConfigParser(interpolation=None, strict=False)
    index.optionxform = str
    index.read(path)
    return index


def write_index(path, index):
    output = io.StringIO()
    index.write(output, space_around_delimiters=False)
    path.write_text(output.getvalue())


def read_layout():
    return json.loads(LAYOUT.read_text())


def entries(layout):
    """Every (directory, name) of one theme of the layout."""
    return [(directory, name) for directories, names in layout['icons'].items()
            for directory in directories.split() for name in names.split()]


def prepare_interface(themes, layout=None):
    """Create Nirvana-Interface with its directories and empty files, unless it exists."""
    target = themes/INTERFACE
    if (target/'index.theme').is_file():
        return target
    layout = (layout or read_layout())[INTERFACE]
    with tempfile.TemporaryDirectory(prefix='.nirvana-interface-', dir=themes) as temporary:
        staged = Path(temporary)/INTERFACE
        for directory in layout['directories']:
            (staged/directory).mkdir(parents=True)
        for directory, name in entries(layout):
            (staged/directory/(name+'.svg')).touch()
        index = configparser.ConfigParser(interpolation=None)
        index.optionxform = str
        index['Icon Theme'] = {'Name': INTERFACE, 'Comment': 'Rounded interface icons for Nirvana-Light and Nirvana-Dark',
                               'Inherits': 'Adwaita,hicolor', 'FollowsColorScheme': 'true', 'Hidden': 'true',
                               'Directories': ','.join(layout['directories'])}
        for directory, entry in layout['directories'].items():
            index[directory] = entry
        write_index(staged/'index.theme', index)
        (staged/'.nirvana-package').write_text('nirvana-icons 1.0.0\n')
        # The builder can have created an empty directory already.
        if target.exists():
            target.rmdir()
        staged.rename(target)
    return target


def apply_light_overlay(theme, layout=None):
    """Give the light variant its own files for what Nirvana-Interface has in the colours of the dark one."""
    from nirvana_dark import write_override
    layout = (layout or read_layout())['Nirvana-Light']
    for directory, name in entries(layout):
        destination = theme/directory/(name+'.svg')
        # Linked Nirvana artwork keeps priority over an application icon of the overlay.
        if not (destination.is_symlink() and '/Nirvana/' in '/'+str(destination.readlink())):
            write_override(destination, b'')
    index = read_index(theme/'index.theme')
    directories = index['Icon Theme']['Directories'].split(',')
    for directory, entry in layout['directories'].items():
        if directory not in directories:
            directories.append(directory)
            index[directory] = entry
    index['Icon Theme']['Directories'] = ','.join(filter(None, directories))
    write_index(theme/'index.theme', index)


def discard_empty(theme):
    """Remove the files that nothing filled in, so that the next theme answers; return their names."""
    empty = [path for path in theme.rglob('*.svg') if not path.is_symlink() and path.stat().st_size == 0]
    for path in empty:
        path.unlink()
    return sorted({path.relative_to(theme).as_posix() for path in empty})


def apply_interface(themes, layout=None, modes=('Light', 'Dark')):
    """Use the rounded interface in both modes while retaining Nirvana artwork and Deepin places.

    Neither variant inherits Bloom UI; shared original artwork stays untouched.
    """
    themes = Path(themes).resolve()
    interface = prepare_interface(themes, layout)
    from nirvana_status import apply_status
    from nirvana_symbols import apply_symbols
    from nirvana_rest import apply_rest
    apply_status(themes, modes=('Dark',))
    apply_symbols(themes, modes=('Dark',))
    apply_rest(themes, modes=('Dark',))
    undrawn = [INTERFACE+'/'+path for path in discard_empty(interface)]
    interface_names = {p.stem for context in ('actions', 'status', 'emblems', 'categories', 'animations')
                       for p in (interface/context).rglob('*') if p.is_file()}
    interface_names.update(p.stem for p in interface.rglob('*')
                           if p.is_file() and ('symbolic' in p.parts or p.stem.endswith('-symbolic')))
    applications = {p.stem for p in (interface/'apps/scalable').glob('*') if p.is_file()}
    # Desktop app IDs must keep the explicitly selected file-manager artwork.
    applications.update(('org.kde.dolphin', 'dolphin', 'file-manager', 'org.gnome.Nautilus'))
    kept = 0
    for mode in modes:
        if mode not in ('Light', 'Dark'):
            raise ValueError('Invalid icon mode: '+mode)
        with tempfile.TemporaryDirectory(prefix='.nirvana-interface-', dir=themes) as temporary:
            stage = Path(temporary)
            for name in ('Nirvana', 'Nirvana-Fallback'):
                (stage/name).symlink_to(themes/name, target_is_directory=True)
            variant = stage/('Nirvana-'+mode)
            variant.mkdir()
            directories = set()
            for context in CONTEXTS:
                # Fixed-size PNG from the original DCI images, and scalable
                # SVG from the vector artwork: both keep their file kind.
                rasters = [p for p in (themes/'Nirvana'/context).glob('*/*.png') if p.parent.name.isdigit()]
                vectors = list((themes/'Nirvana'/context/'scalable').glob('*.svg'))
                for source in rasters+vectors:
                    if not source.is_file():
                        continue
                    name = source.stem
                    if name.endswith('-symbolic') or (name in interface_names and not (context == 'apps' and name in applications)):
                        continue
                    destination = variant/context/source.parent.name/source.name
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    # Refer to the final sibling path, independent of staging.
                    destination.symlink_to(Path('../../../Nirvana')/context/source.parent.name/source.name)
                    directories.add(destination.parent.relative_to(variant).as_posix())
                    kept += 1
            # Discard all legacy directories and monochrome/adaptive DCI overrides.
            index = configparser.ConfigParser(interpolation=None)
            index.optionxform = str
            index['Icon Theme'] = {'Name': 'Nirvana-'+mode, 'Comment': 'Nirvana artwork with rounded interface icons',
                                   'Inherits': INTERFACE+',hicolor', 'FollowsColorScheme': 'true',
                                   'Directories': ','.join(sorted(directories, key=directory_order))}
            for directory in sorted(directories):
                context, size = directory.split('/')
                if size == 'scalable':
                    index[directory] = {'Size': '16', 'MinSize': '12', 'MaxSize': '512', 'Type': 'Scalable',
                                        'Context': CONTEXTS[context]}
                else:
                    index[directory] = {'Size': size, 'Type': 'Fixed', 'Context': CONTEXTS[context]}
            write_index(variant/'index.theme', index)
            if mode == 'Light':
                apply_light_overlay(variant, layout)
            apply_places(stage, modes=(mode,))
            # The rounded file-manager action icons, ahead of the fixed-size ones of the same names.
            from nirvana_actions import apply_actions
            apply_actions(stage, modes=(mode,))
            if mode == 'Light':
                apply_status(stage, modes=(mode,), interface=interface)
                apply_symbols(stage, modes=(mode,), interface=interface)
                apply_rest(stage, modes=(mode,), interface=interface)
                undrawn += [variant.name+'/'+path for path in discard_empty(variant)]
            (variant/'.nirvana-package').write_text('nirvana-icons 1.0.0\n')
            current = themes/('Nirvana-'+mode)
            backup = stage/'previous-variant'
            if current.exists():
                current.rename(backup)
            try:
                variant.rename(current)
            except OSError:
                if backup.exists():
                    backup.rename(current)
                raise
    from nirvana_apps import apply_app_aliases
    app_aliases = apply_app_aliases(themes)
    return {'colored_aliases': kept, 'interface': INTERFACE, 'app_aliases': app_aliases, 'undrawn': undrawn}
