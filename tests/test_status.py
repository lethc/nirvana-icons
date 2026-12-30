"""The rounded status icons: complete families, recolourable by GTK, and put where the Sevi files were."""
from math import hypot
from pathlib import Path
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

TOOLS = Path(__file__).resolve().parents[1]/'tools'
sys.path.insert(0, str(TOOLS))
import nirvana_actions as actions
import nirvana_outline as outline
import nirvana_status as status

NS = '{http://www.w3.org/2000/svg}'


def theme(root, name, sections):
    """A small theme: {directory: (index entry, {icon: content})}."""
    folder = root/name
    folder.mkdir(parents=True)
    index = '[Icon Theme]\nName='+name+'\nDirectories='+','.join(sections)+'\n'
    for section, (entry, icons) in sections.items():
        index += '\n['+section+']\n'+entry+'\n'
        (folder/section).mkdir(parents=True)
        for icon, content in icons.items():
            (folder/section/(icon+'.svg')).write_text(content)
    (folder/'index.theme').write_text(index)
    return folder


class StatusIconTests(unittest.TestCase):
    def test_the_families_that_panels_ask_for_are_complete(self):
        wanted = {f'battery-level-{level}{end}-symbolic' for level in range(0, 100, 10) for end in ('', '-charging')}
        wanted |= {'battery-level-100-symbolic', 'battery-level-100-charged-symbolic'}
        wanted |= {f'battery-{level:03}{end}' for level in range(0, 101, 20) for end in ('', '-charging')}
        wanted |= {f'network-wireless-signal-{level}{end}-symbolic' for level in ('none', 'weak', 'ok', 'good', 'excellent')
                   for end in ('', '-secure')}
        wanted |= {f'audio-volume-{level}{end}' for level in ('muted', 'low', 'medium', 'high') for end in ('', '-symbolic')}
        wanted |= {f'microphone-sensitivity-{level}-symbolic' for level in ('muted', 'low', 'medium', 'high')}
        wanted |= {'bluetooth-active-symbolic', 'bluetooth-disabled-symbolic', 'network-wired-symbolic', 'network-vpn-symbolic',
                   'airplane-mode-symbolic', 'display-brightness-symbolic', 'night-light-symbolic', 'notification-symbolic',
                   'dialog-error-symbolic', 'dialog-information-symbolic', 'changes-prevent-symbolic', 'weather-clear-symbolic'}
        self.assertEqual(wanted - set(status.STATUS), set())

    def test_braces_spell_out_each_name_once(self):
        self.assertEqual(status.names('a-{b,c}{,-d} e'), ['a-b', 'a-b-d', 'a-c', 'a-c-d', 'e'])
        self.assertEqual(status.names('a{,-x,{-1,-2}-x}'), ['a', 'a-x', 'a-1-x', 'a-2-x'])
        self.assertFalse([name for name in status.STATUS if set(name) & set('{},')])

    def test_different_levels_have_different_drawings(self):
        for family in (['battery-level-%d-symbolic' % level for level in range(0, 101, 10)],
                       ['network-wireless-signal-%s' % level for level in ('none', 'weak', 'ok', 'good', 'excellent')],
                       ['audio-volume-%s' % level for level in ('muted', 'low', 'medium', 'high')]):
            self.assertEqual(len({status.svg(name, 'Light') for name in family}), len(family), family[0])

    def test_symbolic_icons_have_no_strokes_because_gtk_only_recolours_fills(self):
        for name in status.STATUS:
            text = status.svg(name, 'Light')
            if name.endswith('-symbolic'):
                self.assertNotIn('stroke="currentColor"', text, name)
                # GTK paints with its error colour what carries the class `error`, and only that.
                self.assertEqual(text.count('class="ColorScheme-NegativeText'), text.count('class="ColorScheme-NegativeText error"'), name)
            else:
                self.assertNotIn(' error"', text, name)

    def test_drawings_stay_inside_the_canvas(self):
        for shapes, names in status.DRAWINGS:
            for paint, path in shapes:
                half = float(actions.STROKE)/2 if paint in ('s', 'sf', 'n') else 0
                for piece in outline.segments(path):
                    points = piece[1:] if piece[0] == 'line' else [
                        outline.on_circle(piece[1], piece[2], piece[3]+(piece[4]-piece[3])*step/8) for step in range(9)]
                    for x, y in points:
                        self.assertTrue(0 <= x-half and x+half <= 24 and 0 <= y-half and y+half <= 24, (names[0], x, y))

    def test_documents_are_square_and_driven_by_the_palette(self):
        for mode in ('Light', 'Dark'):
            for name in status.STATUS:
                root = ET.fromstring(status.svg(name, mode))
                self.assertEqual(root.get('viewBox'), '0 0 24 24', name)
                for shape in root.iter(NS+'path'):
                    self.assertIn('currentColor', (shape.get('fill'), shape.get('stroke')), name)
                    self.assertTrue(shape.get('class').startswith('ColorScheme-'), name)

    def test_arcs_keep_their_ends_and_their_side(self):
        for path, centre, turn in (('M3 12a9 9 0 0 1 9-9', (12, 12), 90), ('M3 12a9 9 0 1 0 9-9', (12, 12), 270),
                                   ('M3 12a9 9 0 0 0 9-9', (3, 3), 90)):
            _, found, radius, first, last = outline.segments(path)[0]
            self.assertAlmostEqual(found[0], centre[0], 6, path)
            self.assertAlmostEqual(found[1], centre[1], 6, path)
            self.assertAlmostEqual((last-first)*180/3.141592653589793, turn, 4, path)
            ends = [outline.on_circle(found, radius, angle) for angle in (first, last)]
            for end in ((3, 12), (12, 3)):
                self.assertLess(min(hypot(end[0]-x, end[1]-y) for x, y in ends), 1e-6, path)
        # An ellipse becomes short lines that keep its ends and its width.
        pieces = outline.segments('M3 12a9 4 0 0 1 18 0')
        self.assertEqual({piece[0] for piece in pieces}, {'line'})
        self.assertAlmostEqual(pieces[0][1][0], 3)
        self.assertAlmostEqual(pieces[-1][2][0], 21)
        self.assertAlmostEqual(min(piece[1][1] for piece in pieces), 8, 6)
        with self.assertRaises(ValueError):
            outline.segments('M3 12a9 4 30 0 1 9-9')

    def test_dashes_and_mirrors_keep_the_shape(self):
        pieces = outline.dashed(outline.segments('M0 5H10'), 2, 3)
        self.assertEqual([(round(a[0], 6), round(b[0], 6)) for _, a, b in pieces], [(0, 2), (5, 7)])
        path = 'M4 5l3 2a3 3 0 0 1 3 3H12V15C13 15 14 16 14 18z'
        self.assertEqual([piece[0] for piece in outline.segments(outline.mirrored(path))], [piece[0] for piece in outline.segments(path)])
        for piece, seen in zip(outline.segments(path), outline.segments(outline.mirrored(path))):
            centre = piece[1]
            self.assertAlmostEqual(seen[1][0], 24-centre[0], 3)
            self.assertAlmostEqual(seen[1][1], centre[1], 3)

    def test_each_mode_goes_to_the_theme_that_holds_the_sevi_files(self):
        old = '<svg>sevi</svg>'
        icons = {'battery-full': old, 'not-drawn-here': old}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('Nirvana-Light', 'Nirvana-Dark', 'Nirvana-Interface'):
                theme(root, name, {
                    'status/22': ('Size=22\nType=Fixed\nContext=Status', icons),
                    'status@2x/22': ('Size=22\nScale=2\nType=Fixed\nContext=Status', icons),
                    'status/symbolic': ('Size=16\nMinSize=16\nMaxSize=512\nType=Scalable\nContext=Status', {'battery-full-symbolic': old}),
                    'actions/symbolic': ('Size=16\nMinSize=16\nMaxSize=512\nType=Scalable\nContext=Actions', {'starred-symbolic': old}),
                    'devices/scalable': ('Size=48\nMinSize=32\nMaxSize=512\nType=Scalable\nContext=Devices', {'network-wired': old}),
                    'apps/22': ('Size=22\nType=Fixed\nContext=Applications', {'blueman': old}),
                })
            # An alias of another icon must not drag that icon along.
            alias = root/'Nirvana-Interface/status/22/network-vpn.svg'
            alias.symlink_to('not-drawn-here.svg')
            # A name that only the dark artwork has.
            (root/'Nirvana-Interface/status/22/changes-prevent.svg').write_text(old)
            self.assertEqual(status.apply_status(root), 12)
            self.assertEqual(status.apply_status(root), 12)
            for name, mode in (('Nirvana-Light', 'Light'), ('Nirvana-Interface', 'Dark')):
                self.assertEqual((root/name/'status/22/changes-prevent.svg').read_text(), status.svg('changes-prevent', mode), name)
            for name, mode in (('Nirvana-Light', 'Light'), ('Nirvana-Interface', 'Dark')):
                for path in ('status/22/battery-full', 'status@2x/22/battery-full', 'status/symbolic/battery-full-symbolic',
                             'actions/symbolic/starred-symbolic'):
                    self.assertEqual((root/name/(path+'.svg')).read_text(), status.svg(path.split('/')[-1], mode), name+path)
                for path in ('status/22/not-drawn-here', 'devices/scalable/network-wired', 'apps/22/blueman'):
                    self.assertEqual((root/name/(path+'.svg')).read_text(), old, name+path)
                self.assertFalse((root/name/'status/22/battery-low.svg').exists())
            self.assertFalse(alias.is_symlink())
            self.assertEqual((root/'Nirvana-Dark/status/22/battery-full.svg').read_text(), old)
            with self.assertRaises(ValueError):
                status.apply_status(root, modes=('Sepia',))

    def test_the_committed_files_are_what_the_drawings_produce(self):
        # Run `python3 tools/nirvana_status.py --export` after changing a drawing.
        for mode in actions.INK:
            folder = status.PREBUILT/mode
            self.assertEqual({path.stem for path in folder.glob('*.svg')}, set(status.STATUS), mode)
            for name in status.STATUS:
                self.assertEqual((folder/(name+'.svg')).read_text(), status.svg(name, mode), mode+'/'+name)


if __name__ == '__main__':
    unittest.main()
