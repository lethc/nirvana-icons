"""The rounded *-symbolic icons: what GTK asks for, recolourable, and put where the Sevi files were."""
from pathlib import Path
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1]/'tools'
sys.path.insert(0, str(TOOLS))
import nirvana_actions as actions
import nirvana_status as status
import nirvana_symbols as symbols
from nirvana_outline import segments
from test_status import theme

# Names that libgtk-4 and libadwaita look up by themselves, besides the ones of the status set.
TOOLKIT = {name+'-symbolic' for name in '''bookmark-new edit-clear edit-copy edit-cut edit-delete edit-find
    edit-paste edit-redo edit-select-all edit-undo emblem-synchronizing emoji-body emoji-food emoji-nature emoji-objects emoji-travel find-location folder
    folder-download list-add list-remove media-eject media-playback-pause media-playback-start network-server object-select
    open-menu pan-down pan-end pan-start pan-up value-decrease value-increase view-conceal view-grid view-list view-more view-reveal
    window-close window-maximize window-minimize window-restore'''.split()}


class SymbolTests(unittest.TestCase):
    def test_the_names_of_the_toolkit_are_drawn(self):
        self.assertEqual(TOOLKIT - set(symbols.SYMBOLS), set())

    def test_every_name_is_symbolic_and_belongs_to_one_set(self):
        self.assertFalse([name for name in symbols.SYMBOLS if not name.removesuffix('-rtl').endswith('-symbolic') or set(name) & set('{},')])
        self.assertEqual(set(symbols.SYMBOLS) & (set(status.STATUS) | set(actions.ICONS)), set())

    def test_the_original_deepin_places_are_left_alone(self):
        from nirvana_places import SYMBOLS as places
        self.assertEqual(set(symbols.SYMBOLS) & set(places), set())

    def test_symbols_are_fills_only(self):
        for name in symbols.SYMBOLS:
            text = symbols.svg(name, 'Dark')
            self.assertNotIn('stroke="currentColor"', text, name)
            self.assertNotIn('stroke-dasharray', text, name)

    def test_actions_keep_the_text_colour_because_a_button_can_be_red_already(self):
        coloured = {name for name in symbols.SYMBOLS if 'class="ColorScheme-NegativeText' in symbols.svg(name, 'Light')}
        self.assertEqual(coloured, {'image-red-eye-symbolic', 'folder-red-symbolic'})
        self.assertNotIn('class="ColorScheme-NegativeText', status.svg('dialog-error-symbolic', 'Light'))

    def test_right_to_left_names_are_the_mirror_image(self):
        for name, opposite in (('go-next', 'go-previous'), ('pan-end', 'pan-start'), ('pane-hide', 'pane-show')):
            boxes = [self.extent(symbols.SYMBOLS.get(n) or actions.ICONS[n]) for n in (name+'-symbolic-rtl', opposite+'-symbolic')]
            for seen, wanted in zip(*boxes):
                self.assertAlmostEqual(seen, wanted, 1, name)
        # A number stays readable.
        self.assertEqual(symbols.SYMBOLS['media-playlist-repeat-one-symbolic-rtl'], status.STATUS['media-playlist-repeat-one-symbolic'])

    @staticmethod
    def extent(shapes):
        xs = [x for _, path in shapes for piece in segments(path) if piece[0] == 'line' for x in (piece[1][0], piece[2][0])]
        return min(xs), max(xs), sum(xs)/len(xs)

    def test_every_copy_of_a_symbol_is_replaced_and_nothing_else(self):
        old = '<svg>sevi</svg>'
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('Nirvana-Light', 'Nirvana-Interface'):
                theme(root, name, {
                    'apps/symbolic': ('Size=16\nMinSize=16\nMaxSize=512\nType=Scalable\nContext=Applications',
                                      {'utilities-terminal-symbolic': old, 'firefox-symbolic': old}),
                    'apps/scalable': ('Size=48\nMinSize=16\nMaxSize=512\nType=Scalable\nContext=Applications',
                                      {'system-lock-screen-symbolic': old, 'utilities-terminal': old}),
                })
            self.assertEqual(symbols.apply_symbols(root), 4)
            for name, mode in (('Nirvana-Light', 'Light'), ('Nirvana-Interface', 'Dark')):
                for path in ('apps/symbolic/utilities-terminal-symbolic', 'apps/scalable/system-lock-screen-symbolic'):
                    self.assertEqual((root/name/(path+'.svg')).read_text(), symbols.svg(path.split('/')[-1], mode), path)
                for path in ('apps/symbolic/firefox-symbolic', 'apps/scalable/utilities-terminal'):
                    self.assertEqual((root/name/(path+'.svg')).read_text(), old, path)

    def test_the_committed_files_are_what_the_drawings_produce(self):
        # Run `python3 tools/nirvana_symbols.py --export` after changing a drawing.
        for mode in actions.INK:
            folder = symbols.PREBUILT/mode
            self.assertEqual({path.stem for path in folder.glob('*.svg')}, set(symbols.SYMBOLS), mode)
            for name in symbols.SYMBOLS:
                self.assertEqual((folder/(name+'.svg')).read_text(), symbols.svg(name, mode), mode+'/'+name)


if __name__ == '__main__':
    unittest.main()
