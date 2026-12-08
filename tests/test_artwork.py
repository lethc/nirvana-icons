"""The artwork in icons/ is real vector art: well-formed and free of embedded bitmaps."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ICONS = Path(__file__).resolve().parents[1]/'icons'
# Applications that used to exist only as raster images.
CONVERTED = ('CMakeSetup', 'com.apps.brave', 'com.apps.dconf-editor', 'dbeaver', 'gvim',
             'kate', 'krfb', 'kwrite', 'preferences-desktop-font', 'utilities-terminal')


class ArtworkTests(unittest.TestCase):
    def test_converted_icons_are_svg_without_bitmaps(self):
        for name in CONVERTED:
            path = ICONS/(name+'_image.svg')
            with self.subTest(name=name):
                self.assertTrue(path.is_file())
                root = ET.parse(path).getroot()
                self.assertTrue(root.tag.endswith('svg'))
                tags = {element.tag.rsplit('}', 1)[-1] for element in root.iter()}
                self.assertNotIn('image', tags)
                self.assertIsNotNone(root.get('viewBox'))

    def test_every_icon_is_plain_vector_art(self):
        # No embedded bitmaps, and no live text that would depend on installed fonts.
        forbidden = {'image', 'text', 'script', 'foreignObject'}
        for path in sorted(ICONS.glob('*_image.svg')):
            tags = {element.tag.rsplit('}', 1)[-1] for element in ET.parse(path).getroot().iter()}
            with self.subTest(icon=path.name):
                self.assertFalse(tags & forbidden, tags & forbidden)


if __name__ == '__main__':
    unittest.main()
