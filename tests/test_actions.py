"""The rounded action icons: well-formed, palette-driven, complete for Dolphin, and listed first."""
import configparser
from pathlib import Path
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

TOOLS = Path(__file__).resolve().parents[1]/'tools'
sys.path.insert(0, str(TOOLS))
import nirvana_actions as actions

# Icon names Dolphin's global menu exports for its action items (dbusmenu "icon-name").
DOLPHIN = {
    'application-exit', 'bookmark-new', 'bookmark-new-list', 'bookmarks', 'character-set', 'compass', 'configure',
    'configure-shortcuts', 'configure-toolbars', 'dialog-scripts', 'document-open-folder', 'document-properties',
    'documentinfo', 'edit-clear-history', 'edit-copy', 'edit-cut', 'edit-delete', 'edit-duplicate', 'edit-find',
    'edit-paste', 'edit-redo', 'edit-rename', 'edit-select-all', 'edit-select-invert', 'edit-select-text', 'edit-undo',
    'go-home', 'go-next', 'go-previous', 'go-up', 'help-contents', 'help-contextual', 'help-donate-eur', 'list-add',
    'object-unlocked', 'process-stop', 'quickwizard', 'search', 'show-menu', 'swap-panels', 'system-run', 'tab-close',
    'tab-new', 'tools-report-bug', 'trash-empty', 'view-choose', 'view-file-columns', 'view-filter', 'view-group',
    'view-hidden', 'view-list-details', 'view-list-icons', 'view-list-tree', 'view-preview', 'view-refresh',
    'view-restore', 'view-sidetree', 'view-sort', 'view-split-left-right', 'view-visible', 'window-new',
}
NS = '{http://www.w3.org/2000/svg}'


class ActionIconTests(unittest.TestCase):
    def test_every_icon_dolphin_asks_for_is_drawn(self):
        self.assertEqual(DOLPHIN - set(actions.ICONS), set())

    def test_documents_are_square_vectors_driven_by_palette_classes(self):
        for mode in ('Light', 'Dark'):
            for name in actions.ICONS:
                root = ET.fromstring(actions.svg(name, mode))
                self.assertEqual(root.get('viewBox'), '0 0 24 24', name)
                shapes = [e for e in root if e.tag == NS+'path']
                self.assertTrue(shapes, name)
                for shape in shapes:
                    self.assertIn(shape.get('class'), ('ColorScheme-Text', 'ColorScheme-NegativeText'), name)
                    self.assertEqual(shape.get('fill') == 'currentColor' or shape.get('stroke') == 'currentColor', True, name)
                    self.assertTrue(shape.get('d'), name)

    def test_the_colour_comes_only_from_the_palette_rule(self):
        for mode in ('Light', 'Dark'):
            text = actions.svg('edit-delete', mode)
            self.assertIn(actions.INK[mode], text)
            self.assertIn(actions.NEGATIVE[mode], text)
            # No other colour literal: the shapes say currentColor.
            self.assertEqual(text.count('#'), 2)
        self.assertNotEqual(actions.svg('edit-copy', 'Light'), actions.svg('edit-copy', 'Dark'))

    def test_destructive_actions_use_the_negative_colour_and_the_rest_do_not(self):
        negative = {n for n in actions.ICONS if any(p in ('n', 'nf') for p, _ in actions.ICONS[n])}
        # Drawn in red: leaving, deleting, stopping, closing, recording, failing, hanging up and "none";
        # the names that merely share one of those drawings (system-log-out, mail-deleted...) follow it.
        own = negative - set(actions.ALIASES)
        self.assertEqual(own, {'application-exit', 'edit-delete', 'process-stop', 'tab-close', 'media-record',
                               'dialog-error', 'call-stop', 'node-delete', 'layer-delete', 'paint-none',
                               'edit-table-delete-row', 'edit-table-delete-column', 'kdenlive-hide-video'})

    def test_every_alias_resolves_and_the_families_are_covered(self):
        self.assertEqual({a for a in actions.ALIASES if a not in actions.ICONS}, set())
        for name in ('go-down', 'document-new', 'edit-clear', 'media-playback-start', 'format-text-bold', 'zoom-in',
                     'mail-send', 'window-close', 'help-about', 'insert-table', 'system-lock-screen', 'dialog-warning',
                     'object-group', 'view-fullscreen', 'align-vertical-top', 'path-union', 'node-add',
                     'kdenlive-add-clip', 'layer-new', 'transform-scale', 'format-border-set-all'):
            self.assertIn(name, actions.ICONS)
        self.assertGreater(len(actions.ICONS), 700)

    def test_install_lists_the_scalable_directory_first_and_is_repeatable(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for mode in ('Light', 'Dark'):
                theme = root/('Nirvana-'+mode)
                theme.mkdir()
                (theme/'index.theme').write_text('[Icon Theme]\nName=Nirvana-'+mode+'\nDirectories=actions/16,apps/48\n\n'
                                                 '[actions/16]\nSize=16\nType=Fixed\nContext=Actions\n')
            self.assertEqual(actions.apply_actions(root), 2*len(actions.ICONS))
            self.assertEqual(actions.apply_actions(root), 2*len(actions.ICONS))
            for mode in ('Light', 'Dark'):
                theme = root/('Nirvana-'+mode)
                index = configparser.ConfigParser(interpolation=None)
                index.optionxform = str
                index.read(theme/'index.theme')
                self.assertEqual(index['Icon Theme']['Directories'], 'actions/scalable,actions/16,apps/48')
                self.assertEqual(index['actions/scalable']['Type'], 'Scalable')
                self.assertEqual(index['actions/16']['Type'], 'Fixed')
                self.assertEqual((theme/'actions/scalable/edit-copy.svg').read_text(), actions.svg('edit-copy', mode))
            # Only the requested variant is touched.
            for path in (root/'Nirvana-Dark/actions').rglob('*.svg'):
                path.unlink()
            actions.apply_actions(root, modes=('Light',))
            self.assertFalse(list((root/'Nirvana-Dark/actions').rglob('*.svg')))

    def test_an_invalid_mode_is_rejected(self):
        with self.assertRaises(ValueError):
            actions.apply_actions('.', modes=('Sepia',))

    def test_the_committed_files_are_what_the_drawings_produce(self):
        # Run `python3 tools/nirvana_actions.py --export` after changing ICONS.
        for mode in actions.INK:
            folder = actions.PREBUILT/mode
            self.assertEqual({path.stem for path in folder.glob('*.svg')}, set(actions.ICONS), mode)
            for name in actions.ICONS:
                self.assertEqual((folder/(name+'.svg')).read_text(), actions.svg(name, mode), mode+'/'+name)

    def test_install_copies_the_committed_files_and_only_draws_without_them(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            theme = root/'themes/Nirvana-Dark'
            theme.mkdir(parents=True)
            (theme/'index.theme').write_text('[Icon Theme]\nName=Nirvana-Dark\nDirectories=apps/16\n')
            prebuilt = root/'prebuilt'
            (prebuilt/'Dark').mkdir(parents=True)
            (prebuilt/'Dark/edit-copy.svg').write_text('<svg>copied</svg>\n')
            actions.apply_actions(root/'themes', modes=('Dark',), prebuilt=prebuilt)
            installed = theme/'actions/scalable'
            self.assertEqual((installed/'edit-copy.svg').read_text(), '<svg>copied</svg>\n')
            self.assertEqual((installed/'tab-new.svg').read_text(), actions.svg('tab-new', 'Dark'))


if __name__ == '__main__':
    unittest.main()
