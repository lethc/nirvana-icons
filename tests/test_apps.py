from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
from nirvana_apps import apply_app_aliases


class ApplicationAliasesTest(unittest.TestCase):
    def test_ticktick_resolves_to_original_in_both_modes(self):
        with tempfile.TemporaryDirectory() as temporary:
            data = Path(temporary)
            themes = data/'icons'
            original = themes/'Nirvana/apps/512/uos-com.tick-tick.png'
            original.parent.mkdir(parents=True)
            original.write_bytes(b'original artwork')
            for name in ('Nirvana', 'Nirvana-Light', 'Nirvana-Dark'):
                root = themes/name
                root.mkdir(exist_ok=True)
                (root/'index.theme').write_text(
                    '[Icon Theme]\nDirectories=apps/512\n'
                    '[apps/512]\nSize=512\nContext=Applications\n')
            # Regression: replacing a previously wrong alias must not write
            # through its symlink and damage another application's image.
            other = original.with_name('another-app.png')
            other.write_bytes(b'keep me')
            original.with_name('ticktick.png').symlink_to(other.name)
            self.assertEqual(apply_app_aliases(themes), 6)
            self.assertEqual(apply_app_aliases(themes), 6)
            self.assertEqual(other.read_bytes(), b'keep me')
            self.assertEqual(original.read_bytes(), b'original artwork')
            for name in ('ticktick', 'TickTick'):
                self.assertEqual(original.with_name(name+'.png').resolve(), original)

    def test_missing_artwork_does_not_create_broken_aliases(self):
        with tempfile.TemporaryDirectory() as temporary:
            themes = Path(temporary)
            self.assertEqual(apply_app_aliases(themes), 0)
            self.assertEqual(list(themes.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
