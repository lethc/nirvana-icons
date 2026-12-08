"""The original Bloom cursors are built as a cursor theme of their own, alias links included."""
from pathlib import Path
import os
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_vectors import BuildFixture


class CursorBuildTests(BuildFixture, unittest.TestCase):
    cursors = True

    def source(self, root):
        super().source(root)
        if self.cursors:
            folder = root/'cursor-icons/bloom/cursors'
            folder.mkdir(parents=True)
            (root/'cursor-icons/bloom/index.theme').write_text('[Icon Theme]\nName=Bloom\n')
            (folder/'left_ptr').write_bytes(b'Xcur')
            os.symlink('left_ptr', folder/'default')
            (root/'licenses/base').mkdir()
            (root/'licenses/base/deepin-icon-theme.copyright').write_text('Deepin notice')
        return root

    def test_bloom_is_copied_with_relative_links_and_its_notice(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = self.build(root)
            bloom = root/'out/Bloom'
            self.assertEqual(report['cursor_themes'], ['Bloom'])
            self.assertEqual((bloom/'cursors/left_ptr').read_bytes(), b'Xcur')
            self.assertEqual(os.readlink(bloom/'cursors/default'), 'left_ptr')
            self.assertIn('Name=Bloom', (bloom/'index.theme').read_text())
            self.assertEqual((bloom/'COPYRIGHT').read_text(), 'Deepin notice')

    def test_a_source_tree_without_cursors_builds_without_bloom(self):
        self.cursors = False
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = self.build(root)
            self.assertEqual(report['cursor_themes'], [])
            self.assertFalse((root/'out/Bloom').exists())


if __name__ == '__main__':
    unittest.main()
