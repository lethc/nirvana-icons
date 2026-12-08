#!/usr/bin/env python3
"""Regenerate the ready-made PNG files kept in raster/.

The theme builder only copies these files, so installing needs neither Pillow
nor librsvg. Run this when you change one of them:

  raster/<context>/512/<name>.png   the master of an icon that has no SVG yet;
                                    the other sizes are scaled down from it.
  raster/glyphs/<mode>/<symbol>-<size>.png
                                    monochrome sidebar glyphs drawn from the
                                    Bloom symbolic SVGs (needs rsvg-convert).

Needs Pillow and rsvg-convert; nothing else in the repository does.
"""
import argparse
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nirvana_places import GLYPH_SIZES, GLYPH_SYMBOLS, INK, SYMBOLS, recolor

ROOT = Path(__file__).resolve().parents[1]
RASTER = ROOT/'raster'
SIZES = (16, 24, 32, 48, 64, 96, 128, 256, 512)


def scale(names=None):
    from PIL import Image
    count = 0
    for context in sorted(p for p in RASTER.iterdir() if p.is_dir() and p.name != 'glyphs'):
        for master in sorted((context/'512').glob('*.png')):
            if names and master.stem not in names:
                continue
            with Image.open(master) as image:
                image = image.convert('RGBA')
                for size in SIZES[:-1]:
                    target = context/str(size)/master.name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    image.resize((size, size), Image.Resampling.LANCZOS).save(target, optimize=True)
                    count += 1
    return count


def glyphs():
    count = 0
    for mode, ink in INK.items():
        for symbol in GLYPH_SYMBOLS:
            context, original = SYMBOLS[symbol]
            svg = recolor(ROOT/'theme-icons/bloom'/context/'16'/(original+'.svg'), ink)
            for size in GLYPH_SIZES:
                png = subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size)],
                                     input=svg, stdout=subprocess.PIPE, check=True).stdout
                target = RASTER/'glyphs'/mode/f'{symbol}-{size}.png'
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(png)
                count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--sizes', action='store_true', help='only rescale the icons')
    parser.add_argument('--glyphs', action='store_true', help='only redraw the sidebar glyphs')
    parser.add_argument('names', nargs='*', help='limit --sizes to these icon names')
    args = parser.parse_args()
    both = not (args.sizes or args.glyphs)
    if args.sizes or both:
        print(f'{scale(set(args.names))} scaled PNG files')
    if args.glyphs or both:
        print(f'{glyphs()} sidebar glyph PNG files')


if __name__ == '__main__':
    main()
