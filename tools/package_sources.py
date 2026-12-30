#!/usr/bin/env python3
"""Bundle the inputs required by build_theme.py."""
import argparse
from pathlib import Path
import shutil
import tarfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--stage', type=Path, required=True)
    parser.add_argument('--archive', type=Path, required=True)
    args = parser.parse_args()
    source, stage = args.source.resolve(), args.stage.resolve()
    stage.mkdir(parents=True, exist_ok=False)
    for directory in ('icons', 'raster', 'interface-icons/bloom', 'interface-icons/actions', 'interface-icons/status', 'interface-icons/symbols', 'theme-icons/bloom', 'licenses'):
        shutil.copytree(source/directory, stage/directory, symlinks=True)
    shutil.copyfile(source/'interface-icons/COPYRIGHT', stage/'interface-icons/COPYRIGHT')
    for name in ('sevidde-dark.tar.xz', 'sevidde-dark.tar.xz.sha256', 'sevidde-light.tar.xz', 'sevidde-light.tar.xz.sha256'):
        shutil.copyfile(source/'interface-icons'/name, stage/'interface-icons'/name)
    shutil.copytree(Path(__file__).parent, stage/'tools', ignore=shutil.ignore_patterns('__pycache__'))
    (stage/'SOURCE.txt').write_text('Nirvana artwork and assets collected from Deepin 25.2 ISO. See licenses/.\n')
    args.archive.parent.mkdir(parents=True, exist_ok=True)
    def normalise(info):
        info.uid=info.gid=0;info.uname=info.gname='root';info.mtime=0
        return info
    with tarfile.open(args.archive,'w:xz',preset=6) as tar:
        for p in sorted(stage.iterdir()):tar.add(p,arcname=p.name,filter=normalise)
    print(f'{args.archive}: {args.archive.stat().st_size/1048576:.1f} MiB')

if __name__=='__main__':main()
