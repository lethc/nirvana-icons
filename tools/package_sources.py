#!/usr/bin/env python3
"""Bundle only the original inputs required by build_theme.py, excluding svg/."""
import argparse
import hashlib
import json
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
    for directory in ('icons', 'interface-icons/bloom', 'theme-icons/bloom', 'licenses'):
        shutil.copytree(source/directory, stage/directory, symlinks=True)
    shutil.copyfile(source/'interface-icons/COPYRIGHT', stage/'interface-icons/COPYRIGHT')
    for name in ('sevidde-dark.tar.xz', 'sevidde-dark.tar.xz.sha256', 'sevidde-light.tar.xz', 'sevidde-light.tar.xz.sha256'):
        shutil.copyfile(source/'interface-icons'/name, stage/'interface-icons'/name)
    cache = {}
    def copy_file(src, dest):
        data = src.read_bytes(); key = hashlib.sha256(data).hexdigest()
        dest.parent.mkdir(parents=True, exist_ok=True)
        if key in cache:
            import os
            dest.symlink_to(os.path.relpath(cache[key], dest.parent))
        else:
            dest.write_bytes(data); cache[key] = dest
    def dci(src, dest):
        sizes = sorted((p for p in src.iterdir() if p.is_dir() and p.name.isdigit()), key=lambda p:int(p.name), reverse=True)
        if not sizes:
            if (src/'recovered').is_dir():
                for f in (src/'recovered').glob('*.webp'):copy_file(f, dest/'recovered'/f.name)
            return
        for mode in ('light', 'dark'):
            for size in sizes:
                state = size/('normal.'+mode)
                if not state.is_dir():state=size/'normal.light'
                if not state.is_dir():continue
                scales=sorted((p for p in state.iterdir() if p.is_dir() and p.name.isdigit()), key=lambda p:int(p.name), reverse=True)
                if not scales:continue
                for f in scales[0].iterdir():
                    if f.is_file():copy_file(f,dest/size.name/('normal.'+mode)/scales[0].name/f.name)
                break
    for folder in (source/'dci-extracted/bloom').iterdir():
        if folder.is_dir():dci(folder, stage/'dci-extracted/bloom'/folder.name)
    records=json.loads((source/'reports/component-dci-manifest.json').read_text())
    for record in records:
        if '/dsg/icons/bloom/' not in record['source_path']:
            dci(source/record['output'], stage/record['output'])
    (stage/'reports').mkdir()
    (stage/'reports/component-dci-manifest.json').write_text(json.dumps(records))
    shutil.copytree(Path(__file__).parent, stage/'tools', ignore=shutil.ignore_patterns('__pycache__'))
    (stage/'SOURCE.txt').write_text('Original assets collected from Deepin 25.2 ISO. See licenses/.\nOnly normal DCI layers at the highest available resolution are bundled.\nHand-recreated svg/ assets are intentionally excluded.\n')
    args.archive.parent.mkdir(parents=True, exist_ok=True)
    def normalise(info):
        info.uid=info.gid=0;info.uname=info.gname='root';info.mtime=0
        return info
    with tarfile.open(args.archive,'w:xz',preset=6) as tar:
        for p in sorted(stage.iterdir()):tar.add(p,arcname=p.name,filter=normalise)
    print(f'{args.archive}: {args.archive.stat().st_size/1048576:.1f} MiB')

if __name__=='__main__':main()
