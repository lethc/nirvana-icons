#!/usr/bin/env python3
"""Install Nirvana from a checkout of this repository (--source), a source bundle or a built archive."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

CURSOR_THEMES = ('Bloom',)
THEMES = ('Nirvana', 'Nirvana-Fallback', 'Nirvana-Light', 'Nirvana-Dark', 'Nirvana-Interface', *CURSOR_THEMES)
MARKER = '.nirvana-package'
VERSION_LINE = 'nirvana-icons 1.0.0\n'
FILE_MANAGER_ALIASES = ('org.kde.dolphin', 'dolphin', 'file-manager', 'org.gnome.Nautilus')


def configure_file_manager(theme):
    """Use the original Deepin file-manager artwork for desktop app IDs."""
    for target in [*(theme/'apps').glob('*/dde-file-manager.png'), *(theme/'apps').glob('*/dde-file-manager.svg')]:
        if not target.is_file():
            continue
        for name in FILE_MANAGER_ALIASES:
            alias = target.with_name(name+target.suffix)
            alias.unlink(missing_ok=True)
            alias.symlink_to(target.name)


def build_from(sources, output):
    subprocess.run([sys.executable, str(sources/'tools/build_theme.py'),
                    '--source', str(sources), '--output', str(output)], check=True)


def prepare(stage, archive=None, source=None):
    """Build the icon themes and the Bloom cursor theme under `stage` and return the directory holding them."""
    if source:
        sources = source
        build_from(sources, stage/'built')
        built = stage/'built'
    else:
        with tarfile.open(archive) as package:
            package.extractall(stage/'input', filter='data')
        built = sources = stage/'input'
        if not (built/'Nirvana/index.theme').is_file():
            build_from(built, stage/'built')
            built = stage/'built'
    configure_file_manager(built/'Nirvana')
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from nirvana_interface import apply_interface
    # The SeviDDE interface sources travel inside the archive, so the
    # installer works from any location and not only from a checkout.
    sevi = [sources/'interface-icons'/('sevidde-'+mode+'.tar.xz') for mode in ('dark', 'light')]
    apply_interface(built, *(path if path.is_file() else None for path in sevi))
    for theme in THEMES:
        root = built/theme
        if not (root/'index.theme').is_file():
            raise ValueError('Missing theme: '+theme)
        for path in root.rglob('*'):
            if path.is_symlink() and (not path.exists() or not path.resolve().is_relative_to(built)):
                raise ValueError('Invalid theme symlink: '+str(path))
        (root/MARKER).write_text(VERSION_LINE)
    return built


def pack(output, source=None, archive=None):
    """Write a release archive of the finished themes plus its .sha256 file.

    The archive holds the theme folders (icons and the Bloom cursors) at its top level, so extracting it
    into an icons directory installs them; install.sh does exactly that. A name
    ending in .xz is compressed, anything else is a plain tar (faster to make).
    """
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.nirvana-pack-', dir=output.parent) as temporary:
        built = prepare(Path(temporary), archive=archive, source=source)
        partial = output.with_name(output.name+'.part')
        mode = 'w:xz' if output.name.endswith('.xz') else 'w'
        with tarfile.open(partial, mode) as package:
            for theme in THEMES:
                # Fixed owner and times: the same sources give the same bytes.
                def clean(info):
                    info.uid = info.gid = 0
                    info.uname = info.gname = 'root'
                    info.mtime = 0
                    return info
                package.add(built/theme, arcname=theme, filter=clean)
        partial.replace(output)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_name(output.name+'.sha256').write_text(digest+'  '+output.name+'\n')
    return digest


def install(archive, destination, checksum=None, source=None):
    if archive and checksum:
        expected = checksum.read_text().split()[0]
        if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
            raise ValueError('Nirvana archive checksum mismatch')
    destination.mkdir(parents=True, exist_ok=True)
    # Stage on the destination filesystem so theme renames are atomic.
    with tempfile.TemporaryDirectory(prefix='.nirvana-install-', dir=destination) as temporary:
        stage = Path(temporary)
        built = prepare(stage, archive=archive, source=source)
        for theme in THEMES:
            target = destination/theme
            if target.exists() and not (target/MARKER).is_file():
                raise ValueError('Refusing to replace an unmanaged theme: '+str(target))
        replaced = []
        try:
            for theme in THEMES:
                target = destination/theme
                backup = stage/('old-'+theme)
                if target.exists():
                    target.rename(backup)
                replaced.append((target, backup))
                (built/theme).rename(target)
        except OSError:
            for target, backup in reversed(replaced):
                if target.exists():
                    shutil.rmtree(target)
                if backup.exists():
                    backup.rename(target)
            raise
        if shutil.which('gtk-update-icon-cache'):
            for theme in THEMES:
                if theme in CURSOR_THEMES:
                    continue
                subprocess.run(['gtk-update-icon-cache', '-f', '-t', str(destination/theme)], check=True)
    print('Installed Nirvana light/dark in '+str(destination))


def main():
    bundle = Path(__file__).resolve().parents[1]/'dist/nirvana-icons-1.0.0.tar.xz'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, default=bundle)
    parser.add_argument('--source', type=Path,
                        help='build from a checkout of nirvana-icons instead of an archive')
    parser.add_argument('--pack', type=Path, metavar='FILE',
                        help='write a release archive (and FILE.sha256) instead of installing')
    parser.add_argument('--destination', type=Path,
                        default=Path(os.environ.get('XDG_DATA_HOME', Path.home()/'.local/share'))/'icons')
    args = parser.parse_args()
    if args.pack:
        if not args.source:
            parser.error('--pack needs --source')
        print('sha256 '+pack(args.pack, source=args.source.resolve()))
        return
    if args.source:
        install(None, args.destination.resolve(), source=args.source.resolve())
        return
    checksum = args.archive.with_suffix(args.archive.suffix+'.sha256')
    install(args.archive.resolve(), args.destination.resolve(), checksum if checksum.is_file() else None)


if __name__ == '__main__':
    main()
