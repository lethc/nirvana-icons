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


class VectorBuildTests(unittest.TestCase):
    def source(self, root):
        for context in builder.CONTEXTS:
            (root/'theme-icons/bloom'/context).mkdir(parents=True)
            (root/'interface-icons/bloom'/context).mkdir(parents=True)
        (root/'icons').mkdir()
        (root/'dci-extracted/bloom').mkdir(parents=True)
        (root/'reports').mkdir()
        (root/'reports/component-dci-manifest.json').write_text('[]')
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


if __name__ == '__main__':
    unittest.main()
