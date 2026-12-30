"""Names of files, devices and places that an original Deepin icon answers.

Desktops and older programs call the same thing by many names: gnome-mime-application-pdf, viewpdf and pdf are
the PDF document. Each entry is the original, in the shared Nirvana theme, and the names that link to it.
"""
ORIGINALS = {
    'mimetypes/application-x-vnd.akonadi.calendar.event': 'plan stock_calendar',
    'mimetypes/application-mimearchive': 'package_editors',
    'mimetypes/application-7zip': '7zip',
    'places/user-desktop': 'desktop',
    'apps/dde-printer': 'document-print-preview '
        'cs-printer cups cups-launcher cupsprinter foomatic-gui-logo gnome-cups-manager gnome-dev-printer '
        'gtklp gtklpq kdeprint_printer kjobviewer kprinter kprinter4 ooo-printer ooo-printeradmin '
        'ooo-printeradmin3.0 openofficeorg-20-printeradmin openofficeorg-printer '
        'openofficeorg-printeradmin openofficeorg23-printeradmin openofficeorg3-printeradmin '
        'openofficeorg3.0-printeradmin preferences-desktop-printer printer printer-mdk printer1 printmgr '
        'stock_printers system-config-printer vap xfce-printer yast-printer yast_printer',
    'apps/deepin-devicemanager': 'cpu processor',
    'apps/deepin-scanner': 'scanner '
        'blueman-scanner',
    'apps/deepin-virtualkeyboard': 'input-keyboard '
        'blueman-keyboard gnome-dev-keyboard gnome-settings-keybindings key_bindings keyboard '
        'kxkb plugin-commands preferences-desktop-keyboard '
        'preferences-desktop-keyboard-khotkeys preferences-desktop-keyboard-shortcuts '
        'preferences-desktop-keyboard-shortcuts2 system-config-keyboard xfce4-keyboard',
    'devices/android-device': 'blueman-cellular blueman-smart-phone gnome-phone-manager '
        'multimedia-player-apple-ipod-touch multimedia-player-ipod-touch phone phone-motorola-droid '
        'smartphone stock_cell-phone',
    'devices/camera': 'blueman-camera camera-photo camera_unmount',
    'devices/computer': 'blueman-desktop display gnome-dev-computer system video-display',
    'devices/drive-harddisk': 'drive-harddisk-solidstate drive-harddisk-system gnome-dev-harddisk gnome-dev-harddisk-1394 '
        'gnome-dev-harddisk-usb gnome-fs-blockdev drive-multidisk',
    'devices/drive-optical': 'drive-cdrom gnome-dev-cdrom gnome-dev-dvd',
    'devices/drive-removable-media': 'device-notifier drive-removable-media-usb-pendrive gnome-dev-removable '
        'gnome-dev-removable-1394 gnome-dev-removable-usb media-flash-memory-stick '
        'media-removable removable-media unity-fallback-mount-helper usbpendrive_unmount',
    'devices/drive-removable-media-usb': 'device-harddisk-usb drive-removable-usb gnome-dev-flashdisk gnome-dev-flashkey '
        'gnome-dev-unknown-usb',
    'devices/media-cdr': 'cdwriter_unmount gnome-dev-disc-audio media-cdrom-audio media-optical-cd-r media-optical-cdr',
    'devices/media-dvd': 'dvd_unmount gnome-dev-dvd-alt media-dvdrw',
    'devices/media-flash': 'gnome-dev-media-sdmmc media-flash-sd-mmc media-memory-sd gnome-dev-media-cf media-flash-cf '
        'gnome-dev-media-ms media-flash-ms gnome-dev-media-sm media-flash-smart-media media-memory-sm',
    'devices/media-optical': 'cdrom_unmount gnome-cd gnome-dev-cdrom-audio gnome-dev-disc-cdr gnome-dev-disc-cdrom '
        'gnome-dev-disc-cdrw gnome-dev-disc-dvdr gnome-dev-disc-dvdr-plus gnome-dev-disc-dvdram '
        'gnome-dev-disc-dvdrom gnome-dev-disc-dvdrw gtk-cdrom media-cdrom media-optical-audio '
        'media-optical-blu-ray media-optical-cd media-optical-cd-video media-optical-data '
        'media-optical-dvd media-optical-dvd-ram media-optical-dvd-rom media-optical-dvd-rw '
        'media-optical-dvd-video media-optical-mixed-cd media-optical-recordable media-optical-video',
    'mimetypes/application-excel': 'application-vnd.ms-excel.addin.macroenabled.12 application-wps-office.xlt '
        'application-wps-office.xltx application-x-qtiplot document-excel '
        'gnome-mime-application-vnd.lotus-1-2-3 gnome-mime-application-vnd.ms-excel '
        'gnome-mime-application-vnd.openxmlformats-officedocument.spreadsheetml.sheet '
        'gnome-mime-application-vnd.stardivision.calc gnome-mime-application-vnd.sun.xml.calc '
        'gnome-mime-application-x-applix-spreadsheet gnome-mime-application-x-gnumeric '
        'gnome-mime-application-x-kspread office-spreadsheet '
        'pplication-vnd.openxmlformats-officedocument.spreadsheetml.sheet spreadsheet '
        'stock_new-spreadsheet text-spreadsheet',
    'mimetypes/application-gzip': 'gnome-mime-application-x-gzip',
    'mimetypes/application-java': 'gnome-mime-application-x-class-file gnome-mime-application-x-java '
        'gnome-mime-text-x-java',
    'mimetypes/application-javascript': 'gnome-mime-application-javascript gnome-mime-application-x-javascript '
        'gnome-mime-text-javascript gnome-mime-text-x-javascript text-javascript',
    'mimetypes/application-mspowerpoint': 'application-vnd.ms-powerpoint.addin.macroenabled.12 '
        'application-vnd.ms-powerpoint.presentation.macroEnabled.12 '
        'application-vnd.ms-powerpoint.slide.macroenabled.12 '
        'application-vnd.openxmlformats-officedocument.presentationml.template '
        'application-vnd.sun.xml.impress.png application-wps-office.pot '
        'application-wps-office.potx document-powerpoint '
        'gnome-mime-application-magicpoint gnome-mime-application-vnd.ms-powerpoint '
        'gnome-mime-application-vnd.oasis.opendocument.presentation-template '
        'gnome-mime-application-vnd.openxmlformats-officedocument.presentationml.presentation '
        'gnome-mime-application-vnd.stardivision.impress '
        'gnome-mime-application-vnd.sun.xml.impress '
        'gnome-mime-application-vnd.sun.xml.impress.template '
        'gnome-mime-application-x-kpresenter kpresenter_kpr stock_new-presentation '
        'x-office-presentation-rtl x-office-presentation-template-rtl',
    'mimetypes/application-pdf': 'application-x-bzpdf application-x-gzpdf application-x-lzpdf application-x-xzpdf '
        'gnome-mime-application-pdf pdf viewpdf',
    'mimetypes/application-postscript': 'application-x-bzip-compressed gnome-mime-application-x-archive '
        'gnome-mime-application-x-arj gnome-mime-application-x-bzip '
        'gnome-mime-application-x-bzip-compressed '
        'gnome-mime-application-x-bzip-compressed-tar gnome-mime-application-x-compress '
        'gnome-mime-application-x-cpio gnome-mime-application-x-cpio-compress '
        'gnome-mime-application-x-cpio-compressed gnome-mime-application-x-lha '
        'gnome-mime-application-x-lzop gnome-mime-application-x-stuffit '
        'gnome-mime-application-x-tarz viewdvi',
    'mimetypes/application-rtf': 'gnome-mime-application-rtf text-x-lyx',
    'mimetypes/application-vnd.flatpak.ref': 'application-vnd.xdgapp',
    'mimetypes/application-vnd.ms-cab-compressed': 'application-x-7z-arj gnome-mime-application-vnd.ms-cab-compressed',
    'mimetypes/application-vnd.oasis.opendocument.formula-template': 'libreoffice-formula',
    'mimetypes/application-vnd.oasis.opendocument.text-template': 'package_wordprocessing '
        'application-drawing application-rtf-rtl '
        'application-sxw '
        'application-vnd.oasis.opendocument.draw.template '
        'application-vnd.oasis.opendocument.drawing.template '
        'application-vnd.oasis.opendocument.text-rtl '
        'application-vnd.sun.xml.writer-global '
        'application-vnd.sun.xml.writer-rtl '
        'application-vnd.sun.xml.writer-template '
        'application-vnd.sun.xml.writer.png '
        'application-vnd.wordperfect-rtl '
        'application-wps-office.dot application-wps-office.wpt '
        'application-x-bzpostscript application-x-scribus '
        'application-x-sif document document-illustrator '
        'document-rtl document-word '
        'gnome-mime-application-msword '
        'gnome-mime-application-postscript '
        'gnome-mime-application-vnd.oasis.opendocument.text '
        'gnome-mime-application-vnd.openxmlformats-officedocument.wordprocessingml.document '
        'gnome-mime-application-vnd.scribus '
        'gnome-mime-application-vnd.stardivision.writer '
        'gnome-mime-application-vnd.sun.xml.draw.template '
        'gnome-mime-application-vnd.sun.xml.writer '
        'gnome-mime-application-wordperfect '
        'gnome-mime-application-x-abiword '
        'gnome-mime-application-x-applix-word '
        'gnome-mime-application-x-dvi '
        'gnome-mime-application-x-glade '
        'gnome-mime-application-x-gzpostscript '
        'gnome-mime-application-x-kword '
        'gnome-mime-application-x-scribus '
        'libreoffice-drawing-template '
        'libreoffice-master-document odf office-document '
        'office-document-rtl openofficeorg3-drawing '
        'stock_new-master-document stock_new-text '
        'text-richtext-rtl viewps vnd.ms-publisher '
        'vnd.oasis.opendocument.drawing wordprocessing '
        'wordprocessing-rtl x-office-document-rtl '
        'x-office-document-template-rtl '
        'gnome-mime-application-vnd.oasis.opendocument.text-template '
        'gnome-mime-application-vnd.sun.xml.writer.template '
        'libreoffice-oasis-text-template '
        'libreoffice-text-template',
    'mimetypes/application-vnd.rar': 'gnome-mime-application-x-rar',
    'mimetypes/application-x-ace': 'application-x-7z-ace gnome-mime-application-x-ace',
    'mimetypes/application-x-bittorrent': 'gnome-mime-application-x-bittorrent',
    'mimetypes/application-x-blender': 'application-clariscad application-x-model image-x-3ds model model-fcstd '
        'model-vnd.dwf model-vrml model-x.stl-binary model-x3d model-x3d+binary '
        'model-x3d+vrml model-x3d+xml x-world-x-3dmf',
    'mimetypes/application-x-bzip': 'application-x-bzip-compressed gnome-mime-application-x-archive '
        'gnome-mime-application-x-arj gnome-mime-application-x-bzip '
        'gnome-mime-application-x-bzip-compressed '
        'gnome-mime-application-x-bzip-compressed-tar gnome-mime-application-x-compress '
        'gnome-mime-application-x-cpio gnome-mime-application-x-cpio-compress '
        'gnome-mime-application-x-cpio-compressed gnome-mime-application-x-lha '
        'gnome-mime-application-x-lzop gnome-mime-application-x-stuffit '
        'gnome-mime-application-x-tarz viewdvi',
    'mimetypes/application-x-cd-image': 'application-x-bin application-x-brasero application-x-genesis-rom blank-cd',
    'mimetypes/application-x-designer': 'application-x-gtk-builder gnome-mime-application-x-designer',
    'mimetypes/application-x-desktop': 'binary exec gnome-fs-executable gnome-mime-application-x-executable '
        'playlist-automatic',
    'mimetypes/application-x-font-otf': 'font font_bitmap font_truetype font_type1 gnome-mime-application-x-font-afm '
        'gnome-mime-application-x-font-bdf gnome-mime-application-x-font-linux-psf '
        'gnome-mime-application-x-font-pcf gnome-mime-application-x-font-sunos-news '
        'gnome-mime-application-x-font-ttf gnome-mime-x-font-afm',
    'mimetypes/application-x-gettext-translation': 'text-vnd.qt.linguist',
    'mimetypes/application-x-gnome-theme-package': 'application-x-gnome-theme-package-rtl application-x-theme-rtl '
        'gnome-mime-application-x-desktop '
        'gnome-mime-application-x-gnome-app-info '
        'gnome-mime-application-x-gnome-theme-package gnome-mime-text-x-gtkrc',
    'mimetypes/application-x-ms-dos-executable': 'gnome-exe-thumbnailer-generic gnome-exe-thumbnailer-generic-x '
        'gnome-exe-thumbnailer-template '
        'gnome-mime-application-x-ms-dos-executable',
    'mimetypes/application-x-perl': 'gnome-mime-application-x-perl',
    'mimetypes/application-x-python-bytecode': 'gnome-mime-application-x-python-bytecode gnome-mime-text-x-python',
    'mimetypes/application-x-ruby': 'gnome-mime-application-x-ruby',
    'mimetypes/application-x-shellscript': 'application-x-kvs gnome-mime-application-x-shellscript gnome-mime-text-x-csh '
        'gnome-mime-text-x-install gnome-mime-text-x-makefile gnome-mime-text-x-sh '
        'gnome-mime-text-x-source gnome-mime-text-x-zsh shellscript stock_script '
        'stock_scripts text-x-generic.svapplication-x-awk',
    'mimetypes/application-x-sqlite3': 'application-database application-vnd.ms-database application-x-kexiproject-sqlite '
        'libreoffice-database openofficeorg3-database openofficeorg3-oasis-database',
    'mimetypes/application-x-srt': 'application-x-sami text-x-microdvd text-x-ssa',
    'mimetypes/application-x-tar': 'application-x-compress-tar folder_tar gnome-mime-application-x-compressed-tar '
        'gnome-mime-application-x-lzma-compressed-tar gnome-mime-application-x-tar',
    'mimetypes/application-x-yaml': 'application-toml',
    'mimetypes/application-x-zip': 'archive application-archive application-archive-blank application-archive-zip '
        'application-x-rdata emblem-package gnome-mime-application-x-7z-compressed '
        'gnome-mime-application-x-7zip gnome-mime-application-x-zip '
        'gnome-mime-application-x-zoo gnome-mime-application-zip tgz',
    'mimetypes/audio-mp3': 'audio-x-midi gnome-mime-audio',
    'mimetypes/extension': 'application-x-kva gedit-plugin libpeas-plugin openofficeorg3-extension',
    'mimetypes/gnome-unknown': 'application-mac-binhex40 none application-x-ole-storage application-x-shared-library-la '
        'application-x.object',
    'mimetypes/image-png': 'application-image-png gnome-mime-image-png',
    'mimetypes/image-x-generic': 'application-images gnome-mime-image-jpeg gnome-mime-image-x-killustrator '
        'image-vnd.zbrush.pcx image-x-ico image-x-icon image-x-pcx '
        'image-x-vnd.trolltech.qpicture',
    'mimetypes/package-x-generic': 'package gnome-package application-install gnome-mime-x-install',
    'mimetypes/text-css': 'gnome-mime-text-css text-x-css',
    'mimetypes/text-html': 'application-x-extension-html gnome-mime-application-vnd.oasis.opendocument.text-web '
        'gnome-mime-text-html libreoffice-web stock_new-html text-html_alt text-htmlh text-mht '
        'viewhtml www',
    'mimetypes/text-plain': 'application-text application-x-ardour application-x-lmms-project '
        'application-x-rosegarden-composition application-x-vnd.kde.alarm.archived '
        'application-x-wine-extension-ini ascii gnome-mime-text gnome-mime-text-plain mime-ascii misc '
        'text text-enriched-rtl text-rtl text-x text-x-generic-rtl text-x-kvc text-x-rsrc text2 txt '
        'txt2',
    'mimetypes/text-x-c': 'gnome-mime-text-x-c gnome-mime-text-x-csrc text-c',
    'mimetypes/text-x-changelog': 'gnome-mime-text-x-changelog',
    'mimetypes/text-x-chdr': 'gnome-mime-text-x-chdr',
    'mimetypes/text-x-cmake': 'text-x-meson',
    'mimetypes/text-x-copying': 'gnome-mime-text-x-copying',
    'mimetypes/text-x-haskell': 'text-x-scheme',
    'mimetypes/text-x-readme': 'gnome-mime-text-x-readme',
    'mimetypes/text-x-tex': 'gnome-mime-application-x-tex viewbib',
    'mimetypes/text-xml': 'application-vnd.kde.kxmlguirc application-x-xbel application-xml-dtd '
        'gnome-mime-application-xhtml+xml gnome-mime-application-xml html text-mathml text-vnd.wap.wml '
        'text-x-dtd text-x-opml',
    'mimetypes/video-mp4': 'application-x-mplayer2',
    'mimetypes/x-content-ebook-reader': 'audiobook',
    'mimetypes/x-media-podcast': 'podcast',
    'places/folder': 'gnome-fs-directory gtk-directory stock_folder folder-root folder-applications',
    'places/folder-cloud': 'folder-dropbox folder-gdrive folder-google-drive insync-folder folder-mega',
    'places/folder-development': 'folder-github folder-launchpad',
    'places/folder-documents': 'folder-text folder-txt folder_man folder_wordprocessing',
    'places/folder-downloads': 'folder-download',
    'places/folder-music': 'folder-sound library-music',
    'places/folder-pictures': 'folder-image folder-images folder-picture',
    'places/folder-remote': 'folder-network',
    'places/user-home': 'folder-home folder_home gnome-fs-home gnome-home',
}

LINKS = {name: original for original, names in ORIGINALS.items() for name in names.split()}
