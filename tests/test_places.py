"""Sidebar glyphs stay distinct from colored folders and preserve user data."""
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]/'tools'
sys.path.insert(0, str(TOOLS))
from nirvana_places import apply_places


class PlacesTests(unittest.TestCase):
    @patch('nirvana_places.glyph_png', side_effect=lambda mode, symbol, size: f'{mode} {symbol} {size}'.encode())
    def test_small_device_pngs_keep_large_colored_artwork(self, glyph):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root/'Nirvana-Fallback/devices/16/drive-harddisk-symbolic.svg'
            source.parent.mkdir(parents=True)
            source.write_bytes(b'<svg xmlns="http://www.w3.org/2000/svg"><path fill="black" d="M1 1h8v8z"/></svg>')
            original = root/'Nirvana/devices/48/drive-harddisk.png'
            original.parent.mkdir(parents=True)
            original.write_bytes(b'original colored drive')
            for mode in ('Light', 'Dark'):
                theme = root/('Nirvana-'+mode)
                theme.mkdir()
                (theme/'index.theme').write_text('[Icon Theme]\nName='+theme.name+'\nDirectories=\n')
            apply_places(root)
            for mode in ('Light', 'Dark'):
                theme = root/('Nirvana-'+mode)
                for size in (16, 22, 24):
                    self.assertEqual((theme/'devices'/str(size)/'drive-harddisk.png').read_bytes(),
                                     f'{mode} drive-harddisk-symbolic {size}'.encode())
                self.assertEqual((theme/'devices/48/drive-harddisk.png').resolve(), original)
                self.assertIn('[devices/22]', (theme/'index.theme').read_text())
            self.assertEqual(original.read_bytes(), b'original colored drive')

    def test_original_symbolic_shapes_and_colored_folder_names_are_separate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            original = root/'Nirvana-Fallback/places/16/user-home-symbolic.svg'
            original.parent.mkdir(parents=True)
            data = b'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><defs><style>
                .ColorScheme-Text { color:rgba(0,0,0,0.7); }</style></defs>
                <path class="ColorScheme-Text" fill="currentColor" d="M1 1h9v9H1z"/></svg>'''
            original.write_bytes(data)
            for variant in ('Nirvana-Light', 'Nirvana-Dark'):
                theme = root/variant
                theme.mkdir()
                (theme/'index.theme').write_text('[Icon Theme]\nName='+variant+'\nDirectories=\n')
                folder = theme/'places/48/user-home.png'
                folder.parent.mkdir(parents=True)
                folder.write_bytes(b'colored artwork')
            self.assertEqual(apply_places(root), 2)
            self.assertEqual(original.read_bytes(), data)
            for variant, ink in [('Nirvana-Light', '#232629'), ('Nirvana-Dark', '#e8edf5')]:
                theme = root/variant
                self.assertIn(ink, (theme/'places/scalable/user-home-symbolic.svg').read_text())
                self.assertIn('Type=Scalable', (theme/'index.theme').read_text())
                self.assertEqual((theme/'places/48/user-home.png').read_bytes(), b'colored artwork')
