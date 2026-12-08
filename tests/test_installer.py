"""Local theme upgrades preserve unrelated themes and reject unsafe archives."""
from importlib.machinery import SourceFileLoader
import io
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

installer = SourceFileLoader('nirvana_installer', str(Path(__file__).resolve().parents[1]/'tools/install_theme.py')).load_module()


class NirvanaInstallerTests(unittest.TestCase):
    def archive(self, root):
        source = root/'source'
        for theme in installer.THEMES:
            path = source/theme
            path.mkdir(parents=True)
            (path/'index.theme').write_text('[Icon Theme]\nName='+theme+'\nDirectories=\n')
        apps = source/'Nirvana/apps/48'
        apps.mkdir(parents=True)
        (apps/'dde-file-manager.png').write_bytes(b'original file manager artwork')
        (apps/'dolphin.png').write_bytes(b'previous artwork')
        archive = root/'theme.tar.xz'
        with tarfile.open(archive, 'w:xz') as package:
            for theme in installer.THEMES:
                package.add(source/theme, arcname=theme)
        return archive

    @patch.object(installer.shutil, 'which', return_value=None)
    def test_install_update_preserves_other_themes(self, _):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = self.archive(root)
            destination = root/'icons'
            (destination/'Other').mkdir(parents=True)
            (destination/'Other/keep').write_text('unchanged')
            installer.install(archive, destination)
            installer.install(archive, destination)
            self.assertEqual((destination/'Other/keep').read_text(), 'unchanged')
            for theme in installer.THEMES:
                self.assertTrue((destination/theme/'.nirvana-package').is_file())
            apps = destination/'Nirvana/apps/48'
            for name in installer.FILE_MANAGER_ALIASES:
                self.assertEqual((apps/(name+'.png')).resolve(), apps/'dde-file-manager.png')

    @patch.object(installer.shutil, 'which', return_value=None)
    def test_install_builds_from_a_checkout(self, _):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            checkout = root/'checkout'
            checkout.mkdir()
            seen = []

            def build(sources, output):
                seen.append(sources)
                for theme in installer.THEMES:
                    (output/theme).mkdir(parents=True)
                    (output/theme/'index.theme').write_text('[Icon Theme]\nName='+theme+'\nDirectories=\n')
                (output/'Nirvana/apps/48').mkdir(parents=True)
                (output/'Nirvana/apps/48/dde-file-manager.png').write_bytes(b'art')
            with patch.object(installer, 'build_from', build):
                installer.install(None, root/'icons', source=checkout)
            self.assertEqual(seen, [checkout])
            for theme in installer.THEMES:
                self.assertTrue((root/'icons'/theme/'.nirvana-package').is_file())

    def test_unmanaged_directory_is_not_replaced(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = self.archive(root)
            destination = root/'icons'
            (destination/'Nirvana').mkdir(parents=True)
            with self.assertRaisesRegex(ValueError, 'unmanaged'):
                installer.install(archive, destination)
            self.assertFalse((destination/'Nirvana/index.theme').exists())

    def test_archive_cannot_write_outside_staging(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root/'unsafe.tar'
            with tarfile.open(archive, 'w') as package:
                entry = tarfile.TarInfo('../../outside')
                entry.size = 1
                package.addfile(entry, io.BytesIO(b'x'))
            with self.assertRaises(tarfile.FilterError):
                installer.install(archive, root/'icons')
            self.assertFalse((root/'outside').exists())
