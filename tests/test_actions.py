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
import nirvana_actions_daily as daily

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
# The everyday names the first four sets left with the Sevi artwork (the split buttons, tags, archives, users,
# preferences, places folders, a few system and window actions, and the symbolic arrows GTK asks for).
DAILY = {
    'view-left-close', 'view-right-close', 'view-presentation', 'view-split-effect', 'view-unsplit-effect',
    'tag', 'tag-addressbook', 'tag-assigned', 'tag-delete', 'tag-edit', 'tag-events', 'tag-folder', 'tag-new',
    'tag-people', 'tag-places', 'tag-properties', 'tag-recents', 'tag-reset',
    'archive', 'archive-extract', 'archive-insert', 'archive-insert-directory', 'archive-remove',
    'user', 'user-group-delete', 'user-group-new', 'user-group-properties', 'user-identity', 'user-others', 'user-properties',
    'preferences-activities', 'preferences-desktop-user-password', 'preferences-other', 'preferences-system',
    'preferences-system-session-services', 'folder-open-recent', 'folder-saved-search', 'folder-stash', 'folder-tag',
    'system-save-session', 'system-switch-user', 'system-upgrade', 'network-connect', 'network-disconnect',
    'window-shade', 'window-unshade',
    'go-down-symbolic', 'go-home-symbolic', 'go-left-symbolic', 'go-next-symbolic', 'go-previous-symbolic',
    'go-right-symbolic', 'go-up-symbolic',
}
NS = '{http://www.w3.org/2000/svg}'


class ActionIconTests(unittest.TestCase):
    def test_every_icon_dolphin_asks_for_is_drawn(self):
        self.assertEqual(DOLPHIN - set(actions.ICONS), set())

    def test_every_everyday_icon_is_drawn_and_none_of_them_is_the_old_sevi_one(self):
        self.assertEqual(DAILY - set(actions.ICONS), set())
        self.assertEqual(DAILY - (set(daily.MORE) | set(daily.ALIASES)), set())

    def test_symbolic_icons_are_filled_shapes_because_gtk_only_recolours_fills(self):
        symbolic = {name for name in actions.ICONS if name.endswith('-symbolic')}
        self.assertTrue({'go-up-symbolic', 'go-home-symbolic', 'dialog-warning-symbolic'} <= symbolic)
        for name in symbolic:
            self.assertEqual({paint for paint, _ in actions.ICONS[name]}, {'d'}, name)
            self.assertNotIn('stroke="currentColor"', actions.svg(name, 'Light'), name)

    def test_the_outline_helper_runs_every_capsule_the_same_way_round(self):
        # One orientation everywhere is what makes the non-zero fill rule paint the union of the capsules.
        signs = set()
        for start, end in (((2, 2), (9, 2)), ((2, 2), (2, 9)), ((9, 2), (2, 2)), ((2, 9), (2, 2)), ((2, 2), (8, 8)), ((8, 8), (2, 2))):
            path = daily.outline([[start, end]], 2)
            self.assertEqual(path.count('A1 1 0 0 0'), 2, path)
            corners = [tuple(float(v) for v in pair.split()) for pair in
                       path.replace('M', ' ').replace('L', '|').replace('A', '|').split('z')[0].split('|') if pair.strip() and len(pair.split()) == 2]
            a, b, c = corners[0], corners[1], corners[2]
            sign = (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])
            self.assertNotEqual(sign, 0, path)
            signs.add(sign > 0)
        self.assertEqual(len(signs), 1)

    def test_rounded_polygons_close_and_stay_inside_their_corners(self):
        path = daily.rounded_polygon([(4, 4), (20, 4), (20, 20), (4, 20)], 2)
        self.assertTrue(path.startswith('M') and path.endswith('z'))
        self.assertEqual(path.count('Q'), 4)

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
                               'edit-table-delete-row', 'edit-table-delete-column', 'kdenlive-hide-video',
                               'view-left-close', 'view-right-close', 'tag-delete', 'archive-remove', 'network-disconnect'})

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

    def test_a_fixed_size_sevi_file_never_hides_a_rounded_icon(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for mode in ('Light', 'Dark'):
                theme = root/('Nirvana-'+mode)
                (theme/'actions/22').mkdir(parents=True)
                (theme/'apps/22').mkdir(parents=True)
                (theme/'index.theme').write_text('[Icon Theme]\nName=Nirvana-'+mode+'\nDirectories=actions/22,apps/22\n\n'
                                                 '[actions/22]\nSize=22\nType=Fixed\nContext=Actions\n\n'
                                                 '[apps/22]\nSize=22\nType=Fixed\nContext=Applications\n')
                (theme/'actions/22/edit-copy.svg').write_text('<svg>sevi</svg>')
                (theme/'actions/22/not-drawn-here.svg').write_text('<svg>sevi</svg>')
                (theme/'apps/22/edit-copy.svg').write_text('<svg>an application</svg>')
            actions.apply_actions(root)
            for mode in ('Light', 'Dark'):
                theme = root/('Nirvana-'+mode)
                # The drawn name takes the rounded drawing at the fixed size too; nothing else is touched.
                self.assertEqual((theme/'actions/22/edit-copy.svg').read_text(), actions.svg('edit-copy', mode))
                self.assertEqual((theme/'actions/22/not-drawn-here.svg').read_text(), '<svg>sevi</svg>')
                self.assertEqual((theme/'apps/22/edit-copy.svg').read_text(), '<svg>an application</svg>')
                # A name with no file at that size does not get a new one.
                self.assertFalse((theme/'actions/22/tab-new.svg').exists())

    def test_the_icon_cache_of_each_installed_variant_is_rebuilt(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for mode in ('Light', 'Dark'):
                (root/('Nirvana-'+mode)).mkdir()
            (root/'Nirvana-Dark/icon-theme.cache').write_bytes(b'old')
            calls = []

            def run(command, **options):
                calls.append(command)

                class Result:
                    returncode = 0
                return Result()

            with patch.object(actions.shutil, 'which', return_value='/usr/bin/gtk-update-icon-cache'), \
                    patch.object(actions.subprocess, 'run', side_effect=run):
                self.assertEqual(actions.refresh_caches(root), [])
            # Only the variant that has a cache needs one.
            self.assertEqual(calls, [['/usr/bin/gtk-update-icon-cache', '-f', '-t', str(root/'Nirvana-Dark')]])
            with patch.object(actions.shutil, 'which', return_value=None), patch.object(actions.subprocess, 'run') as unused:
                self.assertEqual(actions.refresh_caches(root), [])
                unused.assert_not_called()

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
