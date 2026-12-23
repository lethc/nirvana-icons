"""The folders that file managers offer: one drawing, with a colour or a symbol each."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
import nirvana_folders as folders
from build_theme import ALIASES

# What the "New folder" dialog of KDE asks for.
KDE = ('red', 'yellow', 'orange', 'green', 'cyan', 'blue', 'violet', 'brown', 'grey')
KDE_SYMBOLS = ('bookmark', 'cloud', 'development', 'games', 'mail', 'music', 'print', 'tar', 'temp', 'important')


def without_colours(text):
    return re.sub(r'<title>.*?</title>', '', folders.COLOUR.sub('#', text))


def main_colour(name):
    """OKLCH of the middle of the folder's front."""
    text = (folders.ICONS/('folder_image.svg' if name == folders.ORIGINAL else f'folder-{name}_image.svg')).read_text()
    value = re.search(r'offset="0.5011286681715575" stop-color="#([0-9a-f]{6})"', text)[1]
    return folders.oklch(*(int(value[i:i+2], 16)/255 for i in (0, 2, 4)))


class FolderTests(unittest.TestCase):
    def test_the_repository_holds_what_the_tool_draws(self):
        original = (folders.ICONS/'folder_image.svg').read_text()
        for name in folders.COLOURS:
            with self.subTest(name):
                text = (folders.ICONS/f'folder-{name}_image.svg').read_text()
                self.assertEqual(text, folders.painted(original, name))
                self.assertEqual(without_colours(text), without_colours(original))
        # The blue one is the plain folder: an alias, so that `folder` stays the original file.
        self.assertFalse((folders.ICONS/'folder-blue_image.svg').exists())
        self.assertEqual(ALIASES['folder-blue'], 'folder')

    def test_every_colour_the_file_manager_offers_exists_and_differs(self):
        self.assertLessEqual(set(KDE), {*folders.COLOURS, folders.ORIGINAL})
        colours = {name: main_colour(name) for name in (*folders.COLOURS, folders.ORIGINAL)}
        for first, a in colours.items():
            for second, b in colours.items():
                if first >= second:
                    continue
                turn = abs((a[2]-b[2]+180) % 360-180)
                apart = abs(a[0]-b[0]) > .1 or abs(a[1]-b[1]) > .05 or (turn > 20 and min(a[1], b[1]) > .05)
                self.assertTrue(apart, f'{first} and {second} look alike')

    def test_every_symbol_the_file_manager_offers_is_the_folder_with_its_own_shape(self):
        original = (folders.ICONS/'folder_image.svg').read_text()
        body = original.split('</defs>')[1].replace('</svg>', '').strip()
        drawn = {name: (folders.ICONS/f'folder-{name}_image.svg').read_text() for name in KDE_SYMBOLS}
        for name, text in drawn.items():
            with self.subTest(name):
                self.assertIn(body, text)
                if name in folders.SYMBOLS:
                    self.assertEqual(text, folders.marked(original, name))
                    self.assertEqual(text.count('id="symbol"'), 1)
        self.assertEqual(len({text.split(body)[1] for text in drawn.values()}), len(KDE_SYMBOLS))
        self.assertLessEqual(set(folders.SYMBOLS), set(KDE_SYMBOLS))

    def test_the_colours_survive_a_round_trip(self):
        for value in ((.2, .4, .9), (1, 1, 1), (.05, .05, .05), (.9, .7, .1)):
            for before, after in zip(value, folders.from_oklch(*folders.oklch(*value))):
                self.assertAlmostEqual(before, after, places=3)


if __name__ == '__main__':
    unittest.main()
