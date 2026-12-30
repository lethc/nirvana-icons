"""Both themes use Sevi UI, Deepin sidebar and original colored artwork."""
from pathlib import Path
import sys
import tempfile
import tarfile
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
from nirvana_actions import svg
from nirvana_interface import apply_interface, prepare_interface, repair_svg


class InterfaceTests(unittest.TestCase):
    def test_sevi_precedes_legacy_ui_in_both_modes_preserving_artwork(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            def put(name, data):
                path = root/name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                return path
            sevi = b'<svg xmlns="http://www.w3.org/2000/svg"><path d="M1 1h3v3z"/></svg>'
            for name in ('edit-copy', 'go-jump-today', 'view-calendar-day'):
                put('Nirvana-Interface/actions/16/'+name+'.svg', sevi)
                put('Nirvana/apps/16/'+name+'.png', b'legacy UI raster')
                put('Nirvana-Dark/actions/16/'+name+'.svg', b'legacy UI SVG')
            put('Nirvana-Interface/index.theme', b'[Icon Theme]\nName=Nirvana-Interface\n')
            light = put('Nirvana-Light/actions/16/edit-copy.svg', b'unchanged light')
            folder = put('Nirvana/places/48/folder-documents.png', b'colored folder')
            app = put('Nirvana/apps/48/dolphin.png', b'file manager artwork')
            glyph = put('Nirvana-Fallback/places/16/user-home-symbolic.svg', sevi)
            put('Nirvana-Dark/index.theme', b'[Icon Theme]\nInherits=Nirvana,Nirvana-Fallback\n')
            light_source = root/'light-source'
            (light_source/'actions/16').mkdir(parents=True)
            light_sevi = sevi.replace(b'<path ', b'<path fill="#222222" ')
            (light_source/'actions/16/edit-copy.svg').write_bytes(light_sevi)
            red = put('Nirvana/places/scalable/folder-red.svg', b'<svg xmlns="http://www.w3.org/2000/svg"/>')
            (light_source/'places/16').mkdir(parents=True)
            (light_source/'places/16/folder-red.svg').write_bytes(light_sevi)
            (light_source/'index.theme').write_text('[Icon Theme]\nName=Sevi\n[actions/16]\nSize=16\nType=Fixed\nContext=Actions\n')
            archive = root/'light.tar'
            with tarfile.open(archive, 'w') as package:
                for path in light_source.iterdir():
                    package.add(path, arcname=path.name)
            for _ in range(2):
                apply_interface(root, light_archive=archive)
                dark = root/'Nirvana-Dark'
                index = (dark/'index.theme').read_text()
                self.assertIn('Inherits=Nirvana-Interface,hicolor', index)
                self.assertNotIn('Nirvana-Fallback', index)
                # The legacy fixed-size UI icons are gone; only the rounded scalable ones remain.
                self.assertFalse((dark/'actions/16').exists())
                self.assertTrue((dark/'actions/scalable/edit-copy.svg').is_file())
                self.assertFalse((dark/'actions/scalable/view-bank.svg').exists())  # an app-specific icon: still Sevi's
                for name in ('edit-copy', 'go-jump-today', 'view-calendar-day'):
                    self.assertFalse((dark/'apps/16'/(name+'.png')).exists())
                    self.assertEqual((root/'Nirvana-Interface/actions/16'/(name+'.svg')).read_bytes(), sevi)
                self.assertEqual((dark/'places/48/folder-documents.png').resolve(), folder)
                self.assertEqual((dark/'apps/48/dolphin.png').resolve(), app)
                # A coloured folder is itself at every size, not Sevi's small outline.
                for variant in ('Nirvana-Light', 'Nirvana-Dark'):
                    self.assertEqual((root/variant/'places/scalable/folder-red.svg').resolve(), red)
                    self.assertFalse((root/variant/'places/16/folder-red.svg').exists())
                self.assertIn('#e8edf5', (dark/'places/scalable/user-home-symbolic.svg').read_text())
                # The light overlay's fixed-size file of a redrawn name is the rounded drawing now: a directory
                # of exactly the size asked for would otherwise hide it (Dolphin's toolbar asks for 22 px).
                self.assertEqual(light.read_text(), svg('edit-copy', 'Light'))
                self.assertEqual((light_source/'actions/16/edit-copy.svg').read_bytes(), light_sevi)
                self.assertIn('Inherits=Nirvana-Interface,hicolor', (root/'Nirvana-Light/index.theme').read_text())
                self.assertIn('#232629', (root/'Nirvana-Light/places/scalable/user-home-symbolic.svg').read_text())
                self.assertEqual(glyph.read_bytes(), sevi)

    def test_undeclared_namespaces_are_added_and_valid_files_stay_the_same(self):
        valid = b'<svg xmlns="http://www.w3.org/2000/svg"><path d="M1 1h3v3z"/></svg>'
        self.assertEqual(repair_svg(valid), valid)
        for broken in (b'<svg width="16"><path d="M1 1h3v3z"/></svg>',
                       b'<svg xmlns="http://www.w3.org/2000/svg"><path sodipodi:nodetypes="ccc" d="M1 1h3v3z"/></svg>'):
            repaired = repair_svg(broken)
            self.assertEqual(ET.fromstring(repaired).tag, '{http://www.w3.org/2000/svg}svg')
            self.assertEqual(repair_svg(repaired), repaired)

    def test_every_bundled_sevi_svg_can_be_drawn(self):
        with tempfile.TemporaryDirectory() as temporary:
            interface = prepare_interface(Path(temporary).resolve())
            files = [p for p in interface.rglob('*.svg') if not p.is_symlink()]
            self.assertTrue(files)
            for path in files:
                self.assertEqual(ET.parse(path).getroot().tag, '{http://www.w3.org/2000/svg}svg', path)
        light = Path(__file__).resolve().parents[1]/'interface-icons/sevidde-light.tar.xz'
        with tarfile.open(light) as package:
            for member in package:
                if member.isfile() and member.name.endswith('.svg'):
                    data = repair_svg(package.extractfile(member).read())
                    self.assertEqual(ET.fromstring(data).tag, '{http://www.w3.org/2000/svg}svg', member.name)
