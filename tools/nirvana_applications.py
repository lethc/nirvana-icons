"""Application icons: an original Deepin one where it exists, else a tile of our own.

Desktops call the same thing by many names, and many programs do the same job: a calculator, a terminal, a
mail reader. ORIGINALS gives them the Deepin icon of that program or, when it has none, of that job. TILES are
the settings pages and jobs without a Deepin icon: a colour and one of the line drawings. SYMBOLS are the
one-colour icons of applications, which show what the application is for.

A brand without a Deepin icon is in none of the lists: its logo is not ours to redraw.
"""
ORIGINALS = {
    'krita': 'steam_icon_280680',
    'kdenlive': 'org.kde.kdenlive',
    'io.github.fsearch': 'search',
    'inkscape': 'inkscape-logo inkscape.viewer org.inkscape.Inkscape',
    'fontforge': 'org.fontforge.FontForge',
    'evince': 'org.gnome.Evince',
    'wps-office-wpsmain': 'com.wps.Office.wpsmain com.wps.Office2019.wpsmain wps-office2019-wpsmain',
    'wps-office-wppmain': 'com.wps.Office.wppmain com.wps.Office2019.wppmain wps-office2019-wppmain',
    'wps-office-etmain': 'com.wps.Office.etmain com.wps.Office2019.etmain wps-office2019-etmain',
    'dde-printer': 'printer cups cupsprinter',
    'deepin-clone': 'application-x-deepinclone-dim',
    '3depict': '3Depict',
    'accessories-character-map': 'autokey gnome-character-map gnome-characters indicator-keylock kcharselect '
        'org.gnome.CharacterMap org.gnome.Characters gucharmap',
    'Acetino2': 'acetinoiso acetoneiso',
    'app.ravenreader': 'appimagekit-raven-reader raven-reader',
    'atom': 'atom-beta io.atom.Atom',
    'audacity': 'org.audacityteam.Audacity',
    'baidunetdisk': 'apps.com.baidu.cloud deepin.com.baidu.pan',
    'calligrakrita': 'org.kde.krita org.krita.krita',
    'chromium': 'chromium-browser chromium-browser-privacy chromium-browser2 chromium-freeworld google-chromium '
        'org.chromium.Chromium',
    'claws-mail': 'org.claws_mail.Claws-Mail',
    'CMakeSetup': 'CMakeSetup32 cmake cmake-gui',
    'cn.com.winrar': 'deepinwine-winrar',
    'com.apps.abiword': 'abiword',
    'com.apps.Alien': 'alien-arena alienarena',
    'com.apps.almanah': 'almanah org.gnome.almanah',
    'com.apps.AntiMicroX': 'antimicro',
    'com.apps.AppImageLauncher': 'AppImageLauncher',
    'com.apps.artha': 'artha',
    'com.apps.Asunder': 'asunder ca.littlesvr.asunder',
    'com.apps.Audacity': 'audacity16 audacity32',
    'com.apps.Avidemux': 'avidemux',
    'com.apps.Billard-gl': '8-ball-pool billard-gl',
    'com.apps.bino': 'bino',
    'com.apps.birdfont': 'birdfont',
    'com.apps.Blender': 'Blender lutris_blender org.blender.Blender steam_icon_365670',
    'com.apps.Bygfoot': 'bygfoot',
    'com.apps.cellwriter': 'cellwriter',
    'com.apps.cherrytree': 'cherrytree com.giuspen.cherrytree',
    'com.apps.CodeLite': 'codelite',
    'com.apps.colorpicker': 'colorpicker com.github.ronnydo.colorpicker',
    'com.apps.CopyQ': 'edit-paste '
        'clipit-trayicon com.github.davidmhewitt.clipped csd-clipboard csd-cursor diodon evolution-tasks '
        'glipper glippy gpaste kali-reporting-tools-trans klipper org.kde.plasma.clipboard parcellite qlipper '
        'stock_tasks xclipboard xfce4-clipman-plugin',
    'com.apps.CrossOver': 'crossover cxmenu-cxoffice-0-crossover deepin-crossover cxmenu-cxoffice-0-cxrun',
    'com.apps.devhelp': 'org.gnome.Devhelp',
    'com.apps.dia': 'dia',
    'com.apps.doublecmd-gtk': 'doublecmd',
    'com.apps.Drawing': 'com.github.maoschanz.drawing',
    'com.apps.easytag': 'easytag',
    'com.apps.Eric': 'eric',
    'com.apps.Evolution': 'evolution org.gnome.Evolution',
    'com.apps.filelight': 'filelight org.kde.filelight',
    'com.apps.fiveormore': 'org.gnome.Five-or-more org.gnome.five-or-more',
    'com.apps.flameshot': 'flameshot org.flameshot.Flameshot',
    'com.apps.FreeMind': 'freemind',
    'com.apps.Gcolor': 'gcolor com.github.finefindus.eyedropper io.github.lainsce.Colorway sk1-color-picker xcolor',
    'com.apps.geary': 'geary org.gnome.Geary org.yorba.geary',
    'com.apps.GithubDesktop': 'appimagekit-github-desktop github-desktop',
    'com.apps.gmusicbrowser': 'org.gmusicbrowser.gmusicbrowser',
    'com.apps.GnuCash': 'gnucash',
    'com.apps.gscan2pdf': 'gscan2pdf',
    'com.apps.GSmartControl': 'gsmartcontrol org.gnome.GSmartControl',
    'com.apps.Guake': 'guake guake-prefs',
    'com.apps.guvcview': 'guvcview',
    'com.apps.HakuNeko': 'hakuneko-desktop io.github.hakuneko.HakuNeko',
    'com.apps.HandBrake': 'fr.handbrake.ghb handbrake hb-icon',
    'com.apps.HardInfo': 'com.github.lpereira.HardInfo com.github.lpereira.hardinfo',
    'com.apps.hitori': 'hitori org.gnome.Hitori org.gnome.hitori',
    'com.apps.Imagination': 'imagination',
    'com.apps.Joplin': 'appimagekit-joplin joplin joplin-desktop org.joplinapp.joplin',
    'com.apps.juffed': 'juffed',
    'com.apps.KAddressBook': 'kaddressbook org.kde.kaddressbook',
    'com.apps.Kiwix': 'kiwix-desktop org.kiwix.desktop',
    'com.apps.KLettres': 'klettres org.kde.klettres',
    'com.apps.KMahjongg': 'kmahjongg org.kde.kmahjongg',
    'com.apps.Kodi': 'tv.kodi.Kodi xbmc',
    'com.apps.KolourPaint': 'kolourpaint org.kde.kolourpaint kolourpaint4',
    'com.apps.Kopete': 'kopete',
    'com.apps.leafpad': 'leafpad',
    'com.apps.LibreCAD': 'librecad',
    'com.apps.LinSSID': 'linssid',
    'com.apps.liteide': 'liteide',
    'com.apps.LMMS': 'lmms',
    'com.apps.Lokalize': 'org.kde.lokalize',
    'com.apps.lossless-cut': 'losslesscut',
    'com.apps.Mahjongg': 'mahjongg org.gnome.Mahjongg org.gnome.mahjongg',
    'com.apps.mailnag': 'mailnag',
    'com.apps.masterPDF': 'master-pdf-editor masterpdfeditor masterpdfeditor3 masterpdfeditor4 '
        'net.codeindustry.MasterPDFEditor',
    'com.apps.medit': 'medit',
    'com.apps.mines': 'org.gnome.Mines',
    'com.apps.mixxx': 'mixxx mixxx-icon',
    'com.apps.MKVToolNix': 'mkvinfo mkvtoolnix-gui org.bunkus.mkvtoolnix-gui',
    'com.apps.MyPaint': 'mypaint org.mypaint.MyPaint',
    'com.apps.Nibbles': 'gnibbles gnome-gnibbles gnome-gnibbless org.gnome.Nibbles',
    'com.apps.notable': 'notable',
    'com.apps.opencomic': 'comix',
    'com.apps.org.gtkhash.gtkhash': 'com.github.artemanufrij.hashit gtkhash',
    'com.apps.Pinta': 'com.github.PintaProject.Pinta pinta',
    'com.apps.pomodoro-logger': 'gnome-pomodoro org.gnome.Pomodoro pomidor pomotroid',
    'com.apps.Popsicle': 'popsicle',
    'com.apps.simplenote': 'simplenote',
    'com.apps.SuperTuxCart': 'supertuxkart supertuxkart_128',
    'com.apps.texstudio': 'texstudio',
    'com.apps.Transmageddon': 'transmageddon',
    'com.apps.trilium': 'triliumnext',
    'com.apps.Tuner': 'com.github.louis77.tuner',
    'com.apps.VideoCut': 'com.ozmartians.VidCutter vidcutter',
    'com.apps.VLC': 'org.videolan.VLC',
    'com.apps.Waterfox': 'waterfox waterfox-classic waterfox-current waterfox-icon',
    'com.apps.webtorrent': 'webtorrent-desktop',
    'com.apps.wxHexEditor': 'ghex org.gnome.GHex org.gnome.GHex.Devel',
    'com.apps.xfburn': 'xfburn',
    'com.apps.xfce4-dict': 'Dictionary Dictionary.app DictionaryReader accessories-dictionary alc '
        'com.github.lainsce.palaura dict dictionary flegita gaiksaurus gnome-dictionary goldendict '
        'kbabeldict kthesaurus org.gnome.Dictionary org.xfce.Dictionary palaura stardict_16x16 '
        'stardict_32x32 utilities-dictionary verbiste xfce-dict xfce4-dict accessories-thesaurus',
    'com.apps.XnViewMP': 'xnview',
    'com.apps.Xournal': 'com.github.xournalpp.xournalpp xournal',
    'com.apps.Xpad': 'Gnome-Notes Gnome-notes accessories-notes basket bijiben '
        'chrome-mijlebbfndhelmdpmllgcfadlkankhok-Default com.github.lainsce.notejot com.vixalien.sticky '
        'footnote gnome-note gnome-sticky-notes-applet gnotes indicator-stickynotes kjots knotes '
        'mate-sticky-notes-applet noblenote notes org.gnome.Bijiben org.gnome.bijiben org.kde.knotes '
        'org.kde.plasma.notes org.zim_wiki.Zim org.zimwiki.Zim semn sticky-notes stock_insert_note stock_notes '
        'tomboy-16 tomboy-32 tomboy-panel utilities-notes xfce4-notes xpad zim znotes '
        'com.github.philip-scott.notes-up com.github.philip_scott.notes-up notebook',
    'com.apps.Xpdf': 'x-pdf xpdf',
    'com.bytedance.feishu': 'bytedance-feishu',
    'com.deepin.desktopclock': 'document-open-recent '
        'accessories-clock alarm-clock blueclock blueclock32 cairo-clock '
        'cinnamon-preferences-system-time clock clocks config-date cs-date-time csd-datetime cuckoo '
        'gnome-clocks gnome-panel-clock gnome-set-time gtubeclock gworldclock hourglass '
        'io.github.lainsce.Countdown kalarm korgac ktimer mate-panel-clock mx-clocky '
        'mx-timeset-gui-icon orage orage_globaltime org.gnome.Clocks org.gnome.clocks org.kde.kalarm '
        'osmo preferences-system-time rclock stock_alarm time time-admin timekpr timeset-gui-icon '
        'unity-datetime-panel xclock xfce-schedule xfce4-clock yast-timezone',
    'com.dingtalk.deepin': 'apps.com.dingtalk.im dingtalk',
    'com.evernote.deepin': 'apps.com.evernote evernote',
    'com.foxmail.deepin': 'deepin.com.foxmail',
    'com.github.balena-etcher': 'appimagekit-balena-etcher-electron etcher',
    'com.github.pdfarranger': 'com.github.jeromerobert.pdfarranger pdfarranger pdfshuffler',
    'com.iqiyi.deepin': 'apps.com.aiqiyi',
    'com.jetbrains.intellij-idea-ultimate': 'com.jetbrains.IntelliJ-IDEA-Community com.jetbrains.IntelliJ-IDEA-Ultimate '
        'com.jetbrains.Intellij-Community idea-ultimate intellij intellij-idea '
        'intellij-idea-ce intellij-idea-community intellij-idea-ue-bundled-jre '
        'intellij-idea-ultimate intellij-idea-ultimate-edition intellij_idea '
        'jetbrains-intellij jetbrains-intellij-idea',
    'com.kugou.deepin': 'apps.cn.kugou.hd apps.com.kugou.music',
    'com.netease.cloudmusic': 'com.netease.CloudMusic',
    'com.qq.office.deepin': 'deepin.com.qq.office',
    'com.qq.weixin.work.deepin': 'deepin.com.weixin.work',
    'com.taobao.wangwang.deepin': 'deepinwine-aliwangwang',
    'com.tencent.wechat': 'appimagekit-wewechat apps.com.wechat.web deepin.com.wechat wewechat deepin.com.wechat.devtools',
    'com.ths.deepin': 'apps.com.tonghuashun',
    'com.visualstudio.code': 'code-insiders com.visualstudio.code.insiders visual-studio-code-insiders',
    'com.weiyun.deepin': 'apps.com.weiyun',
    'com.youdao.dict': 'youdao-dict',
    'Cryptomator': 'appimagekit-org.cryptomator.Cryptomator org.cryptomator.Cryptomator',
    'datagrip': 'com.jetbrains.DataGrip jetbrains-datagrip',
    'dbeaver': 'dbeaver-ee io.dbeaver.DBeaverCommunity',
    'DbSchema': 'dbschema',
    'dde-calendar': 'appointment vcalendar x-office-calendar gnome-mime-text-x-vcalendar '
        'calendar calendar-red-31 california com.deepin.Calendar date dates dayfolder deepin-calendar '
        'evolution-calendar gnome-calendar io.elementary.calendar konsolekalendar office-calendar office-date '
        'org.deepin.flatdeb.deepin-calendar org.gnome.calendar org.kde.kalendar org.kde.korganizer '
        'org.kde.plasma.calendar org.kde.plasma.date preferences-calendar-and-tasks starcal2 stock_calendar '
        'system-config-date xfcalendar ximian-evolution-calendar kalendar',
    'dde-introduction': 'mintwelcome org.gnome.Tour',
    'deepin-album': 'Gnome-Photos appimagekit_irix ephoto gallery gnome-photos gpicview gtkam-camera io.elementary.photos '
        'io.elementary.photos-viewer irix kphoto kphotoalbum luminance-hdr multimedia-photo-manager '
        'multimedia-photo-viewer net.sourceforge.qtpfsgui.LuminanceHDR org.gnome.Photos org.gnome.Shotwell '
        'org.gnome.photos org.kde.plasma.mediaframe org.photoqt.PhotoQt photo photoqt shotwell viewnior',
    'deepin-app-store': 'Appstore com.gnome.Software com.gnome.software deepin-appstore deepin-software-center '
        'gnome-software light-software-center lubuntu-software-center mintinstall muon-discover '
        'muondis-cover muondiscover org.gnome.Software org.gnome.Software.Editor org.gnome.software '
        'org.kde.discover plasmadiscover software software-center software-properties-mint software-store '
        'swcentre ubuntu-kylin-software-center yast-software yast-sw_single yast-sw_source yumex yumex-dnf '
        'zeroinstall appset dnfdragora gnome-app-install kynaptic flatpak-software gdeb gdebi '
        'nx-software-center org.nxos.softwarecenter softwarecenter-ubuntu ubuntusoftware',
    'deepin-boot-maker': 'artemanufrij.imageburner com.github.artemanufrij.imageburner ddcopy fedorausb gnome-multi-writer '
        'imageburner imagewriter isoimagewriter liveusb-creator mediawriter mintstick multibootusb '
        'multisystem multisystem-liveusb multisystem-test-iso multisystem-vbox mx-usb-unmounter '
        'org.fedoraproject.MediaWriter org.gnome.MultiWriter rosa-imagewriter tuxboot unetbootin '
        'usb-creator usb-creator-gtk usb-creator-kde winusb winusbgui winusbgui-icon woeusbgui-icon',
    'deepin-calculator': 'calc calculator chrome-calculator chrome-joodangkbfjnajiiifokapkpmhfnpleo '
        'chrome-joodangkbfjnajiiifokapkpmhfnpleo-Default com.deepin.Calculator galculator gcalculator '
        'gcbalculator gnome-calc gnome-calculator google-calculator io.elementary.calculator '
        'io.github.Qalculate io.github.qalculate.Qalculate io.liri.Calculator kcalc '
        'org.deepin.flatdeb.deepin-calculator org.kde.kcalc org.speedcrunch.SpeedCrunch qalculate '
        'qalculate-applet qalculate-gtk qalculate-kde qalculator speedcrunch xcalc',
    'deepin-camera': 'camera-photo camera '
        'BTM Gnome-Camara accessories-camera camera-app camorama gtkam io.elementary.camera kamoso '
        'org.gnome.Camara kamerka org.gnome.Snapshot',
    'deepin-compressor': '7z 7zip J7Z accessories-archiver archive-manager archivemanager engrampa gvfsd-archive-file '
        'ktneft org.gnome.ArchiveManager p7zip utilities-file-archiver xar 7z-alt deepinwine-7zip',
    'deepin-contacts': 'x-office-address-book '
        'addressbook contact contact-editor contacts gnome-contacts kontact ktp-contacts office-address-book '
        'office-addressbook org.gnome.Contacts org.kde.kontact package_office_addressbook '
        'preferences-contact-list preferences-system-network-ldap stock_addressbook yast-ldap-kerberos',
    'deepin-defender': 'clamav clamav-gui clamtk com.gitlab.davem.ClamTk preferences-security preferences-security-apparmor '
        'preferences-security-kerberos security-medium yast-apparmor yast-auth-client yast-security '
        'yast-security-group',
    'deepin-develop-tools': 'builder calligradevtools galternatives gconf-editor gconfeditor gkdebconf gkdebconf-icon '
        'gnome-builder gnome-devel google-chrome-developer-tool org.gnome.Builder org.gnome.builder '
        'package_development package_development_tools redhat-system_tools xfce-devel',
    'deepin-devicemanager': 'device-notifier '
        'applications-development cs-cat-hardware ddm deepin-repair driver-manager glxinfo '
        'gnome-device-manager gtk-lshw harddrake hwloc jockey jockey-gtk jockey-kde kali-macchanger '
        'kcmpci lshw macchanger mintdrivers nxclient-wizard org.freedesktop.GlxInfo org.gnome.Sysprof2 '
        'org.gnome.Sysprof3 org.kde.plasma.audiodeviceswitcher sysprof-icon system76-driver '
        'gnome-status harddrake2 hwbrowser hwinfo kcmprocessor org.gnome.Firmware yast-hardware '
        'yast-hwinfo cpuinfo cs-drivers',
    'deepin-diskmanager': 'drive-removable-media media-removable '
        'baobab blivet-gui disk-usage-analyzer gdiskdump gdmap gdmap_icon gnome-disk-utility kdf '
        'kdiskfree kwikdisk mate-disk-usage-analyzer matepalimpsest ntfs-config org.gnome.Baobab '
        'org.gnome.baobab org.kde.partitionmanager palimpsest partitionmanager partitions qdirstat '
        'xfce-mount xfce4-fsguard-plugin yast-disk',
    'deepin-draw': 'accessories-painting appimagekit-azpainter applications-graphics azpainter com.github.wjaguar.mtPaint '
        'com.github.wjaguar.mtpaint gnome-paint gp gpaint graphics-image-editor lazpaint mtpaint',
    'deepin-editor': '1E64_notepad.0 blogilo bottles_notepad featherpad gedit-icon gedit-logo gedit1 gedit2 gnome-word '
        'io.elementary.code io.liri.Text journal kedit krename l3afpad leftpad logjam mousepad notecase '
        'notepad-48 org.gnome.TextEditor org.kde.blogilo org.kde.krename oxygen scratch-text-editor '
        'text-editor textadept wine-notepad xed xedit xfce-edit 2EF4_wordpad.0 Sci48M accessories-text-editor '
        'accessories_text_editor chrome-mmfbcljfglbokpmkimbfghdkjmjhdgbg-Default edile evolution-memos gEcrit '
        'gecrit gprename kblogger kedit-icon korg-todo ktexteditorautobrace notepad '
        'org.kde.plasma.katesessions package_editors preferences-composer stock_mail-compose '
        'utilities-text-editor wine_notepad wp',
    'deepin-feedback': 'apport bug-buddy',
    'deepin-font-manager': 'applications-fonts cs-fonts deepin-font-installer font-manager font-viewer fonts '
        'gnome-settings-font kfontview org.gnome.FontViewer org.gnome.Fonts org.gnome.font-viewer '
        'preferences-desktop-font-installer yast-fonts yast-x11 com.github.aimproxy.dotfonts '
        'gnome-font-viewer org.gustavoperedo.FontDownloader',
    'deepin-global-translation': 'aarddict amarok_change_language applications-education-language applications-languages '
        'com.github.rapidfingers.translator config-language cs-language cs-region '
        'deepin-translator gnome-translate locale preferences-desktop-locale translator '
        'yast-language app.drey.Dialect com.github.gi_lom.dialect '
        'applications-development-translation crow-translate',
    'deepin-graphics-driver-manager': 'bumblebee com.bxabi.bumblebee-indicator nvidia nvidia-310-settings '
        'nvidia-current-settings nvidia-current-updates-settings nvidia-ddm-mx '
        'nvidia-drivers-settings nvidia-settings nvidia-x-server-setting '
        'nvidia-x-server-settings',
    'deepin-image-viewer': 'AdvancedPhoto com.deepin.ImageViewer com.github.artemanufrij.showmypictures kuickshow '
        'org.deepin.flatdeb.deepin-image-viewer pix showimage xviewer accessories-image-viewer '
        'elementary-photo eom gallery-app glViewImage graphics-image-viewer image-viewer lximage '
        'lximage-qt org.kde.showfoto photos ristretto showfoto',
    'deepin-installer': 'anaconda apper appgrid aptdaemon-download aptdaemon-working autopackage-installer drakstats '
        'gnome-apt gnome-package io.elementary.appcenter kentoo kpackage kpackage48 kynpatic package '
        'package-manager-icon pamac pamac-manager pirut porthole rpmdrake software-manager softwarecenter '
        'system-installer system-software-install system-software-installer calamares ubiquity ubiquity-kde',
    'deepin-log-viewer': 'gnome-logs gnome-system-log korg-journal logview logviewer mate-system-log org.gnome.Logs plv '
        'system-utilities-logviewer utilities-log-viewer gpk-log',
    'deepin-mail': 'apps.com.google.mail claws-mail-128x128 claws-mail-32x32 claws-mail-64x64 clawsker e-mail email '
        'email-client emblem-mail evolution-mail gnome-balsa gnome-balsa2 imap instantbird internet-mail '
        'internet_mail io.elementary.mail kmail kmail2 kmailcvt kube-mail mail-client mail-generic '
        'mail-notification mail_generic mailer nylas nylas-mail org.clawsmail.Claws org.kde.kmail org.kde.kmail2 '
        'package_internet_email pop3 preferences-mail redhat-email trojita unity-mail x-office-mail xfce-mail '
        'xfce-newmail xfmail ximian-evolution-email yast-mail yahoo-mail',
    'deepin-manual': 'gnome-unknown help-contents '
        '4137_winhlp32.0 A35F_hh.0 application-x-chemtool browser-help chemtool chmsee-16x16 chmsee-32x32 '
        'com.ulduzsoft.KchmViewer debian-reference gnochm gnome-help gtk-help help help-browser help-info '
        'help_index io.github.jkozera.ZevDocs kali-docs kchmviewer khelpcenter org.gnome.Yelp stock_help '
        'stock_help-agent susehelpcenter system-help xchm xchm-48 xfce-man xfce-unknown xfce_unknown '
        'yast-support yast-support-group',
    'deepin-movie': 'audience audoban.applet.playbar com.deepin.Movies com.github.artemanufrij.playmyvideos '
        'deepin-media-player dragonplayer exmplayer gnome-mplayer-dbg gnome-player io.elementary.videos '
        'kaffeine kino kmplayer media-player-48 multimedia-video-player org.kde.plasma.mediacontroller '
        'org.kde.plasma.mediacontrollercompact org.kde.plasma.multimediacontrols rosamp video-player xmms '
        'xt7-player-mpv gnome-mplayer kylin-video mplayer media-player org.gnome.Showtime',
    'deepin-multitasking-view': 'cs-workspaces gnome-panel-workspace-switcher mate-panel-workspace-switcher '
        'workspace-overview workspace-switcher xfce4-workspaces multitasking-view '
        'preferences-system-tabbox preferences-system-windows-effect-flipswitch '
        'preferences-system-windows-move',
    'deepin-music': 'Pithos cantata io.github.Pithos pithos sonata beatbox deepin-music-player gnome-music google-music '
        'io.elementary.music lxmusic multimedia-audio-player noise org.gnome.Music org.gnome.music '
        'org.pantheon.noise com.github.neithern.g4music io.bassi.Amberol org.gnome.Rhythmbox '
        'org.gnome.Rhythmbox3 rhythmbox',
    'deepin-ocr': 'com.github.tenderowl.frog frog',
    'deepin-phone-assistant': 'android-file-transfer com.github.bajoja.indicator-kdeconnect kdeconnect org.kde.kdeconnect '
        'org.kde.kdeconnect.kcm preferences-kde-connect',
    'deepin-picker': 'appimagekit-colorpicker color-pick colorgrab com.deepin.Picker com.github.thezbyg.Gpick '
        'com.github.thezbyg.gpick gcolor3 gpick gtk-select-color nl.hjdskes.Gcolor3 nl.hjdskes.gcolor3',
    'deepin-reader': 'accessories-document-viewer atril com.github.unrud.djpdf epdfview gnome-pdf graphics-viewer-document '
        'mupdf org.gnome.Evince-previewer pdf-presenter-console postscript-viewer qpdfview scans2pdf xpdf9 '
        'xreader gnome-documents org.gnome.Documents org.gnome.Papers org.pwmt.zathura zathura',
    'deepin-repair-tools': 'org.freedesktop.GnomeAbrt',
    'deepin-scanner': 'com.hamrick.VueScan deepin-cloud-scan-config-helper package_graphics_scanning '
        'preferences-devices-scanner skanlite vuescan xsane yast-scanner scantailor',
    'deepin-screen-recorder': 'byzanz com.github.artemanufrij.screencast gtk-recordmydesktop istanbul kali-recordmydesktop '
        'record-desktop recordmydesktop simplescreenrecorder xvidcap com.deepin.ScreenRecorder '
        'com.github.mohelm97.screenrecorder deepin-screenrecorder screenrecorder green-recorder',
    'deepin-screenshot': 'accessories-screenshot appimagekit-ksnip applets-screenshooter '
        'chrome-hfhhnacclhffhdffklopdkcgdhifgngh-Default com.deepin.ScreenShot com.deepin.Screenshot '
        'f-spot gnome-panel-screenshoot gnome-panel-screenshot gnome-screenshot gscreenshot '
        'io.elementary.screenshot-tool kscreengenie kscreenshot ksnapshot ksnip '
        'org.deepin.flatdeb.deepin-screenshot org.gnome.Screenshot org.ksnip.ksnip '
        'package_graphics_photography photolayoutseditor screengrab screenie screenie-qt spectacle '
        'unity-lens-photos',
    'deepin-system-monitor': 'com.github.stsdc.monitor ddrescue-gui diskmonitor gnome-monitor gnome-system-monitor '
        'gnome-usage ksysguard ksysguardd lxtask org.gnome.Usage org.kde.plasma.systemloadviewer '
        'preferences-system-performance qps system-monitor utilities-system-monitor '
        'xfce4-cpugraph-plugin stacks-task-manager',
    'deepin-terminal': 'Etermutilities-terminal Terminal Terminal-tango aterm bash '
        'chrome-kogcfmeennoidocadkgjhnbancebmlbf-Default filled-xterm_32x32 filled-xterm_48x48 gksu-debian '
        'gnome-eterm gnome-term gnome-terminal gnome-xterm gtkterm hotwire io.elementary.terminal kconsole '
        'konsole-linux32 konsole_tux kterm mini.xterm_32x32 mini.xterm_48x48 multilingual-terminal nxterm '
        'openterm org.gnome.Terminal org.kde.plasma.konsoleprofiles qterminal roxterm roxterm-gtk3 terminal '
        'terminal-tango terminator-128 terminology terra tild tilda utilities_terminal vala-terminal '
        'x-terminal-emulator xconsole xfce-terminal xfce4-terminal xterminator gksu-root-terminal '
        'org.gnome.Console urxvt urxvt_48x48 utilities-x-terminal uxterm xterm xterm-color xterm-color_32x32 '
        'xterm-color_48x48',
    'deepin-toggle-desktop': 'cinnamon-preferences-desktop-display cs-desktop deepin-show-desktop desktop '
        'org.kde.plasma.showdesktop org.kde.plasma.win7showdesktop panel-applets show-background '
        'show-desktop',
    'deepin-voice-recorder': 'audio-recorder com.deepin.VoiceRecorder com.github.ryonakano.reco gnome-sound-recorder '
        'indicator-sound-switcher org.deepin.flatdeb.deepin-voice-recorder org.gnome.SoundRecorder '
        'reco',
    'deepin-wine-assist': '1CD8_rundll32.0 7765_winebrowser.0 bottles_wine q4wine windows wine bottles_wine-uninstaller '
        'msiexec wine-uninstaller bottles_wine-winecfg wine-winecfg winecfg bottles_wine-winefile '
        'folder-wine wine-winefile winefile bottles_wine-winetricks bottles_winetricks wine-winetricks '
        'winetricks',
    'downloader': 'fdm freedownloadmanager org.freedownloadmanager.Manager '
        'YouTubeDownloader com.github.JannikHv.Gydl gydl youtube-dl youtube-dl-gui youtube-dl-gui_48x48 '
        'youtube-dl-qt-icon youtube-dlg clipgrab com.github.unrud.VideoDownloader',
    'drawio': 'appimagekit-draw.io com.jgraph.drawio com.jgraph.drawio.desktop draw-io draw.io',
    'eclipse-rcp': 'eclipse org.eclipse.Committers org.eclipse.Java org.eclipse.Javascript eclipse-cdt',
    'empathy': 'org.gnome.Empathy',
    'eye-care': 'gammastep gtk-redshift redshift redshift-gtk redshift-icon-256 redshiftgui safeeyes',
    'fcitx-sogou-ime-ng': 'fcitx-sogoupinyin sogou_notify sogoupinyin',
    'file-manager': '4Pane Insight-FileManager Thunar WorkerIcon48 athena caja-actions d3lphin file-system-manager '
        'filerunner fma-config-tool io.elementary.files kfm nautilus-actions nautilus-actions-config-tool '
        'redhat-filemanager spacefm thunar thunar-filemanager user-file-manager xfce-filemanager '
        'file-manager-blue file-manager-green file-manager-red xplorer',
    'filezilla': 'org.filezillaproject.Filezilla',
    'five-or-more': 'glines gnome-glines kfourinline',
    'foxitreader': 'FoxitReader',
    'gedit': 'org.gnome.gedit',
    'gimp': 'gimp-2.99 gimp-3.0 org.gimp.GIMP',
    'gitg': 'git git-cola git-dag git-gui gitk org.gnome.gitg',
    'gitkraken': 'GitKraken app com.axosoft.GitKraken',
    'gnome-aisleriot': 'ace gnome-freecell gnome-hearts kpat kpatience lskat lutris_kpatience org.gnome.Aisleriot '
        'org.kde.kpat org.kde.lskat package_games_card steam_icon_286160',
    'gnome-chess': 'chess chessx dreamchess glchess gnome-glchess net.sourceforge.Chessx org.gnome.Chess org.gnome.chess '
        'pychess scid tagua xboard',
    'gnome-klotski': 'blocks kblocks org.gnome.Klotski org.kde.kblocks',
    'gnome-mahjongg': 'org.gnome.gnome-mahjongg',
    'gnome-mines': 'apps.com.minefield gnomine kmines org.kde.kmines sgt-mines minesweeper',
    'gnome-sudoku': 'com.github.parnold-x.sudoku ksudoku org.gnome.Sudoku org.kde.ksudoku',
    'gnome-tetravex': 'gnome-tetraves org.gnome.Tetravex org.gnome.tetravex',
    'gnote': 'org.gnome.Gnote org.gnome.Notes org.gnome.Tomboy org.kde.kjots tomboy tomboy-note',
    'google-chrome': 'chrome chrome-ighkikkfkalojiibipjigpccggljgdff-Default com.google.Chrome google-chrome-beta '
        'google-chrome-dev google-chrome-unstable google-chrome2 googlechrome google-chrome-stable',
    'gvim': 'org.vim.Vim vim vim-qt vimlogo vim-gtk',
    'gwenview': 'org.kde.Gwenview org.kde.gwenview',
    'iagno': 'org.gnome.Iagno org.gnome.Reversi',
    'k3b': 'media-cdrom '
        'GnomeBaker acidrip asounder audex backlite bombono-dvd burner devedeng disk-burner gnome-baker gnomebaker '
        'iso-image-burn nautilus-cd-burner org.kde.k3b ripperx silicon-128 silicon-22 silicon-32 silicon-48 silicon-64 '
        'stock_xfburn',
    'kate': 'org.kde.kate kate2',
    'kget': 'org.kde.kget',
    'krfb': 'org.kde.krfb',
    'ktorren': 'ktorrent org.kde.ktorrent',
    'kwrite': 'org.kde.kwrite',
    'libreoffice-base': 'libreoffice3-base libreoffice34-base libreoffice4.2-base libreoffice5.0-base libreoffice5.1-base '
        'libreoffice5.2-base libreoffice5.3-base libreoffice5.4-base libreoffice6.0-base '
        'libreoffice6.2-base libreoffice6.3-base libreoffice6.4-base libreofficedev6.0-base '
        'libreofficedev6.1-base org.libreoffice.LibreOffice-base org.libreoffice.LibreOffice.base',
    'libreoffice-calc': 'libreoffice3-calc libreoffice34-calc libreoffice4.2-calc libreoffice5.0-calc libreoffice5.1-calc '
        'libreoffice5.2-calc libreoffice5.3-calc libreoffice5.4-calc libreoffice6.0-calc '
        'libreoffice6.2-calc libreoffice6.3-calc libreoffice6.4-calc libreoffice7.3-calc '
        'libreofficedev6.0-calc libreofficedev6.1-calc org.libreoffice.LibreOffice-calc '
        'org.libreoffice.LibreOffice.calc',
    'libreoffice-draw': 'libreoffice3-draw libreoffice34-draw libreoffice4.2-draw libreoffice5.0-draw libreoffice5.1-draw '
        'libreoffice5.2-draw libreoffice5.3-draw libreoffice5.4-draw libreoffice6.0-draw '
        'libreoffice6.2-draw libreoffice6.3-draw libreoffice6.4-draw libreoffice7.3-draw '
        'libreofficedev6.0-draw libreofficedev6.1-draw org.libreoffice.LibreOffice-draw '
        'org.libreoffice.LibreOffice.draw ooo-draw',
    'libreoffice-impress': 'libreoffice3-impress libreoffice34-impress libreoffice4.2-impress libreoffice5.0-impress '
        'libreoffice5.1-impress libreoffice5.2-impress libreoffice5.3-impress libreoffice5.4-impress '
        'libreoffice6.0-impress libreoffice6.2-impress libreoffice6.3-impress libreoffice6.4-impress '
        'libreoffice7.3-impress libreofficedev6.0-impress libreofficedev6.1-impress '
        'org.libreoffice.LibreOffice-impress org.libreoffice.LibreOffice.impress',
    'libreoffice-math': 'libreoffice3-math libreoffice34-math libreoffice4.2-math libreoffice5.0-math libreoffice5.1-math '
        'libreoffice5.2-math libreoffice5.3-math libreoffice5.4-math libreoffice6.0-math '
        'libreoffice6.2-math libreoffice6.3-math libreoffice6.4-math libreoffice7.3-math '
        'libreofficedev6.0-math libreofficedev6.1-math org.libreoffice.LibreOffice-math '
        'org.libreoffice.LibreOffice.math',
    'libreoffice-startcenter': 'libreoffice-start-centre libreoffice3 libreoffice3-main libreoffice3-startcenter '
        'libreoffice34 libreoffice34-main libreoffice34-startcenter libreoffice4 '
        'libreoffice4.2-startcenter libreoffice5.0 libreoffice5.0-main libreoffice5.0-startcenter '
        'libreoffice5.1 libreoffice5.1-main libreoffice5.1-startcenter libreoffice5.2 '
        'libreoffice5.2-main libreoffice5.2-startcenter libreoffice5.3 libreoffice5.3-main '
        'libreoffice5.3-startcenter libreoffice5.4 libreoffice5.4-main libreoffice5.4-startcenter '
        'libreoffice6.0 libreoffice6.0-main libreoffice6.0-startcenter libreoffice6.2-main '
        'libreoffice6.2-startcenter libreoffice6.3-main libreoffice6.3-startcenter '
        'libreoffice6.4-startcenter libreoffice7.0-main libreoffice7.3-main '
        'libreoffice7.3-startcenter libreofficedev6.0-main libreofficedev6.0-startcenter '
        'libreofficedev6.1-main libreofficedev6.1-startcenter '
        'org.libreoffice.LibreOffice-startcenter org.libreoffice.LibreOffice.startcenter ms-office',
    'libreoffice-writer': '97C1_wordpad.0 applications-office docear documentation libreoffice3-writer libreoffice34-writer '
        'libreoffice4.2-writer libreoffice5.0-writer libreoffice5.1-writer libreoffice5.2-writer '
        'libreoffice5.3-writer libreoffice5.4-writer libreoffice6.0-writer libreoffice6.2-writer '
        'libreoffice6.3-writer libreoffice6.4-writer libreoffice7.3-base libreofficedev6.0-writer '
        'libreofficedev6.1-writer org.gnome.documents org.libreoffice.LibreOffice-writer '
        'org.libreoffice.LibreOffice.writer package_wordprocessing wordpad',
    'lightsoff': 'gnome-lightsoff org.gnome.LightsOff',
    'luckybackup': 'luckyBackup',
    'LXTerminal': 'lxterminal',
    'mailspring': 'com.getmailspring.Mailspring',
    'mame': 'mess',
    'marble': 'QMapShack atlas chrome-lneaknkopdijkpnocmklfnjbeapigfbh-Default de.openstreetmap.josm emerillon gnome-maps '
        'gpxsee josm josm-latest maps org.gnome.Maps org.gnome.maps org.openstreetmap.josm qlandkartegt qmapshack',
    'midori': 'org.midori_browser.Midori',
    'nutstore': 'nautilus-nutstore',
    'obs': 'obs-tray-active',
    'okular': 'org.kde.okular',
    'onlyoffice-desktopeditors': 'asc-de',
    'openshot-qt': 'openshot',
    'opera': 'com.opera.Opera openerp-client opera-browser opera-browser-icon opera-browser-icons opera-icon',
    'org.deepin.foobar2000': 'deepinwine-foobar2000',
    'org.gnome.Cheese': 'cheese org.gnome.cheese',
    'org.gnome.eog': 'eog',
    'org.gnome.FeedReader': 'akregator com.github.rssguard rssguard com.gitlab.newsflash io.gitlab.news_flash.NewsFlash',
    'org.gnome.FileRoller': 'file-roller',
    'org.gnome.SimpleScan': 'simple-scan',
    'org.gnome.SystemMonitor': 'bashtop htop io.missioncenter.MissionCenter net.nokyan.Resources org.gnome.Resources nvtop',
    'org.gnome.Todo': 'OpenTodoList com.github.zren.todolist gnome-todo net.rpdev.OpenTodoList opentodolist',
    'org.julialang.julia': 'julia',
    'org.kde.konsole': 'konsole',
    'org.meldmerge': 'meld org.gnome.Meld',
    'org.remmina.Remmina': 'remmina',
    'org.virtualbox.virtualbox': 'VBox Vbox boxes gnome-boxes indicator-virtual-box org.gnome.Boxes vbox virtual-box '
        'virtualbox-bin virtualbox-ose',
    'playonlinux': 'org.phoenicis.playonlinux playonlinux4',
    'polari': 'chrome-lainlkmlgipednloilifbppmhdocjbda-Default internet-chat kde-telepathy org.gnome.Polari',
    'preferences-system': 'applications-system default-application drakconf gpk-service-pack gtk-preferences gtk-properties preferences-desktop-applications preferences-desktop-apps preferences-other preferences-plugin system-config-boot system-config-services system-run yast-addon-extension yast-addon yast-alternatives yast-misc-group yast-sysconfig yast-system-group yast-system '
        'administration applications-system-orange configuration_section control-center2 cs-cat-prefs '
        'cs-general gnome-control-center gnome-settings gnome-system gnome-system-config '
        'io.elementary.switchboard kcontrol org.gnome.Settings paprefs preferences-desktop '
        'preferences-system-directory preferences_system redhat-server_settings redhat-tools '
        'startupmanager unity-control-center unity-tweak-tool xfce-system-settings xfce4-mcs-manager '
        'xfce4-settings yast-powertweak',
    'pycharm': 'com.jetbrains.PyCharm com.jetbrains.PyCharm-Community com.jetbrains.PyCharm-Professional jetbrains-pycharm '
        'jetbrains-pycharm-edu pycharm-community pycharm-education pycharm-professional',
    'qbittorrent': 'org.qbittorrent.qBittorrent',
    'qq': 'apps.com.qq.im deepin.com.qq.im deepin.com.qq.im.light deepinwine-qq',
    'qqmusic': 'qq-music',
    'qutebrowse': 'qutebrowser',
    'rubymine': 'com.jetbrains.RubyMine jetbrains-rubymine',
    'seafile-gui': 'seafile',
    'shimo': 'apps.im.shimo',
    'shotcut': 'org.shotcut.Shotcut',
    'slack': 'ScudCloud chrome-eifdbcbnlahelniokpkpdlhaocgjdcje-Default chrome-jeogkiiogjbmhklcnbgkdcjoioegiknm-Default '
        'com.slack.Slack scudcloud',
    'soundconverter': 'soundconverter-logo',
    'steam': 'com.valvesoftware.Steam '
        '10B4_steam.0 steam-icon steam-launcher steamos-logo-icon steampowered',
    'sublime-text': '63EE_sublime_text.0 com.sublimetext.SublimeText3 com.sublimetext.three sublime sublime-text-2 '
        'sublime-text-3 sublime-text2 sublime3-text sublime_text sublimetext',
    'swell-foop': 'gnome-samegnome gnome-swell-foop org.gnome.SwellFoop',
    'sysprof': 'org.gnome.Sysprof',
    'system-search': '5961_Defunct_x86.0 baloo beagled deskbar deskbar-applet find-location gnome-hideseek '
        'gnome-search-tool gnome-searchtool gnome-tracker gsearchtool kali-info-gathering-trans kappfinder '
        'kfind kmag krunner location-services-active mx-findshares nepomuk panel-searchtool plasma-search '
        'preferences-desktop-baloo preferences-desktop-search preferences-system-search searchmonkey strigi '
        'tracker xfce4-appfinder xmag com.github.artemanufrij.findfileconflicts',
    'teamviewer': 'TeamViewer chrome-oooiobdokpcfdlahlmcddobejikcmkfo-Default',
    'thunderbird': 'mozilla-thunderbird org.mozilla.Thunderbird thunderbird-3.0 thunderbird-beta thunderbird-beta-bin '
        'thunderbird-branded thunderbird-early-bird thunderbird-icon thunderbird-mozilla-build thunderbird-trunk',
    'transmission': 'com.transmissionbt.Transmission io.github.TransmissionRemoteGtk org.equeim.Tremotesf transgui '
        'transgui-2 transmission-gtk transmission-qt transmission-remote-gtk transmission-remote-qt tremotesf',
    'uos-downloadmanager': 'com.ugetdm.uGet uget',
    'uos-recovery': 'anacronopete chakra-backup deja-dup grsync-restore kbackup mintBackup mintbackup mintbackup-icon '
        'org.gnome.DejaDup selene systemback timevault yast-snapper cronopete_preferences cronopete_restore '
        'timeshift',
    'uos-remote-assistance': 'chrome-iabmpiboiopbgfabjmgeedhcmjenhbla-Default deepin-remote-assistance gnome-rdp '
        'gnome-remote-desktop preferences-desktop-remote-desktop preferences-remote-desktop '
        'remote-desktop yast-ldap-server yast-remote yast-samba-client yast-samba-server '
        'org.gnome.Connections',
    'uos.web.meitu': 'apps.com.meitu',
    'xom.apps.CuteMarkEd': 'cutemarked',
    'yozoicon': 'yozo-office-zh-cn',
}
# (colour, drawing): names
TILES = {
    ('blue', 'tablet'): 'input-tablet',
    ('blue', 'zoom-fit-best'): 'zoom-best-fit',
    ('grey', 'bluetooth-active'): 'bluetooth-inactive preferences-system-bluetooth-inactive '
        'blueman-disabled',
    ('grey', 'mouse'): 'preferences-desktop-peripherals input-mouse',
    ('blue', 'bluetooth-active'): 'blueman-active blueman bluetooth-active '
        'bluedun blueradio blueradio-48 bluetooth-48 bluetooth-radio bluetoothradio bt-logo '
        'cs-bluetooth gnome-bluetooth org.kde.plasma.bluetooth preferences-bluetooth '
        'preferences-system-bluetooth',
    ('blue', 'dialog-information'): 'help-about '
        'cs-details dialog-info dwww-gnome-touristinfo gnome-about-logo gnome-info '
        'gnome-logo-icon-transparent gtk-about gtk-dialog-info gtk-info gtk_info '
        'indicator-applet info ktip mate-indicator-applet messagebox_info stock_about '
        'stock_dialog-info stock_view-details user-info userinfo xfce-system-info '
        'xfce4-indicator-plugin org.gnome.Adwaita1.Demo',
    ('blue', 'dialog-messages'): 'gfeedline kde-im-log-viewer konversation kopete2 org.kde.konversation smuxi telepathy '
        'telepathy-kde yast-messages',
    ('blue', 'document-print'): 'system-config-printer '
        'document-print-preview '
        'deepin-cloud-print-configurator office-printer org.gtk.PrintEditor4 '
        'preferences-devices-printer printer-driver-deepin-cloud-print',
    ('blue', 'fitmanual'): 'window-duplicate '
        '2402_msiexec.0 beryl-settings cs-tiling cs-windows gnome-window-manager gnome-windows gnome-wm '
        'kcmkwm mate-panel-window-list mate-panel-window-menu metacity obconf obconf-qt openbox '
        'preferences-system-windows preferences-system-windows-actions preferences-tweaks-shadows twin '
        'window-manager window_list wmtweaks xfwm4 preferences-desktop-theme-windowdecorations',
    ('blue', 'folder-cloud'): 'credentials-preferences cs-online-accounts deepin-cloud-configuration goa-panel '
        'online-accounts preferences-desktop-online-accounts preferences-mail-accounts samba '
        'goa-account-exchange online-account',
    ('blue', 'globe'): '7596_iexplore.0 FB4C_iexplore.0 MultiBrowser Z-web-browser applications-internet '
        'applications-webbrowsers arora browser cqcb.plasma.webslice epiphany epiphany-browser '
        'epiphany-gecko epiphany-icon epiphany-webkit flock-browser galeon gnome-internet gnome-web '
        'gnome-web-browser internet internet-web-browser network-manager org.gnome.Eolie org.gnome.Epiphany '
        'org.gnome.Epiphany.Devel org.gnome.epiphany org.gnome.web org.kde.plasma.webbrowser '
        'preferences-web-browser-identification preferences-web-browser-shortcuts redhat-web-browser rekonq '
        'web-browser web-browser-app webbrowser-app www-browser xdg-browser-launcher yast-inetd '
        'applications-development-web apps.com.openapp preferences-web-browser-ssl '
        'preferences-web-browser-stylesheets webapp-manager',
    ('blue', 'input-keyboard-virtual'): 'gnome-settings-keybindings input-keyboard key_bindings keyboard preferences-desktop-keyboard-shortcuts preferences-desktop-keyboard system-config-keyboard '
        'applet_lockkeys cs-input-method cs-keyboard csd-keyboard csd-media-keys eekboard '
        'eu.blumenstingl.martin.keystateplasmoid fcitx_ubuntukylin '
        'gnome-settings-keybinding ibus-keyboard im-chooser kimtoy ktouch mintlocale-im '
        'org.kde.ktouch shortcuts yast-keyboard ibus ibus-engine ibus-setup '
        'ibus-setup-chewing ibus-setup-hangul input-remapper xneur',
    ('blue', 'insert-image'): 'com.github.huluti.Curtail com.github.weclaw1.ImageRoll converseen '
        'org.flozz.yoga-image-optimizer org.nomacs.ImageLounge',
    ('blue', 'kt-show-statusbar'): 'awn-applet awn-manager awn-plugins awn-settings cairo-dock cairo-dock-c cairo-dock-o '
        'cs-applets cs-desklets cs-panel dock dockbarx docky gnome-panel gnome-panel-drawer '
        'gnome-panel-window-list io.elementary.wingpanel kcmkicker latte-dock mate-panel '
        'minimizeall org.kde.plasma.icontasks panel plank preferences-ubuntu-panel tint2 '
        'tint2conf topmenu-applet unity-display-panel vala-panel wingpanel xfce4-panel',
    ('blue', 'network-card'): 'ndisgtk ndiswrapper',
    ('blue', 'network-wired'): 'network-wired network-workgroup '
        'cs-network folder-remote-properties gnome-network-properties kali-p0f '
        'kali-wireless-attacks-trans knetattach mate-netspeed-applet mate-network-properties '
        'networkmanager org.kde.knetattach package_utilities_web preferences-system-network '
        'preferences-system-network-proxy proxy q4_netcon tdenetworkmanager wicd wicd-gtk '
        'yast-device-tree yast-lan yast-network-group gnome-user-share '
        'preferences-system-network-share preferences-system-network-sharing '
        'preferences-system-sharing share yast-nfs iwgtk',
    ('blue', 'preferences-desktop-accessibility'): 'access accessibility accessibility-directory accessibility_section '
        'ax-applet cs-universal-access csd-a11y-keyboard csd-a11y-settings '
        'gnome-settings-accessibility-keyboard '
        'gnome-settings-accessibility-technologies kaccess mate-ax-applet orca '
        'plugins-accessibility preferences-desktop-accessibility '
        'preferences-desktop-assistive-technology',
    ('blue', 'user-identity'): 'system-switch-user system-users '
        'calligraauthor config-users cs-cat-admin cs-user cs-user-accounts emblem-people goa-account '
        'kuser mugshot org.kde.plasma.userswitch org.kde.plasma.userswitcher '
        'org.kde.plasma.uswitcher preferences-desktop-user preferences-system-users '
        'stock_new-meeting switchuser system-config-authentication system-config-users user_icon '
        'userdrake users users-admin xfsm-switch yast-users',
    ('blue', 'video-display'): 'display video-display '
        'plasma XrendrMixer cs-display cs-screen csd-orientation csd-xrandr disper display-capplet '
        'gddccontrol gnome-display-panel gnome-display-properties gnome-dsiplay-properties grandr '
        'gsd-xrandr mate-preferences-desktop-display monitor nwg-displays '
        'preferences-desktop-display randr resapplet system-config-display system-config-displayca '
        'xfce4-display xfce4-splash preferences-desktop-display-color',
    ('blue', 'view-refresh'): 'system-upgrade '
        'aptdaemon-update-cache aptdaemon-upgrade gpk-prefs mandrivaupdate mintUpdate mintupdate '
        'mintupdate-release-upgrade mx-update nx-software-updater pamac-updater pup q4os-updatemgr '
        'realtimesync software-update-available software-update-urgent system-software-update update '
        'update-manager update-notifier yast-online_update zen-icon yast-update yast-upgrade',
    ('blue', 'virtual-desktops'): 'preferences-desktop-virtual workspace-switcher-left-bottom '
        'workspace-switcher-right-bottom workspace-switcher-right-top workspace-switcher-top-left',
    ('dark', 'caffeine-cup-full'): 'caffeine',
    ('dark', 'drive-removable-media-usb'): 'csd-automount',
    ('dark', 'image-loading'): 'preferences-system-splash',
    ('dark', 'input-mouse'): 'org.freedesktop.Piper',
    ('dark', 'system-shutdown'): 'preferences-system-session-services '
        'cinnamon-session-properties cs-session-properties gnome-session gnome-session-properties '
        'mate-session-properties preferences-system-session session-properties xfce4-session',
    ('dark', 'video-display'): 'com.sidevesh.Luminance display-im6.q16',
    ('dark', 'view-fullscreen'): 'brightside cs-overview plymouth preferences-desktop-gestures-screenedges '
        'preferences-system-hotcorners',
    ('dark', 'view-grid'): 'com.github.santileortiz.iconoscope icons iconthemes org.kde.iconexplorer '
        'org.kde.plasma.kickerdash preferences-desktop-icons icon-requests org.gtk.IconBrowser4',
    ('dark', 'virtual-desktops'): 'preferences-desktop-activities',
    ('dark', 'window'): 'gnome-layout-switcher',
    ('green', 'applications-education'): 'applications-education applications-education-university '
        'applications-education-miscellaneous applications-education-preschool '
        'applications-education-school',
    ('green', 'applications-science'): 'applications-education-science applications-science',
    ('green', 'battery'): 'xfpm-ac-adapter '
        'aptik-battery-monitor cinnamon-power-manager cs-power csd-power gnome-power-manager '
        'gnome-power-statistics kded5 mate-power-manager mate-power-statistics org.gnome.powerstats '
        'preferences-system-power preferences-system-power-management preferences-web-browser-cache '
        'ukui-power-manager ukui-power-statistics unity-power-panel utilities-energy-monitor '
        'xfce4-power-manager-settings org.gnome.PowerStats preferences-power',
    ('green', 'code-context'): 'QtProject-qtcreator org.qt-project.qtcreator qt-creator qtcreator qtcreator_logo_32 '
        'qtcreatorubuntu ubuntu ubuntu-qtcreator',
    ('green', 'dialog-password'): 'kwalletmanager kwalletmanager2 org.gnome.PasswordSafe',
    ('green', 'folder-sync'): 'FreeFileSync Grsync btsync-gui-gtk btsync-user freefilesync grsync jotasync livepatch '
        'org.freefilesync.FreeFileSync reload',
    ('green', 'foreign_green'): 'QtProject-linguist linguist linguist-qt4 linguist-qt5 linguistic qtlinguist qtlinguistic '
        'gtranslator org.gnome.Gtranslator',
    ('green', 'help-contents'): 'QtProject-assistant assistant assistant-qt4 assistant-qt5 qtassistant',
    ('green', 'security-high'): 'gufw opensnitch-ui',
    ('green', 'standard-connector'): 'QtProject-qdbusviewer qdbusviewer qdbusviewer-qt4 qdbusviewer-qt5 qdbusviewer5 '
        'qtdbusviewer',
    ('green', 'view-form'): 'QtProject-designer designer designer-qt4 designer-qt5 qtdesigner',
    ('grey', 'configure'): 'breeze-settings desktop-profiler xfce4-panel-restart yast',
    ('grey', 'cpu'): 'preferences-devices-cpu',
    ('grey', 'dialog-password'): 'stoken-gui yubikey-neo-manager yubikey-personalization-gui yubikey-piv-manager',
    ('grey', 'folder'): 'preferences-desktop-filetype-association',
    ('grey', 'input-mouse'): 'easystroke libinput-gestures org.cunidev.gestures preferences-desktop-gestures-touch '
        'preferences-desktop-cursors',
    ('grey', 'kt-show-statusbar'): 'xfce4-taskbar',
    ('grey', 'system-lock-screen'): 'system-lock-screen '
        'cs-screensaver csd-screensaver-proxy gnome-lockscreen kscreensaver lock-screen '
        'preferences-desktop-screensaver screensaver tdescreensaver xfce-system-lock '
        'xfce4-system-lock xscreensaver',
    ('grey', 'tools'): 'applications-engineering applications-utilities utilities-desktop-extra',
    ('grey', 'view-hidden'): 'activity-log-manager cs-privacy gnome-activity-journal indicator-privacy kjournal mintNanny '
        'mintnanny preferences-system-privacy ssh-askpass-gnome zeitgeist '
        'org.freedesktop.MalcontentControl preferences-system-parental-controls',
    ('grey', 'view-more-symbolic'): 'xfce4-systray',
    ('orange', 'audio-volume-high'): 'alsamixergui applications-multimedia arts cin-multimedia-volume-control cs-sound '
        'csd-sound echomixer epulse esd ffado gnome-alsamixer gnome-alsamixer-icon gnome-audio '
        'gnome-mixer gnome-settings-sound gnome-sound-properties gnome-volume-control '
        'gstreamer-properties hi64-apps-ffado icaconfigmgr icaconncenter icamanager '
        'icaselfservice jack_mixer kcmsound kcnmsound kmix knotify mediacontrol multimedia '
        'multimedia-volume-control mx-system-sounds org.kde.kmix org.pulseaudio.pavucontrol '
        'package_multimedia package_multimedia_audiomixer package_multimedia_audioplayer '
        'package_multimedia_jukebox pavucontrol phonon-gstreamer pnmixer '
        'preferences-desktop-multimedia preferences-desktop-sound '
        'preferences-desktop-text-to-speech preferences-sound preferences-system-sound '
        'unity-sound-panel volume-knob xfce-sound xfce4-mixer xfce4-pulseaudio-plugin '
        'xfce4-sound yast-checkmedia yast-sound',
    ('orange', 'edit-clear-history'): 'accessories-system-cleaner bleachbit computerjanitor gcleaner '
        'preferences-system-privacy-housekeeping sweeper ubuntu-cleaner bulky czkawka-gui',
    ('orange', 'network-server'): 'com.github.bbuhler.hostsmanager com.github.bcedu.valasimplehttpserver',
    ('orange', 'package-x-generic'): 'app-outlet bauh com.github.donadigo.eddy eddy softwarecenter-debian ocs-url pacseek',
    ('orange', 'view-task'): 'agenda calligraplan calligraplanner calligraplanwork com.github.alainm23.planner '
        'com.github.georgekap1an.chores gnome-planner korganizer kplato org.kde.calligraplan plan '
        'planner planwork stock_task',
    ('orange', 'weather-few-clouds'): 'com.github.bitseater.weather com.github.danrabbit.nimbus com.librehat.yahooweather '
        'cumulus gis-weather gnome-weather indicator-weather meteo-qt nimbus '
        'org.gnome.Weather org.gnome.Weather.Application org.gnome.weather '
        'org.gnome.weather.application org.kde.plasma.weather org.kde.weatherWidget typhoon '
        'weather weather-widget xfce4-weather',
    ('pink', 'insert-image'): 'background cs-backgrounds csd-background gnome-desktop-config gnome-settings-background '
        'livewallpaper livewallpaper-config org.kde.plasma.frame plugin-wallpaper '
        'preferences-desktop-desktop-wallpaper preferences-desktop-wallpaper preferences-wallpaper '
        'slidewall xfce4-backdrop xfdashboard com.github.calo001.fondo fondo '
        'com.github.maoschanz.DynamicWallpaperEditor lovewallpaper me.dusansimic.DynamicWallpaper',
    ('pink', 'palette'): 'appearance nwg-look applications-interfacedesign awf gtk3-widget-factory gtk4-widget-factory '
        'nirvana-plasma-theme-tools org.gtk.WidgetFactory3 org.gtk.WidgetFactory4 '
        'preferences-desktop-theme-applications xfce-theme-manager preferences-desktop-plasma-theme',
    ('purple', 'code-context'): 'applications-php com.github.bartzaalberg.php-tester com.github.bartzaalberg.vala-tester '
        'com.github.basjam.valacompiler',
    ('purple', 'color-profile'): 'application-vnd.iccprofile '
        'adjust-colors cinnamon-preferences-color color color-calibate color-management '
        'colorimeter-colorhug colorize colorman colors colorset colour cs-cat-appearance cs-color '
        'csd-color gnome-color-chooser gnome-color-manager kcolorchooser kstars_colors '
        'mate-color-manager org.gnome.ColorProfileViewer org.gnome.ColorViewer package_graphics '
        'plugin-colorfilter preferences-color preferences-desktop-color unity-color-panel '
        'xfce4-color-settings org.gabmus.swatch org.gnome.design.Contrast org.kde.kontrast '
        'preferences-color2',
    ('purple', 'dialog-scripts'): 'com.github.artemanufrij.regextester regextester',
    ('purple', 'extension'): '67EF_addoninstaller.0 cs-extensions extensions gnome-shell-extension-prefs '
        'org.gnome.Extensions org.gnome.Shell.Extensions calf_plugin',
    ('purple', 'input-gaming'): 'preferences-desktop-gaming '
        'applications-games deepin-game-center',
    ('purple', 'kstars_planets'): 'stellarium',
    ('purple', 'podcast-amarok'): 'accessories-podcast org.gnome.Podcasts gpodder kasts',
    ('purple', 'special-effects-symbolic'): 'ccsm com.github.wwmm.pulseeffects cs-desktop-effects desktop-effect '
        'desktop-effects fusion-icon pulseeffects simple-ccsm',
    ('red', 'caffeine-cup-full'): 'applications-java java java-1.6.0 java-1.7.0 java-1.8.0 java-jdk java25-jdk javaws '
        'oracle-javaws oracle_java6 oracle_java7 oracle_java8 oracle_java9 sun-java-jdk10 '
        'sun-java-jdk5 sun-java-jdk6 sun-java-jdk7 sun-java-jdk8 sun-java-jdk9 sun-java-jre10 '
        'sun-java-jre8 sun-java32-jdk5 sun-java32-jdk6 sun-java32-jdk7 sun-java32-jdk8 '
        'sun-javaws-jdk10 sun-javaws-jdk6 sun-javaws-jdk7 sun-javaws-jdk8 sun-javaws-jdk9 '
        'sun-javaws-jre10 sun-javaws-jre8 sun-javaws32-jdk6 sun-javaws32-jdk7 sun-javaws32-jdk8 '
        'sun-jcontrol-jdk10 sun-jcontrol-jdk6 sun-jcontrol-jdk7 sun-jcontrol-jdk8 '
        'sun-jcontrol-jdk9 sun-jcontrol-jre10 sun-jcontrol-jre8 sun-jcontrol32-jdk6 '
        'sun-jcontrol32-jdk7 sun-jcontrol32-jdk8 java-1.8.0-openjdk java-10-openjdk '
        'java-11-openjdk java-12-openjdk java-13-openjdk java-14-openjdk java10-openjdk '
        'java11-openjdk java12-openjdk java13-openjdk java14-openjdk java15-openjdk '
        'java16-openjdk java17-openjdk java18-openjdk java27-openjdk java9-openjdk openjdk '
        'openjdk-10 openjdk-11 openjdk-6 openjdk-7 openjdk-8 openjdk-9',
    ('red', 'process-stop'): 'gnome-panel-force-quit kcmx mate-panel-force-quit pattern-x11 x x11 xapp xdiagnose '
        'xinput_calibrator',
    ('red', 'system-shutdown'): 'com.github.bcedu.shutdownscheduler',
    ('teal', 'adjusthsl'): 'csd-xsettings gnome-tweak-tool gnome-tweaks org.gnome.Tweaks org.gnome.tweak org.gnome.tweaks '
        'preferences-desktop-tweaks',
    ('teal', 'applications-other'): 'application-default-icon applications-accessories applications-other '
        'cs-default-applications gnome-desktop-item-edit gnome-run '
        'gnome-settings-default-applications preferences '
        'preferences-desktop-default-applications preferences-desktop-launch-feedback starred',
    ('teal', 'calibre-tray'): 'accessories-ebook-reader bookreader chrome-icdipabjmbhpdkjaihfjoikhjjeneebd-Default '
        'gnome-books lrfviewer org.gnome.Books org.gnome.books com.github.johnfactotum.Foliate',
    ('teal', 'configure'): 'iok onboard-mono onboard-settings qt5ct qtconfig qtconfig-qt4 qtconfig-qt5',
    ('teal', 'package-installed-updated'): 'cs-software-properties mintsources pk-package-sources software-properties '
        'software-sources x-system-software-sources yast-software-group',
    ('teal', 'system-log-out'): 'cs-login cs-startup-programs gdm gdm-login-photo gdm-setup gdm-xnest gdm2setup '
        'gdmflexiserver gdmsetup gnome-panel-launcher kdmconfig ksmserver launch '
        'lightdm-gtk-greeter-settings lightdm-settings login login-photo mate-desktop-item-edit '
        'mate-panel-launcher mdmflexiserver mdmsetup org.kde.plasma.quicklaunch '
        'preferences-system-login preferences-tweaks-cerbere tdmconfig tsclient user_auth '
        'yast-bootloader',
    ('teal', 'video-x-generic'): 'MvGather application-vidiot avidemux_icon gxine org.gnome.Pitivi org.gnome.Totem '
        'org.gnome.totem org.pitivi.Pitivi org.xfce.Parole parole pitivi totem vidiot xine xplayer '
        'accessories-media-converter com.github.bharatkalluri.gifup io.github.seadve.Kooha '
        'io.gitlab.adhami3310.Converter winff',
    ('teal', 'view-list-tree'): 'alacarte classicmenu-indicator-light com.github.donadigo.appeditor '
        'com.github.zren.tiledmenu drakmenustyle ezame gnome-gmenu gnome-menu '
        'gnome-panel-window-menu gnome-settings-ui-behavior gtg kmenuedit menu-editor menulibre '
        'mozo mx-menu-editor org.gnome.GTG org.kde.plasma.activitybar org.kde.plasma.activitypager '
        'org.kde.plasma.showActivityManager org.kde.plasma.showactivitymanager q4_findmenu xame '
        'xfce4-menueditor xfce4-panel-menu page.codeberg.libre_menu_editor.LibreMenuEditor',
    ('teal', 'view-media-equalizer'): 'com.github.wwmm.easyeffects easyeffects',
    ('yellow', 'dialog-password'): 'preferences-desktop-user-password '
        '1password appimagekit-1password appimagekit-bitwarden '
        'appimagekit-org.keepassxc.KeePassXC badge-small bitwarden com.bitwarden.Bitwarden '
        'com.bitwarden.BitwardenDesktop com.bitwarden.desktop '
        'com.github.christophernugent.locksmith cryfs-gui cryptfolder-indicator cryptkeeper '
        'dialog-password gdu-encrypted-lock gnome-encfs-manager gnupg gpa '
        'info.olasagasti.revelation kali-password-attacks-trans kali-vuln-assessment-trans '
        'keepassx keepassx2 keepassxc keyring-manager kgpg kleopatra lock lock-ok '
        'mintsources-keys org.gnome.Seahorse org.gnome.seahorse.Application org.kde.kleopatra '
        'org.keepassxc.KeePassXC password password-manager passwords revelation seahorse '
        'seahorse-preferences stock_keyring yast-kerberos authy com.belmoussaoui.Authenticator '
        'io.ente.auth',
    ('yellow', 'notification'): 'appointment-soon bell cs-notifications csd-print-notifications '
        'gnome-panel-notification-area help-faq mate-notification-properties '
        'mate-panel-notification-area notifyconf org.kde.plasma.notifications org.xfce.notification '
        'plugin-notification preferences-desktop-notification preferences-desktop-notification-bell '
        'preferences-desktop-notifications preferences-system-notifications xfce4-notifyd',
    ('yellow', 'smiley'): 'amor ksmiletris package_toys preferences-desktop-emoticons emote it.mijorus.smile',
    ('yellow', 'starred'): 'tools-wizard '
        'applications-featured epiphany-bookmarks keditbookmarks kstars package_favorite '
        'package_favourite plasmagik plasmashell preferences-desktop-effects preferences-desktop-plasma '
        'preferences-tweaks-anim yast-high_availability',
}
SYMBOLS = {
    'adjusthsl': 'org.gnome.Lollypop-equalizer-symbolic',
    'amarok_cart_view': 'amazon-store-symbolic',
    'amarok_lyrics': 'org.gnome.Lollypop-tag-list-symbolic',
    'audio-x-generic': 'org.gnome.Lollypop-symbolic org.gnome.Rhythmbox-symbolic rhythmbox-symbolic',
    'beamerframe': 'libreoffice-impress-symbolic',
    'cpu': 'jockey-symbolic',
    'dialog-messages': 'org.gnome.Fractal-symbolic',
    'dialog-password': 'com.github.bilelmoussaoui.Authenticator-symbolic',
    'dialog-warning-symbolic': 'org.freedesktop.GnomeAbrt-symbolic setroubleshoot_icon-symbolic',
    'document-properties': 'libreoffice-writer-symbolic',
    'draw-brush': 'inkscape-symbolic',
    'draw-ellipse': 'libreoffice-draw-symbolic',
    'drive-virtual': 'libreoffice-base-symbolic',
    'edit-bomb': 'gnome-mines-symbolic org.gnome.Mines-symbolic',
    'edit-download': 'transmission-symbolic',
    'filename-composer-amarok': 'org.gnome.Lollypop-artists-list-symbolic',
    'flag': 'org.gnome.Tour-symbolic',
    'folder-cloud': 'dropbox-symbolic',
    'folder-sync': 'sparkleshare-symbolic',
    'games-config-tiles': 'gnome-mahjongg-symbolic org.gnome.Mahjongg-symbolic',
    'games-solve': 'gnome-aisleriot-symbolic',
    'globe': 'chromium-browser-symbolic google-chrome-symbolic firefox-symbolic',
    'gtk-file': 'libreoffice-main-symbolic',
    'insert-table': 'gnome-sudoku-symbolic org.gnome.Sudoku-symbolic sudoku-app-symbolic',
    'kt-show-statusbar': 'preferences-ubuntu-panel-symbolic',
    'labplot-workbook': 'libreoffice-calc-symbolic',
    'math3': 'libreoffice-math-symbolic',
    'media-optical': 'org.gnome.Lollypop-unplayed-albums-symbolic',
    'podcast-amarok': 'org.gnome.Lollypop-gradio-symbolic org.gnome.Podcasts-symbolic podcasts-app-symbolic',
    'special-effects-symbolic': 'fusion-icon-symbolic',
    'starred': 'org.gnome.Lollypop-suggestions-symbolic',
    'system-software-install-symbolic': 'ubiquity-symbolic',
    'system-suspend': 'gnome-disks-state-standby-symbolic',
    'tag': 'org.gnome.Lollypop-tag-symbolic',
    'video-x-generic': 'disneyplus-symbolic netflix-desktop-symbolic netflix-symbolic qtwebflix-symbolic',
}
LINKS = {name: original for original, names in ORIGINALS.items() for name in names.split()}
