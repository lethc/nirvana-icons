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
            self.assertEqual(report['raster_icons'], 0)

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
    """Icons with no SVG come ready-made in raster/ and are only copied."""
    def source(self, root):
        root = super().source(root)
        for name, data in (('only-png', b'red'), ('same-png', b'red'), ('other-png', b'blue')):
            for size in builder.SIZES:
                path = root/'raster/apps'/str(size)/(name+'.png')
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data+str(size).encode())
        # An icon that also has an SVG must keep the vector.
        for size in builder.SIZES:
            path = root/'raster/apps'/str(size)/'deepin-terminal.png'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b'stale')
        return root

    def test_every_size_is_copied_without_touching_the_pixels(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = self.build(root)
            apps = root/'out/Nirvana/apps'
            for size in builder.SIZES:
                self.assertEqual((apps/str(size)/'only-png.png').read_bytes(), b'red'+str(size).encode())
            self.assertFalse((apps/'scalable/only-png.svg').exists())
            self.assertEqual(report['raster_icons'], 3)

    def test_identical_images_are_stored_once(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.build(root)
            apps = root/'out/Nirvana/apps'
            pair = (apps/'96/same-png.png', apps/'96/only-png.png')
            self.assertEqual(sum(path.is_symlink() for path in pair), 1)
            self.assertEqual(pair[0].read_bytes(), pair[1].read_bytes())
            self.assertFalse((apps/'96/other-png.png').is_symlink())

    def test_vector_wins_over_raster_with_the_same_name(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.build(root)
            apps = root/'out/Nirvana/apps'
            self.assertTrue((apps/'scalable/deepin-terminal.svg').is_file())
            self.assertFalse((apps/'96/deepin-terminal.png').exists())

    def test_building_needs_neither_pillow_nor_librsvg(self):
        for name in ('build_theme.py', 'install_theme.py', 'nirvana_places.py', 'nirvana_interface.py'):
            text = (TOOLS/name).read_text()
            self.assertNotIn('PIL', text, name)
            self.assertNotIn('rsvg', text, name)


if __name__ == '__main__':
    unittest.main()
