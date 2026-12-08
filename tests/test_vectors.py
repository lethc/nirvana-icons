"""SVG artwork stays vector: copied byte for byte, deduplicated by link, never rasterised."""
from importlib.machinery import SourceFileLoader
from pathlib import Path
import sys
import tempfile
import types
import unittest

TOOLS = Path(__file__).resolve().parents[1]/'tools'
sys.path.insert(0, str(TOOLS))
builder = SourceFileLoader('nirvana_build', str(TOOLS/'build_theme.py')).load_module()

SVG = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><rect width="8" height="8" fill="#c33"/></svg>'
OTHER = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><circle cx="4" cy="4" r="3"/></svg>'


class BuildFixture:
    """A minimal source tree and a build that skips the Sevi interface layer."""
    def source(self, root):
        for context in builder.CONTEXTS:
            (root/'theme-icons/bloom'/context).mkdir(parents=True)
            (root/'interface-icons/bloom'/context).mkdir(parents=True)
        (root/'icons').mkdir()
        (root/'licenses').mkdir()
        (root/'interface-icons/COPYRIGHT').write_text('test')
        (root/'icons/deepin-terminal_image.svg').write_bytes(SVG)
        (root/'icons/same-design_image.svg').write_bytes(SVG)
        (root/'icons/dde-file-manager_image.svg').write_bytes(OTHER)
        return root

    def build(self, root):
        stub = types.ModuleType('nirvana_interface')
        stub.apply_interface = lambda *args: {}
        previous = sys.modules.get('nirvana_interface')
        sys.modules['nirvana_interface'] = stub
        try:
            return builder.build(self.source(root/'source'), root/'out')
        finally:
            if previous is None:
                del sys.modules['nirvana_interface']
            else:
                sys.modules['nirvana_interface'] = previous


class VectorBuildTests(BuildFixture, unittest.TestCase):
    def test_svg_is_copied_unchanged_and_never_rasterised(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = self.build(root)
            apps = root/'out/Nirvana/apps'
            self.assertEqual((apps/'scalable/deepin-terminal.svg').read_bytes(), SVG)
            self.assertEqual((apps/'scalable/dde-file-manager.svg').read_bytes(), OTHER)
            self.assertFalse(list(apps.glob('*/deepin-terminal.png')))
            self.assertEqual(report['raster_source_jobs'], 0)

    def test_identical_art_and_aliases_are_links_to_one_vector(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = self.build(root)
            scalable = root/'out/Nirvana/apps/scalable'
            self.assertTrue((scalable/'same-design.svg').is_symlink())
            self.assertEqual((scalable/'same-design.svg').resolve(), (scalable/'deepin-terminal.svg').resolve())
            # ALIASES point dolphin at the Deepin file manager artwork.
            self.assertTrue((scalable/'dolphin.svg').is_symlink())
            self.assertEqual((scalable/'dolphin.svg').resolve(), (scalable/'dde-file-manager.svg').resolve())
            self.assertEqual((scalable/'kitty.svg').resolve(), (scalable/'deepin-terminal.svg').resolve())
            self.assertGreaterEqual(report['vector_icons'], 6)


class RasterArtworkTests(BuildFixture, unittest.TestCase):
    """Names without an SVG keep a PNG in icons/ that the builder scales to every size."""
    def source(self, root):
        from PIL import Image
        root = super().source(root)
        for name, colour in (('only-png', (200, 30, 30, 255)), ('same-png', (200, 30, 30, 255)), ('other-png', (30, 30, 200, 255))):
            Image.new('RGBA', (512, 512), colour).save(root/'icons'/(name+'_image.png'))
        return root

    def test_png_artwork_is_scaled_to_every_size_without_dci(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.build(root)
            apps = root/'out/Nirvana/apps'
            for size in builder.SIZES:
                with Image.open(apps/str(size)/'only-png.png') as image:
                    self.assertEqual(image.size, (size, size))
            self.assertFalse((apps/'scalable/only-png.svg').exists())
            self.assertFalse((root/'source/dci-extracted').exists())

    def test_identical_png_artwork_is_stored_once(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.build(root)
            apps = root/'out/Nirvana/apps'
            self.assertTrue((apps/'96/same-png.png').is_symlink() != (apps/'96/only-png.png').is_symlink())
            self.assertFalse((apps/'96/other-png.png').is_symlink())

    def test_vector_wins_over_png_with_the_same_name(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = self.source(root/'source')
            from PIL import Image
            Image.new('RGBA', (512, 512), (1, 2, 3, 255)).save(source/'icons/deepin-terminal_image.png')
            stub = types.ModuleType('nirvana_interface'); stub.apply_interface = lambda *args: {}
            sys.modules['nirvana_interface'] = stub
            try:
                builder.build(source, root/'out')
            finally:
                del sys.modules['nirvana_interface']
            apps = root/'out/Nirvana/apps'
            self.assertTrue((apps/'scalable/deepin-terminal.svg').is_file())
            self.assertFalse((apps/'96/deepin-terminal.png').exists())


if __name__ == '__main__':
    unittest.main()
