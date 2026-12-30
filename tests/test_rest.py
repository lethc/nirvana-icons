"""What fills in the rest of the layout: drawings by context, original artwork by name, and no dead files."""
from pathlib import Path
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

TOOLS = Path(__file__).resolve().parents[1]/'tools'
sys.path.insert(0, str(TOOLS))
import nirvana_actions as actions
import nirvana_applications as applications
import nirvana_colour as colour
import nirvana_originals as originals
import nirvana_programs as programs
import nirvana_rest as rest
import nirvana_status as status
import nirvana_symbols as symbols



class RestTests(unittest.TestCase):
    def test_a_tile_declares_a_large_size(self):
        # A dock can draw an SVG at the size it declares and stretch it: 24 px looked blurred.
        self.assertIn('viewBox="0 0 24 24" width="768" height="768"', colour.tile('orange', colour.PLUS))

    def test_a_name_has_one_drawing_only(self):
        self.assertEqual(set(programs.PROGRAMS) & (set(actions.ICONS) | set(status.STATUS) | set(symbols.SYMBOLS)), set())
        self.assertEqual(set(applications.LINKS) & set(rest.TILES), set())
        listed = [name for names in applications.ORIGINALS.values() for name in names.split()]
        self.assertEqual(len(listed), len(set(listed)))

    def test_symbolic_names_are_fills_for_gtk(self):
        for name in rest.LINES:
            if name.endswith('-symbolic'):
                self.assertNotIn('stroke="currentColor"', rest.line_svg(name, 'Dark'), name)

    def test_every_coloured_icon_is_a_valid_drawing(self):
        for name, text in {**colour.EMBLEMS, **colour.TILES, **colour.SPINNERS, **rest.TILES}.items():
            root = ET.fromstring(text)
            self.assertTrue(root.tag.endswith('svg'), name)
            self.assertNotIn('None', text, name)

    def test_the_working_spinner_is_a_film_of_square_frames(self):
        root = ET.fromstring(colour.SPINNERS['process-working'])
        width, height = int(root.get('width')), int(root.get('height'))
        self.assertEqual((width % 24, height % 24), (0, 0))
        self.assertEqual(width//24*(height//24), 32)

    def test_files_are_replaced_where_they_are(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            theme = root/'Nirvana-Interface'

            def put(path, text='<svg>old</svg>'):
                file = root/path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(text)
                return file
            sections = {'actions/22': 'Actions', 'apps/scalable': 'Applications', 'devices/16': 'Devices', 'devices/scalable': 'Devices',
                        'emblems/16': 'Emblems', 'mimes/48': 'MimeTypes', 'animations/22': 'Animations'}
            put('Nirvana-Interface/index.theme', '[Icon Theme]\nName=t\nDirectories='+','.join(sections)+'\n'
                + ''.join(f'[{section}]\nSize=22\nContext={context}\nType=Fixed\n' for section, context in sections.items()))
            terminal = put('Nirvana/apps/scalable/deepin-terminal.svg', 'terminal')
            pdf = put('Nirvana/mimetypes/scalable/application-pdf.svg', 'pdf')
            large = put('Nirvana/apps/256/deepin-screenshot.png', 'large')
            put('Nirvana/apps/16/deepin-screenshot.png', 'small')
            for path in ('actions/22/view-bank', 'apps/scalable/xterm', 'apps/scalable/accessories-screenshot', 'apps/scalable/spotify', 'devices/16/battery',
                         'devices/scalable/battery', 'emblems/16/emblem-new', 'mimes/48/pdf', 'actions/64/view-bank'):
                put('Nirvana-Interface/'+path+'.svg')
            put('Nirvana-Interface/animations/22/process-working.png')
            for _ in range(2):
                rest.apply_rest(root, modes=('Dark',))
                self.assertEqual((theme/'actions/22/view-bank.svg').read_text(), rest.line_svg('view-bank', 'Dark'))
                self.assertEqual((theme/'apps/scalable/xterm.svg').resolve(), terminal.resolve())
                self.assertEqual((theme/'apps/scalable/accessories-screenshot.png').resolve(), large.resolve())
                self.assertFalse((theme/'apps/scalable/accessories-screenshot.svg').exists())
                self.assertEqual((theme/'mimes/48/pdf.svg').resolve(), pdf.resolve())
                # The same name keeps one colour when small and its tile when large.
                self.assertEqual((theme/'devices/16/battery.svg').read_text(), rest.line_svg('battery', 'Dark'))
                self.assertEqual((theme/'devices/scalable/battery.svg').read_text(), colour.TILES['battery'])
                self.assertEqual((theme/'emblems/16/emblem-new.svg').read_text(), colour.EMBLEMS['emblem-new'])
                self.assertEqual((theme/'animations/22/process-working.svg').read_text(), colour.SPINNERS['process-working'])
                self.assertFalse((theme/'animations/22/process-working.png').exists())
                # A logo is not redrawn, and a directory that the index does not list goes.
                self.assertEqual((theme/'apps/scalable/spotify.svg').read_text(), '<svg>old</svg>')
                self.assertFalse((theme/'actions/64').exists())
            self.assertEqual((terminal.read_text(), pdf.read_text()), ('terminal', 'pdf'))


if __name__ == '__main__':
    unittest.main()
