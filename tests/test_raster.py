"""The ready-made PNG files in raster/ are complete, so installing needs no image tools."""
from pathlib import Path
import struct
import sys
import unittest

TOOLS = Path(__file__).resolve().parents[1]/'tools'
sys.path.insert(0, str(TOOLS))
from nirvana_places import GLYPH_SIZES, GLYPH_SYMBOLS, INK, RASTER, glyph_png

SIZES = (16, 24, 32, 48, 64, 96, 128, 256, 512)


def png_size(path):
    header = path.read_bytes()[:24]
    assert header[:8] == b'\x89PNG\r\n\x1a\n', path
    return struct.unpack('>II', header[16:24])


class RasterTests(unittest.TestCase):
    def test_every_icon_has_all_sizes_with_the_right_dimensions(self):
        masters = sorted(RASTER.glob('*/512/*.png'))
        self.assertTrue([m for m in masters if m.parts[-3] != 'glyphs'])
        for master in masters:
            context = master.parents[1]
            if context.name == 'glyphs':
                continue
            for size in SIZES:
                with self.subTest(icon=master.stem, size=size):
                    path = context/str(size)/master.name
                    self.assertTrue(path.is_file())
                    self.assertEqual(png_size(path), (size, size))

    def test_no_size_exists_without_its_512_master(self):
        for path in RASTER.glob('*/*/*.png'):
            if path.parents[1].name == 'glyphs':
                continue
            with self.subTest(icon=path.stem):
                self.assertTrue((path.parents[1]/'512'/path.name).is_file())

    def test_sidebar_glyphs_exist_for_both_modes(self):
        for mode in INK:
            for symbol in GLYPH_SYMBOLS:
                for size in GLYPH_SIZES:
                    with self.subTest(mode=mode, symbol=symbol, size=size):
                        self.assertEqual(png_size(RASTER/'glyphs'/mode/f'{symbol}-{size}.png'), (size, size))

    def test_a_missing_glyph_asks_for_make_raster(self):
        with self.assertRaisesRegex(FileNotFoundError, 'make_raster'):
            glyph_png('Light', 'no-such-symbol', 16)


if __name__ == '__main__':
    unittest.main()
