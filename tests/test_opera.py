"""The other Opera editions are drawn from the plain icon, with nothing that Qt cannot draw."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
import nirvana_opera as opera


class OperaTests(unittest.TestCase):
    def test_the_icons_in_the_repository_are_the_drawings(self):
        made = opera.drawings((opera.ICONS/'opera_image.svg').read_text())
        self.assertEqual(sorted(made), ['opera-beta', 'opera-developer', 'opera-gx'])
        for name, text in made.items():
            with self.subTest(icon=name):
                self.assertEqual((opera.ICONS/(name+'_image.svg')).read_text(), text)
                self.assertNotIn('clip', text)
                self.assertNotIn('<text', text)


if __name__ == '__main__':
    unittest.main()
