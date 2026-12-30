"""Both themes use the rounded interface, the Deepin sidebar and the original colored artwork."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
from nirvana_actions import svg
from nirvana_interface import apply_interface, discard_empty, entries, read_layout


class InterfaceTests(unittest.TestCase):
    def test_the_interface_precedes_legacy_ui_in_both_modes_preserving_artwork(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            def put(name, data):
                path = root/name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                return path
            symbol = b'<svg xmlns="http://www.w3.org/2000/svg"><path d="M1 1h3v3z"/></svg>'
            for name in ('edit-copy', 'go-jump-today', 'view-calendar-day'):
                put('Nirvana/apps/16/'+name+'.png', b'legacy UI raster')
                put('Nirvana-Dark/actions/16/'+name+'.svg', b'legacy UI SVG')
            light = put('Nirvana-Light/actions/16/edit-copy.svg', b'unchanged light')
            folder = put('Nirvana/places/48/folder-documents.png', b'colored folder')
            app = put('Nirvana/apps/48/dolphin.png', b'file manager artwork')
            glyph = put('Nirvana-Fallback/places/16/user-home-symbolic.svg', symbol)
            put('Nirvana-Dark/index.theme', b'[Icon Theme]\nInherits=Nirvana,Nirvana-Fallback\n')
            red = put('Nirvana/places/scalable/folder-red.svg', b'<svg xmlns="http://www.w3.org/2000/svg"/>')
            directories = {'actions/16': {'Size': '16', 'Type': 'Fixed', 'Context': 'Actions'}}
            layout = {'Nirvana-Interface': {'directories': directories, 'icons': {'actions/16': 'edit-copy go-jump-today view-calendar-day nobody-draws-this'}},
                      'Nirvana-Light': {'directories': directories, 'icons': {'actions/16': 'edit-copy'}}}
            for undrawn in (['Nirvana-Interface/actions/16/nobody-draws-this.svg'], []):
                report = apply_interface(root, layout)
                self.assertEqual(report['undrawn'], undrawn)
                dark = root/'Nirvana-Dark'
                index = (dark/'index.theme').read_text()
                self.assertIn('Inherits=Nirvana-Interface,hicolor', index)
                self.assertNotIn('Nirvana-Fallback', index)
                # The legacy fixed-size UI icons are gone; only the rounded scalable ones remain.
                self.assertFalse((dark/'actions/16').exists())
                self.assertTrue((dark/'actions/scalable/edit-copy.svg').is_file())
                self.assertFalse((dark/'actions/scalable/view-bank.svg').exists())
                for name in ('edit-copy', 'go-jump-today', 'view-calendar-day'):
                    self.assertFalse((dark/'apps/16'/(name+'.png')).exists())
                    self.assertEqual((root/'Nirvana-Interface/actions/16'/(name+'.svg')).read_text(), svg(name, 'Dark'))
                self.assertEqual((dark/'places/48/folder-documents.png').resolve(), folder)
                self.assertEqual((dark/'apps/48/dolphin.png').resolve(), app)
                # A coloured folder is itself at every size, not a small outline.
                for variant in ('Nirvana-Light', 'Nirvana-Dark'):
                    self.assertEqual((root/variant/'places/scalable/folder-red.svg').resolve(), red)
                    self.assertFalse((root/variant/'places/16/folder-red.svg').exists())
                self.assertIn('#e8edf5', (dark/'places/scalable/user-home-symbolic.svg').read_text())
                # The light overlay's fixed-size file of a redrawn name is the rounded drawing now: a directory
                # of exactly the size asked for would otherwise hide it (Dolphin's toolbar asks for 22 px).
                self.assertEqual(light.read_text(), svg('edit-copy', 'Light'))
                self.assertIn('Inherits=Nirvana-Interface,hicolor', (root/'Nirvana-Light/index.theme').read_text())
                self.assertIn('#232629', (root/'Nirvana-Light/places/scalable/user-home-symbolic.svg').read_text())
                self.assertEqual(glyph.read_bytes(), symbol)

    def test_the_layout_and_the_drawings_agree(self):
        layout = read_layout()
        for theme, part in layout.items():
            listed = entries(part)
            self.assertEqual(len(listed), len(set(listed)), theme)
            self.assertEqual({directory for directory, _ in listed} - set(part['directories']), set())
            for directory, name in listed:
                self.assertRegex(name, r'^[^/\s{}]+$')
        # Logos that are not ours to draw stay out, so that each program shows its own.
        applications = {name for directory, name in entries(layout['Nirvana-Interface']) if directory == 'apps/scalable'}
        self.assertEqual(applications & {'spotify', 'discord', 'com.discordapp.Discord', 'Zoom', 'mpv', 'firefox-symbolic'}, set())

    def test_a_file_that_nothing_fills_in_is_removed(self):
        with tempfile.TemporaryDirectory() as temporary:
            theme = Path(temporary)
            (theme/'apps/scalable').mkdir(parents=True)
            (theme/'apps/scalable/drawn.svg').write_text('<svg/>')
            (theme/'apps/scalable/missing.svg').touch()
            (theme/'apps/scalable/alias.svg').symlink_to('drawn.svg')
            self.assertEqual(discard_empty(theme), ['apps/scalable/missing.svg'])
            self.assertEqual(sorted(p.name for p in (theme/'apps/scalable').iterdir()), ['alias.svg', 'drawn.svg'])

