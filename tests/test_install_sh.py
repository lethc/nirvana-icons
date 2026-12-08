"""install.sh installs, removes and refuses unsafe archives without touching other folders."""
from pathlib import Path
import io
import os
import shutil
import subprocess
import tarfile
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1]/'install.sh'
THEMES = ('Nirvana', 'Nirvana-Fallback', 'Nirvana-Interface', 'Nirvana-Light', 'Nirvana-Dark', 'Bloom')


def add_text(package, name, text):
    data = text.encode()
    info = tarfile.TarInfo(name)
    info.size = len(data)
    info.mode = 0o644
    package.addfile(info, io.BytesIO(data))


def add_link(package, name, target, kind=tarfile.SYMTYPE):
    info = tarfile.TarInfo(name)
    info.type = kind
    info.linkname = target
    package.addfile(info)


def make_archive(path, extra=None, themes=THEMES):
    with tarfile.open(path, 'w:xz') as package:
        for theme in themes:
            add_text(package, theme+'/index.theme', '[Icon Theme]\nName='+theme+'\n')
            add_text(package, theme+'/.nirvana-package', 'nirvana-icons test\n')
            add_text(package, theme+'/apps/icon.svg', '<svg/>')
        add_link(package, 'Nirvana-Light/apps/link.svg', '../../Nirvana/apps/icon.svg')
        if 'Bloom' in themes:
            add_text(package, 'Bloom/cursors/left_ptr', 'xcursor')
            add_link(package, 'Bloom/cursors/arrow', 'left_ptr')
        if extra:
            extra(package)
    return path


@unittest.skipUnless(shutil.which('bash') and shutil.which('tar'), 'needs bash and tar')
class InstallScriptTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.dest = self.root/'icons'

    def run_script(self, *args, ok=True):
        # Copied alone, so it cannot mistake this checkout for its own.
        script = self.root/'alone/install.sh'
        script.parent.mkdir(exist_ok=True)
        shutil.copy(SCRIPT, script)
        result = subprocess.run(['bash', str(script), *args], capture_output=True, text=True,
                                env={**os.environ, 'HOME': str(self.root)})
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        return result

    def archive(self, **kwargs):
        return make_archive(self.root/'nirvana-icons.tar.xz', **kwargs)

    def installed(self):
        return sorted(p.name for p in self.dest.iterdir()) if self.dest.is_dir() else []

    def test_all_installs_every_theme_and_leaves_no_staging_folder(self):
        self.run_script('-d', str(self.dest), '-a', str(self.archive()))
        self.assertEqual(self.installed(), sorted(THEMES))
        self.assertTrue((self.dest/'Nirvana-Light/apps/link.svg').is_symlink())

    def test_the_bloom_cursors_keep_their_alias_links(self):
        self.run_script('-d', str(self.dest), '-a', str(self.archive()))
        self.assertEqual((self.dest/'Bloom/cursors/left_ptr').read_text(), 'xcursor')
        self.assertEqual(os.readlink(self.dest/'Bloom/cursors/arrow'), 'left_ptr')

    def test_an_archive_without_the_cursors_is_refused(self):
        archive = self.archive(themes=[t for t in THEMES if t != 'Bloom'])
        result = self.run_script('-d', str(self.dest), '-a', str(archive), ok=False)
        self.assertIn('lacks Bloom', result.stderr)
        self.assertEqual(self.installed(), [])

    def test_light_and_dark_install_only_their_own_variant(self):
        self.run_script('-d', str(self.dest), '-t', 'light', '-a', str(self.archive()))
        self.assertEqual(self.installed(), ['Bloom', 'Nirvana', 'Nirvana-Fallback', 'Nirvana-Interface', 'Nirvana-Light'])
        self.run_script('-d', str(self.root/'dark'), '-t', 'dark', '-a', str(self.archive()))
        self.assertIn('Nirvana-Dark', sorted(p.name for p in (self.root/'dark').iterdir()))
        self.assertNotIn('Nirvana-Light', sorted(p.name for p in (self.root/'dark').iterdir()))

    def test_unknown_theme_is_rejected(self):
        self.assertIn('unknown theme', self.run_script('-t', 'blue', ok=False).stderr)

    def test_reinstall_replaces_managed_themes(self):
        archive = self.archive()
        self.run_script('-d', str(self.dest), '-a', str(archive))
        (self.dest/'Nirvana/stale.txt').write_text('old')
        self.run_script('-d', str(self.dest), '-a', str(archive))
        self.assertFalse((self.dest/'Nirvana/stale.txt').exists())
        self.assertEqual(self.installed(), sorted(THEMES))

    def test_unmanaged_theme_is_never_replaced(self):
        (self.dest/'Nirvana-Dark').mkdir(parents=True)
        (self.dest/'Nirvana-Dark/mine.txt').write_text('keep')
        result = self.run_script('-d', str(self.dest), '-a', str(self.archive()), ok=False)
        self.assertIn('not installed by this script', result.stderr)
        self.assertEqual((self.dest/'Nirvana-Dark/mine.txt').read_text(), 'keep')
        self.assertEqual(self.installed(), ['Nirvana-Dark'])

    def test_remove_deletes_only_managed_themes(self):
        self.run_script('-d', str(self.dest), '-a', str(self.archive()))
        (self.dest/'Other').mkdir()
        self.run_script('-d', str(self.dest), '-t', 'dark', '-r')
        self.assertNotIn('Nirvana-Dark', self.installed())
        self.assertIn('Nirvana-Light', self.installed())
        self.run_script('-d', str(self.dest), '-r')
        self.assertEqual(self.installed(), ['Other'])

    def test_remove_refuses_an_unmanaged_folder(self):
        (self.dest/'Nirvana-Light').mkdir(parents=True)
        result = self.run_script('-d', str(self.dest), '-t', 'light', '-r', ok=False)
        self.assertIn('not installed by this script', result.stderr)
        self.assertTrue((self.dest/'Nirvana-Light').is_dir())

    def test_checksum_mismatch_installs_nothing(self):
        archive = self.archive()
        Path(str(archive)+'.sha256').write_text('0'*64+'  nirvana-icons.tar.xz\n')
        self.assertIn('checksum', self.run_script('-d', str(self.dest), '-a', str(archive), ok=False).stderr)
        self.assertEqual(self.installed(), [])

    def test_matching_checksum_is_accepted(self):
        archive = self.archive()
        digest = subprocess.run(['sha256sum', str(archive)], capture_output=True, text=True).stdout.split()[0]
        Path(str(archive)+'.sha256').write_text(digest+'  nirvana-icons.tar.xz\n')
        self.run_script('-d', str(self.dest), '-a', str(archive))

    def refused(self, extra, message):
        result = self.run_script('-d', str(self.dest), '-a', str(self.archive(extra=extra)), ok=False)
        self.assertIn(message, result.stderr)
        self.assertEqual(self.installed(), [])

    def test_path_traversal_is_refused(self):
        self.refused(lambda p: add_text(p, 'Nirvana/../../evil', 'x'), 'unsafe path')

    def test_absolute_path_is_refused(self):
        self.refused(lambda p: add_text(p, '/tmp/nirvana-evil', 'x'), 'unsafe path')

    def test_unexpected_top_level_entry_is_refused(self):
        self.refused(lambda p: add_text(p, 'extra/file', 'x'), 'unexpected entry')

    def test_symlink_leaving_the_archive_is_refused(self):
        self.refused(lambda p: add_link(p, 'Nirvana/apps/out.svg', '../'*20+'etc/passwd'), 'leaves it')

    def test_broken_symlink_is_refused(self):
        self.refused(lambda p: add_link(p, 'Nirvana/apps/gone.svg', 'missing.svg'), 'broken symlink')

    def test_hard_link_is_refused(self):
        self.refused(lambda p: add_link(p, 'Nirvana/apps/hard.svg', 'Nirvana/apps/icon.svg', tarfile.LNKTYPE),
                     'special files or hard links')

    def test_archive_without_a_marker_is_refused(self):
        path = self.root/'plain.tar.xz'
        with tarfile.open(path, 'w:xz') as package:
            for theme in THEMES:
                add_text(package, theme+'/index.theme', 'x')
        self.assertIn('not marked', self.run_script('-d', str(self.dest), '-a', str(path), ok=False).stderr)

    def test_help_lists_the_options(self):
        text = self.run_script('-h').stdout
        for option in ('--dest', '--theme', '--remove', '--archive', '--url'):
            self.assertIn(option, text)


if __name__ == '__main__':
    unittest.main()
