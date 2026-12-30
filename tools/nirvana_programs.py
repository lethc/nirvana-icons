"""The icons that single programs ask for, in the rounded style.

Spreadsheets, UML editors, star maps, bank books, torrents, input methods, package managers, tray icons and
the small devices and places. Most mean something that is already drawn (SAME); the rest are drawn here from
the pieces of nirvana_parts.py. A tray icon of a program shows what the program is for, never its logo.
Each drawing is listed under one of its names, and ALSO gives the others.
"""
from nirvana_actions import ICONS
from nirvana_actions_more import FOLDER, PAGE, PAGE_OUTLINE
from nirvana_parts import LETTERS, MARKS, badge, dot, like, line, placed, small, tile, word
from nirvana_shapes import FRAME, body, circle, rect
from nirvana_status import CHECK_CIRCLE, SLASH, filled, off, quiet, red
from nirvana_symbols import BOOK, CHAT, CHIP, DRIVE, GAMEPAD, PLATTER

TABLE = ICONS['insert-table']
DRAWINGS = {}


def draw(shapes, text):
    for name in text.split():
        if name in DRAWINGS:
            raise KeyError('two drawings for '+name)
        DRAWINGS[name] = shapes


# An existing drawing, and the names that take it.
SAME = {
    'address-book-new': 'identity',
    'application-certificate': 'license view-certificate',
    'application-exit': 'exit',
    'application-rss+xml': 'rss news-subscribe',
    'applications-science': 'step_object_Gas qa',
    'appointment': 'amarok_clock',
    'archive': 'package-available',
    'archive-extract': 'extract-archive',
    'archive-insert': 'add-files-to-archive',
    'arrow-down-double': 'expand-all',
    'arrow-up-double': 'collapse-all',
    'audio-card': 'audio-card',
    'audio-headphones': 'headphones audio-headphones',
    'audio-headset': 'audio-headsets',
    'audio-input-microphone': 'audio-input-microphone',
    'audio-input-microphone-muted': 'discord-tray-muted',
    'audio-speakers': 'audio-speakers',
    'audio-volume-high': 'player-volume speaker stock_volume',
    'audio-volume-muted': 'player-volume-muted',
    'audio-x-generic': 'music-amarok folder-music-sidebar',
    'battery': 'battery',
    'bluetooth-active': 'bluetooth',
    'bookmark-new': 'bookmark_add',
    'bookmarks': 'favorite-genres-amarok',
    'caffeine-cup-empty': 'budgie-caffeine-cup-empty',
    'caffeine-cup-full': 'budgie-caffeine-cup-full',
    'camera-photo': 'camera-photo',
    'camera-video': 'camera-video',
    'camera-web': 'camera-web',
    'character-set': 'gtk-select-font gnumeric-font font-face',
    'code-class': 'class-or-package',
    'code-context': 'interface',
    'color-picker': 'gtk-color-picker',
    'computer-laptop': 'laptop',
    'configure': 'settings',
    'configure-shortcuts': 'keyboard input-keyboard-virtual',
    'configure-toolbars': 'gtk-properties',
    'credit-card': 'skrooge_credit_card view-financial-account-credit-card',
    'dialog-cancel': 'action-unavailable button_cancel',
    'dialog-error': 'error',
    'dialog-ok': 'answer',
    'dialog-password': 'primarykey_constraint gtk-dialog-authentication',
    'dialog-scripts': 'scriptnew',
    'dialog-warning': 'messagebox_warning exception',
    'display-brightness': 'gpm-brightness-lcd',
    'display-brightness-off': 'gpm-brightness-lcd-disabled',
    'distribute-graph': 'association',
    'document-decrypt': 'document-edit-decrypt-verify',
    'document-edit': 'gtk-edit',
    'document-encrypt': 'mail-encrypted-full',
    'document-export': 'rabbitvcs-export',
    'document-import': 'rabbitvcs-import gnumeric-data-slicer',
    'document-new': 'filenew entry-new',
    'document-open-folder': 'fileopen',
    'document-open-recent': 'gtk-revert-to-saved-ltr',
    'document-print': 'fileprint printer',
    'document-print-preview': 'page-simple',
    'document-properties': 'notes-panel',
    'document-save': 'filesave media-floppy',
    'document-save-as': 'gtk-save-as',
    'document-send': 'blueman-send-file',
    'document-sign': 'mail-signed-full',
    'documentinfo': 'cvc-info help-latex',
    'draw-bezier-curves': 'tool_curve',
    'draw-brush': 'tool_brush',
    'draw-calligraphic': 'tool_pen charcoaltool',
    'draw-ellipse': 'gnumeric-object-ellipse',
    'draw-eraser': 'tool_eraser tools-media-optical-erase',
    'draw-freehand': 'tool_free_form_selection',
    'draw-line': 'gnumeric-object-line',
    'draw-path': 'editpath createpath',
    'draw-polygon': 'step_object_Polygon',
    'draw-polyline': 'smooth',
    'draw-rectangle': 'gnumeric-object-rectangle',
    'draw-rectangle-rounded': 'box',
    'draw-spiral': 'roll',
    'draw-star': 'favorite kstars_catalog kstars_stars',
    'drive-harddisk-solidstate': 'drive-harddisk-solidstate',
    'drive-multidisk': 'drive-multidisk',
    'drive-optical': 'drive-cdrom',
    'drive-removable-media-usb': 'gnome-dev-flashdisk media-removable',
    'edit-clear': 'editclear',
    'edit-clear-history': 'history view-time-schedule deep-history',
    'edit-comment': 'imagecomment',
    'edit-copy': 'editcopy',
    'edit-cut': 'editcut',
    'edit-delete': 'delete',
    'edit-download': 'download folder-download-sidebar',
    'edit-duplicate': 'cm_copyfullnamestoclip gtk-tab-duplicate',
    'edit-find': 'find',
    'edit-find-replace': 'gtk-find-and-replace',
    'edit-flag': 'flag',
    'edit-paste': 'editpaste special_paste',
    'edit-redo': 'stock_redo',
    'edit-select': 'arrow',
    'edit-select-all': 'gtk-select-all',
    'edit-select-invert': 'invertimage colorneg',
    'edit-table-cell-merge': 'gnumeric-cells-merge mergecell-horizontal',
    'edit-table-cell-split': 'gnumeric-cells-split dissociatecell',
    'edit-table-delete-column': 'gnumeric-column-delete',
    'edit-table-delete-row': 'delete-table-row gnumeric-row-delete',
    'edit-table-insert-column-left': 'insertcell',
    'edit-table-insert-column-right': 'gnumeric-column-add',
    'edit-table-insert-row-below': 'gnumeric-row-add',
    'edit-undo': 'undo',
    'emoji-food': 'food',
    'emoji-nature': 'similarartists-amarok',
    'extension': 'plugins',
    'fingerprint': 'fingerprint',
    'folder': 'folder-sidebar gnome-fs-directory folder-html',
    'folder-cloud': 'folder-cloud-sidebar',
    'folder-new': 'folder_new',
    'folder-sync': 'cm_syncdirs dirsync',
    'format-border-set-all': 'gnumeric-format-border-all games-config-board',
    'format-border-set-bottom': 'gnumeric-format-border-bottom',
    'format-border-set-diagonal-bl-tr': 'gnumeric-format-border-rev-diag',
    'format-border-set-diagonal-tl-br': 'gnumeric-format-border-diag',
    'format-border-set-external': 'gnumeric-format-border-outside borderpainter',
    'format-border-set-internal-horizontal': 'gnumeric-format-border-inside-horiz',
    'format-border-set-left': 'gnumeric-format-border-left',
    'format-border-set-none': 'gnumeric-format-border-none',
    'format-border-set-right': 'gnumeric-format-border-right',
    'format-border-set-top': 'gnumeric-format-border-top',
    'format-indent-less': 'gtk-indent-rtl',
    'format-indent-more': 'gtk-indent-ltr',
    'format-justify-center': 'gtk-justify-center',
    'format-justify-fill': 'gtk-justify-fill',
    'format-justify-left': 'gtk-justify-left',
    'format-justify-right': 'gtk-justify-right',
    'format-list-ordered': 'enumerate',
    'format-list-unordered': 'amarok_playlist',
    'format-text-bold': 'strong',
    'format-text-direction-ltr': 'frmt-text-direction-horizontal',
    'format-text-direction-rtl': 'frmt-text-direction-r2l',
    'format-text-italic': 'gtk-italic',
    'format-text-symbol': 'labplot-format-text-symbol',
    'globe': 'gnumeric-link-url online',
    'gnome-dev-media-sdmmc': 'media-flash-sd-mmc media-flash-cf media-flash-smart-media media-flash-ms',
    'go-bottom': 'bottom',
    'go-down': 'down',
    'go-first': 'start',
    'go-home': 'gohome user-home-sidebar',
    'go-jump': 'gtk-jump-to-ltr retweet',
    'go-last': 'stock_last',
    'go-next': 'next',
    'go-previous': 'back',
    'go-top': 'top',
    'go-up': 'up',
    'heart-filled': 'loved_radio love',
    'help-contextual': 'question dontknow',
    'help-hint': 'games-hint',
    'histogram': 'office-chart-bar view-object-histogram-linear',
    'image-denoise': 'noisereduction',
    'image-loading': 'image-loading',
    'image-red-eye': 'redeyes',
    'image-sharpen': 'sharpenimage',
    'input-dialpad': 'input-dialpad',
    'input-gaming': 'input-gaming',
    'input-mouse': 'mouse',
    'input-touchpad': 'touchpad input-touchpad-on',
    'insert-emoticon': 'smiley smiley-shape',
    'insert-image': 'graphics',
    'insert-math-expression': 'formula',
    'insert-table': 'table',
    'insert-text': 'text-field',
    'keyboard-enter': 'newline key-enter',
    'layer-raise': 'exchange-positions-zorder',
    'link': 'gnumeric-link-add',
    'list-add': 'add',
    'list-drag-handle': 'handle-move',
    'list-remove': 'remove',
    'location-active': 'gps',
    'mail-attachment': 'applications-email-panel',
    'mail-forward': 'mail_forward',
    'mail-message': 'view-pim-mail',
    'mail-message-new': 'mail_new',
    'mail-reply-all': 'mail_replyall',
    'mail-reply-sender': 'mail_reply',
    'media-eject': 'player_eject',
    'media-optical': 'media-import-audio-cd media-cdrom dvd_unmount',
    'media-optical-audio': 'media-cdrom-audio',
    'media-playback-pause': 'player_pause',
    'media-playback-start': 'player_play',
    'media-playback-stop': 'player_stop',
    'media-playlist-append': 'media-track-queue-amarok kt-queue-manager',
    'media-playlist-repeat': 'media-playlist-repeat-amarok repeat',
    'media-playlist-shuffle': 'shuffle',
    'media-record': 'player_record record',
    'media-repeat-single': 'media-repeat-track-amarok',
    'media-seek-backward': 'player_rew',
    'media-seek-forward': 'player_fwd',
    'media-sim-card': 'auth-sim',
    'media-skip-backward': 'initial_state',
    'media-skip-forward': 'player_end',
    'merge': 'rabbitvcs-merge',
    'modem': 'modem',
    'multimedia-player': 'multimedia-player multimedia-player-ipod-mini-blue',
    'network-cellular-signal-excellent': 'gsm-3g-full',
    'network-cellular-signal-excellent-secure': 'gsm-3g-full-secure',
    'network-cellular-signal-good': 'gsm-3g-high',
    'network-cellular-signal-good-secure': 'gsm-3g-high-secure',
    'network-cellular-signal-none': 'gsm-3g-none',
    'network-cellular-signal-none-secure': 'gsm-3g-none-secure',
    'network-cellular-signal-ok': 'gsm-3g-medium',
    'network-cellular-signal-ok-secure': 'gsm-3g-medium-secure',
    'network-cellular-signal-weak': 'gsm-3g-low',
    'network-cellular-signal-weak-secure': 'gsm-3g-low-secure',
    'network-connect': 'cvc-connect',
    'network-disconnect': 'cvc-disconnect',
    'network-wired': 'connect_creating gnome-dev-ethernet network-rj45-female',
    'network-wired-disconnected': 'network-wired-unavailable',
    'network-wireless-disconnected': 'network-wireless-disconnected',
    'network-wireless-hotspot': 'internet-amarok',
    'network-wireless-signal-excellent': 'high-signal network-wireless network-wireless-connected-100',
    'network-wireless-signal-excellent-secure': 'high-signal-lock',
    'network-wireless-signal-good': 'good-signal network-wireless-connected-75',
    'network-wireless-signal-good-secure': 'good-signal-lock',
    'network-wireless-signal-none': 'bad-signal network-wireless-connected-00',
    'network-wireless-signal-none-secure': 'bad-signal-lock',
    'network-wireless-signal-ok': 'network-wireless-connected-50',
    'network-wireless-signal-weak': 'low-signal network-wireless-connected-25',
    'network-wireless-signal-weak-secure': 'low-signal-lock',
    'notification': 'notifications',
    'notification-disabled': 'notifications-disabled',
    'notification-new': 'indicator-messages-new',
    'nvidia-ram': 'media-memory-sembolic',
    'object-fill': 'tool_flood_fill gnumeric-bucket',
    'object-flip-horizontal': 'reverse',
    'object-group': 'object',
    'object-rotate-right': 'freerotation circular-arrow-shape',
    'object-ungroup': 'gnumeric-ungroup',
    'object-unlocked': 'unlock',
    'office-calendar': 'view-pim-calendar',
    'open-menu': 'overflow-menu',
    'pan-end': 'handle-right',
    'pan-start': 'handle-left',
    'path-combine': 'mergecell kr_combine',
    'phone': 'phone',
    'preferences-system': 'automated-tasks',
    'process-stop': 'stop',
    'project-development-new-template': 'template',
    'qrscanner': 'view-barcode-qr',
    'quickwizard': 'image-auto-adjust',
    'run-build': 'Info-amarok',
    'scanner': 'blueman-scanner',
    'security-high': 'gnumeric-protection-yes',
    'security-low': 'gnumeric-protection-no',
    'snap': 'kt-magnet open-magnet',
    'swap-panels': 'exchange-positions',
    'symbols': 'shape-choose',
    'system-lock-screen': 'gtk-authentication',
    'system-run': 'CVnamespace',
    'system-shutdown': 'system-devices-panel',
    'system-users': 'group',
    'tablet': 'tablet',
    'tag': 'label',
    'tag-new': 'gtg-tag-new',
    'text-x-generic': 'description',
    'tool-measure': 'guides',
    'tools': 'itmages-tools',
    'tools-check-spelling': 'gtk-spell-check',
    'tools-report-bug': 'lpi-bug',
    'touchpad-disabled': 'input-touchpad-off',
    'transform-crop': 'ratiocrop',
    'transform-move': 'activities',
    'transform-scale': 'gtk-convert',
    'transform-skew-horizontal': 'shear',
    'trash-empty': 'trashcan_empty',
    'tv': 'video-television',
    'uninterruptible-power-supply': 'battery-ups',
    'user': 'actor',
    'user-available': 'im-user-online',
    'user-away': 'im-user-away',
    'user-busy': 'im-user-busy',
    'user-invisible': 'im-invisible-user hidemouse',
    'user-offline': 'im-user-offline meeting-attending-tentative',
    'vcs-branch': 'fork',
    'vcs-commit': 'vcs-commit-cvs-cervisia rabbitvcs-commit',
    'vcs-pull': 'vcs-update-cvs-cervisia',
    'video-display': 'display computer-symbolic2',
    'view-app-grid': 'view-pages-overview',
    'view-choose': 'view-table-of-contents-rtl',
    'view-continuous': 'view-pages-continuous',
    'view-file-columns': 'cm_columnsview',
    'view-filter': 'gnumeric-autofilter',
    'view-fullscreen': 'gtk-fullscreen',
    'view-group': 'view-multiple-objects composition',
    'view-hidden': 'hint',
    'view-list-icons': 'view-grid',
    'view-list-text': 'gtk-index',
    'view-list-tree': 'structure',
    'view-preview': 'preview',
    'view-refresh': 'gtk-refresh',
    'view-restore': 'stock_leave-fullscreen',
    'view-sort-ascending': 'hb-showqueue',
    'view-split-left-right': 'view-pages-facing cab_view',
    'view-visible': 'visibility',
    'weather-clouds': 'atmosphere',
    'window-close': 'xfce-wm-close',
    'window-new': 'window_new gtk-tab-new',
    'zoom-fit-best': 'gtk-zoom-fit',
    'zoom-fit-height': 'auto-scale-y',
    'zoom-fit-width': 'auto-scale-x',
    'zoom-in': 'file-zoom-in',
    'zoom-original': 'x-zoom-out',
    'zoom-out': 'file-zoom-out',
}
for _name, _names in SAME.items():
    draw(like(_name), _names)

# --- pieces
COIN = body(circle(12, 12, 8.4)) + word('$', height=8)
BANK = body('M3.8 9.4 12 4.4l8.2 5z') + line('M6.6 9.4v7M12 9.4v7M17.4 9.4v7M4.2 19.4h15.6')
ACCOUNT = body(rect(3.4, 5.6, 17.2, 12.8, 3)) + line('M7 10h5M7 14h3') + line(circle(16, 12, 2))
TASK = body(rect(4, 4, 16, 16, 3.6)) + line('M8 12.2l2.8 2.8L16.2 9')
SCRIPT = body(FRAME)
AXES = line('M4.4 3.8v15.8h15.8')
CHART = AXES + line('M7.4 15.4l3.6-4.6 3 2.6 4.8-6.6')
PAGES = line('M8.6 4.4h7.6a2.6 2.6 0 0 1 2.6 2.6v9.6') + body(rect(4.6, 7, 11.4, 13.4, 2.6))
SHEET = body(rect(3.5, 4.5, 17, 15, 3)) + line('M3.5 9.5h17M9 4.5v15')
LAYERS = body('M12 4 20 8.2 12 12.4 4 8.2z') + line('M4 12.2l8 4.2 8-4.2')
BOX = body(rect(4.4, 4.4, 15.2, 15.2, 3))
DATABASE = body('M5 6.6c0-3.6 14-3.6 14 0v10.8c0 3.6-14 3.6-14 0z') + line('M5 6.6c0 3.4 14 3.4 14 0M5 12c0 3.4 14 3.4 14 0')
ENTRY = body(rect(3.6, 7, 16.8, 10, 2.8))
LAMP = body(circle(12, 12, 4.4))
HAND = body('M8.4 12.4V6.6a1.4 1.4 0 0 1 2.8 0v4.2-5.6a1.4 1.4 0 0 1 2.8 0v5.6-4.4a1.4 1.4 0 0 1 2.8 0V14a6.2 6.2 0 0 1-6.2 6.2c-2.4 0-3.8-1-5-3l-2-3.6a1.35 1.35 0 0 1 2.3-1.4l2.5 2.6z')
MOUSE = rect(6.8, 3.6, 10.4, 16.8, 5.2)
MONEY_BAG = body('M9.2 7.6h5.6c3 2 4.8 5 4.8 7.8a4.6 4.6 0 0 1-4.6 4.6H9a4.6 4.6 0 0 1-4.6-4.6c0-2.8 1.8-5.8 4.8-7.8z') + line('M9.2 7.6 7.8 4.2h8.4l-1.4 3.4')
EARTH = body(circle(12, 12, 8.4)) + line('M3.6 12h16.8M12 3.6c-5 5-5 11.8 0 16.8M12 3.6c5 5 5 11.8 0 16.8')
PLANET = body(circle(12, 12, 5.2)) + line('M7.6 14.8c-3 1.6-5 3-4.4 4 .8 1.4 5.6-.4 10.2-3.2s7.8-6 7-7.4c-.5-.9-2.6-.4-5 .6')
FILMSTRIP = body(rect(3.4, 6, 17.2, 12, 2.4)) + line('M8 6v12M16 6v12')
SPARK = 'M12 3.6l1.9 6.5 6.5 1.9-6.5 1.9L12 20.4l-1.9-6.5L3.6 12l6.5-1.9z'
TWO = body(circle(6.8, 12, 3)) + body(circle(17.2, 12, 3))
PEOPLE = like('system-users')
SPRING = line('M3.4 12h2.2l1.4-3.6 2.4 7.2 2.6-7.2 2.6 7.2 2.4-7.2 1.4 3.6h2.2')
HOURGLASS = body('M7 4h10v2.6c0 2.4-3 3.8-3 5.4s3 3 3 5.4V20H7v-2.6c0-2.4 3-3.8 3-5.4s-3-3-3-5.4z') + line('M5.6 4h12.8M5.6 20h12.8')
MEMORY = like('office-calendar')
CERTIFICATE = like('application-certificate')
BARCODE = line('M5 6v12M8 6v12M11.4 6v12M13.8 6v12M17 6v12M19.6 6v12')


def lines_with(shift):
    return line('M10 6h10M10 12h10M10 18h10')


# --- diagrams (Umbrello, Dia) and flow charts
draw(line(rect(6, 3.8, 12, 4.8, 1.8)) + line('M12 8.6v2.2') + body('M12 10.8l4 2.8-4 2.8-4-2.8z') + line('M12 16.4v3.8'), 'PrePostCondition precondition')
draw(body('M4 7h11l5 5-5 5H4z'), 'send_signal')
draw(body('M4 7h16l-3.6 5L20 17H4z'), 'accept_signal')
draw(badge(DATABASE, 'star'), 'SuggestionTM')
draw(TWO + line('M9.8 12h4.4'), 'aggregation relation')
draw(line('M3.6 12h8') + body('M11.6 12l4.4-3 4.4 3-4.4 3z'), 'containment')
draw(line('M3.6 12h16M15.4 7.8l4.2 4.2-4.2 4.2'), 'uniassociation')
draw(line('M3.6 12h2.4M8.6 12h2.6M13.8 12h2M15.6 7.8l4.4 4.2-4.4 4.2'), 'dependency realization')
draw(body(rect(3.4, 8, 6.4, 8, 1.8)) + body(rect(14.2, 3.6, 6.4, 6.4, 1.8)) + body(rect(14.2, 14, 6.4, 6.4, 1.8)) + line('M9.8 12h2.2M14.2 6.8H12v10.4h2.2'), 'category')
draw(line('M12 20v-8M12 12 6 6M12 12l6-6') + dot(12, 20, 1.6) + dot(6, 6, 1.6) + dot(18, 6, 1.6), 'category2parent')
draw(line('M12 4v8M12 12l-6 6M12 12l6 6') + dot(12, 4, 1.6) + dot(6, 18, 1.6) + dot(18, 18, 1.6), 'child2category')
draw(badge(TABLE, 'tick'), 'check_constraint')
draw(badge(TABLE, 'link'), 'foreignkey_constraint')
draw(badge(TABLE, 'star'), 'unique_constraint')
draw(badge(like('dialog-password'), 'turn'), 'database-change-key')
draw(BOX + word('12', height=7), 'datatype')
draw(BOX + line('M8 9h8M8 12h8M8 15h5'), 'enum item')
draw(body(rect(3.6, 6.4, 16.8, 11.2, 1.2)) + line('M7.6 10.2h8.8v3.6H7.6z'), 'entity')
draw(body(rect(5, 4, 14, 16, 2)) + line('M5 9h14M5 14h14'), 'class')
draw(body(rect(3.6, 5, 16.8, 14, 2)) + line('M3.6 9.6h5l1.8-2.2V5') + line('M3.6 14.4h16.8', 'sd'), 'combined_fragment')
draw(line(circle(12, 12, 7.6)) + dot(12, 12, 4), 'final_activity')
draw(dot(5, 12, 1.8) + line('M6.8 12h3.4M10.2 5v14M10.2 6.6h9M10.2 17.4h9M16.6 4l2.6 2.6-2.6 2.6M16.6 14.8l2.6 2.6-2.6 2.6'), 'state-fork')
draw(dot(19, 12, 1.8) + line('M17.2 12h-3.4M13.8 5v14M4.8 6.6h9M4.8 17.4h9'), 'join')
draw(line('M4 12h16M12 4v16') + dot(12, 12, 2.4), 'junction')
draw(body('M12 4l8 8-8 8-8-8z'), 'choice-rhomb')
draw(body(rect(3.6, 7.4, 16.8, 9.2, 4.6)), 'choice-round stateshape')
draw(line('M12 3.6v16.8') + body(rect(9, 7, 6, 10, 1.6)), 'umbr-message-synchronous')
draw(line('M3.6 9h15.6M15.4 5.4 19.4 9l-4 3.6M20.4 16.4H8', 's'), 'umbr-message-asynchronous')
draw(dot(5.2, 12, 2.2) + line('M7.4 12h12M15.4 8l4 4-4 4'), 'umbr-message-found')
draw(body('M4 9l4-4h12v10l-4 4H4z') + line('M4 9h12v10M16 9l4-4'), 'umbrello_diagram_deployment')
draw(body('M12 4c1 3.4 4.6 7 8 8-3.4 1-7 4.6-8 8-1-3.4-4.6-7-8-8 3.4-1 7-4.6 8-8z'), 'artifact')
draw(LAYERS, 'step_object_SoftBody texture')
draw(body(rect(3.6, 5, 7, 5, 1.6)) + body(rect(13.4, 14, 7, 5, 1.6)) + line('M7.1 10v6.5h6.3'), 'standard-connector lines-connector')
draw(dot(5, 18.6, 1.7) + dot(19, 5.4, 1.7) + line('M5 18.6C5 9 19 15 19 5.4'), 'curve-connector')
draw(dot(5, 18.6, 1.7) + dot(19, 5.4, 1.7) + line('M6.4 17.2 17.6 6.8'), 'straight-connector')
draw(line('M4 7.6h4.4c4.4 0 2.8 8.8 7.2 8.8H20') + dot(4, 7.6, 1.6) + dot(20, 16.4, 1.6), 'multiple discrete')
draw(line('M12 3.6v5M12 15.4v5') + body(circle(12, 12, 3.4)) + line('M20.4 12h-5'), 'know')
# --- pages, text and TeX
draw(tile(word('PS', height=7)), 'acrobat')
draw(tile(word('DVI', height=5.6, gap=1.2)), 'dvipdf')
draw(tile(word('TEX', height=5.8, gap=1.2)), 'latex labplot-TeX-logo')
draw(tile(word('DB', height=7)), 'dblatex')
draw(body(rect(3.4, 5, 17.2, 11.6, 2.4)) + line('M7 9h6M7 12.4h9.6M12 16.6v3M8.6 19.6h6.8'), 'beamerframe')
draw(line('M10.4 5.6h9.6M10.4 18.4h9.6M5.4 5.4v13.2M3.4 7.4l2-2 2 2M3.4 16.6l2 2 2-2'), 'bigskip')
draw(line('M10.4 8h9.6M10.4 16h9.6M5.4 7v10M3.4 9l2-2 2 2M3.4 15l2 2 2-2'), 'medskip text_line_spacing')
draw(line('M10.4 10h9.6M10.4 14h9.6M5.4 4.6v4.8M3.6 7.6l1.8 1.8 1.8-1.8M5.4 19.4v-4.8M3.6 16.4l1.8-1.8 1.8 1.8'), 'smallskip')
draw(line('M6 12h12M12 5.4h.01M12 18.6h.01', 's') + word('A', 12, 6.2, 4.6) + word('B', 12, 17.8, 4.6), 'dfrac')
draw(line('M3.8 13.2l2.2-1.2 3 6L13 5.4h7.2M14 10.4l5 6M19 10.4l-5 6'), 'sqrt')
draw(line('M6.4 13.4l1.8-1 2.6 5.4 3.6-11.6h5.8') + word('N', 6, 6.6, 4.6), 'nroot')
draw(line('M17 6.6V5H7l5.4 7L7 19h10v-1.6'), 'gnumeric-autosum')
draw(line('M6.4 5v14M17.6 5v14') + word('X', height=7), 'displaymathmode')
for _digit, _rep in (('1', 'math1'), ('2', 'math2'), ('3', 'math3'), ('8', 'math7')):
    draw(tile({'1': line('M8 8.4h8M8 12h8M8 15.6h8'), '2': line('M7.4 14.8l4.6-6 4.6 6M7.4 17h9.2'), '3': line('M16 7.4H9.6l3.8 4.6-3.8 4.6H16'), '8': word('+-', height=7)}[_digit]), _rep)
for _digit in '12345':
    draw(tile(word(_digit, height=8)), 'mode'+_digit)
draw(word('VB', height=9), 'verb')
draw(word('X', 9, 11, 9) + word('2', 17.8, 17.6, 5), 'gnumeric-subscript')
draw(word('X', 9, 13, 9) + word('2', 17.8, 6.4, 5), 'gnumeric-superscript text_superscript')
draw(PAGE + word('1', 12, 14.6, 6), 'gnumeric-pagesetup-hf-page')
draw(PAGES + word('N', 10.4, 13.8, 6), 'gnumeric-pagesetup-hf-pages')
draw(body(rect(3.6, 5, 7.6, 14, 2)) + body(rect(12.8, 5, 7.6, 14, 2)), 'page-2sides')
draw(body(rect(3.2, 6, 5, 12, 1.6)) + body(rect(9.5, 6, 5, 12, 1.6)) + body(rect(15.8, 6, 5, 12, 1.6)), 'page-3sides')
draw([_part for _x in (4, 13) for _y in (3.6, 12.8) for _part in body(rect(_x, _y, 7, 7.6, 1.6))], 'page-4sides')
draw(body(rect(3.6, 5, 7.6, 14, 2)) + body(rect(12.8, 5, 7.6, 14, 2)) + dot(7.4, 12) , 'view-pages-facing-first-centered')
draw(PAGE + line('M8 13.4h.01M12 13.4h.01M16 13.4h.01', 's'), 'insert-more-mark')
draw(PAGE + line('M8.4 16.4h3') + word('1', 14.6, 14.6, 4), 'insert-footnote')
draw(PAGE + line('M8.4 11.4h7.2M8.4 14.4h7.2') + dot(9, 17.4, 1), 'insert-endnote')
draw(line('M4 6h16M4 10h10M4 14h16M4 18h7') + dot(17.6, 18, 1.3), 'text-flow-into-frame text-convert-to-regular')
draw(badge(like('insert-text'), 'link'), 'text-frame-link')
draw(badge(like('insert-text'), 'cross'), 'text-frame-unlink text-unflow')
draw(badge(like('insert-text'), 'turn'), 'edit-text-frame-update')
draw(word('AV', 12, 10, 8, .6) + line('M4.4 19h15.2M7 17l-2.6 2L7 21M17 17l2.6 2-2.6 2'), 'text_horz_kern text_letter_spacing')
draw(word('AV', 12, 10, 8, .6) + line('M7 17l10 4M17 17 7 21'), 'text_remove_kerns text-unkern')
draw(word('A', 8, 8, 6) + word('V', 8, 17, 6) + line('M17.6 4.4v15.2M15.6 6.4l2-2 2 2M15.6 17.6l2 2 2-2'), 'text_vert_kern')
draw(line('M4 8h5M15 8h5M4 12h5M15 12h5') + line('M9.4 17.6h5.2M11 15.8l-1.8 1.8 1.8 1.8M13 15.8l1.8 1.8-1.8 1.8'), 'text_word_spacing')
draw(word('A', 9, 14.6, 9) + line('M12.6 4.4a8 8 0 0 1 7 7M20.8 8.8l-1.2 2.6-2.4-1.4'), 'text_rotation text-orientation-auto')
draw(line('M4 10V6h7M7.5 6v10', 's') + line('M16.4 4.6v14.8M13.6 16.6l2.8 2.8 2.8-2.8'), 'frmt-text-direction-vertical')
draw(line('M20 10V6h-7M16.5 6v10', 's') + line('M7.6 4.6v14.8M4.8 16.6l2.8 2.8 2.8-2.8'), 'frmt-text-direction-vertical-lr')
draw(line('M5 5.4h2.2M5 5.4v13.2M9 7.4h10M9 12h10M9 16.6h10'), 'text-orientation-sideways')
draw(line('M12 4v16M8.4 6.4h7.2M8.4 12h7.2M8.4 17.6h7.2'), 'text-orientation-upright')
draw(badge(like('user'), 'wave'), 'text-speak')
draw(line('M4 6h16M4 10h9.6a3 3 0 0 1 0 6H10M12 14l-2 2 2 2M4 14.4h2.6M4 18.4h3'), 'text-wrap')
draw(like('character-set')[:1] + line('M15.4 9.4l4.6 5M20 9.4l-4.6 5'), 'font-disable')
draw(like('character-set')[:1] + line('M14.4 12.4l2 2 4-4.4'), 'font-enable')
draw(word('A', 8, 12, 10) + line('M15.4 12h5M17.9 14.4 15.4 12M17.9 14.4 20.4 12', 's'), 'font-size-down')
draw(word('A', 8, 12, 10) + line('M15.4 13.4l2.5-2.5 2.5 2.5M17.9 11v6'), 'font-size-up')
draw(line('M6 5h12M6 5v2.4M18 5v2.4M12 5v14M9 19h6') + line('M4.4 12h2M17.6 12h2'), 'x-shape-text view-media-title')
draw(body(rect(5, 3.8, 14, 5.6, 1.8)) + body(rect(3.4, 9.4, 17.2, 10.2, 2.8)) + dot(8, 13) + dot(12, 13) + dot(16, 13) + line('M9 16.4h6'), 'typewriter')
# --- numbers and cells
draw(word('%', height=11), 'percent format-number-percent gnumeric-format-percentage')
draw(COIN, 'format-currency gnumeric-format-accounting taxes-finances')
draw(word('0.0', 11, 9, 7, 1) + line('M14 18h6M16.4 15.6 14 18l2.4 2.4'), 'format-precision-less gnumeric-format-precision-decrease')
draw(word('0.0', 11, 9, 7, 1) + line('M14 18h6M17.6 15.6 20 18l-2.4 2.4'), 'format-precision-more gnumeric-format-precision-increase')
draw(word('10', 7, 11, 7, 1) + word('00', 17, 11, 7, 1) + line('M12.4 15.4l-1 2.4'), 'gnumeric-format-thousand-separator')
_CELL = body(rect(3.6, 4.4, 16.8, 15.2, 2.8))
draw(_CELL + line('M8 13h8M8 16.4h8'), 'gnumeric-format-valign-bottom')
draw(_CELL + line('M8 10.4h8M8 13.6h8'), 'gnumeric-format-valign-center')
draw(_CELL + line('M8 7.8h8M8 16.2h8'), 'gnumeric-format-valign-distributed')
draw(_CELL + line('M8 7.8h8M8 12h8M8 16.2h8'), 'gnumeric-format-valign-justify')
draw(_CELL + line('M8 7.6h8M8 11h8'), 'gnumeric-format-valign-top')
draw(_CELL + line('M7 9h2M11 9h2M15 9h2M7 15h2M11 15h2M15 15h2'), 'gnumeric-format-halign-distributed')
_GHOST = [('sf', rect(4.4, 4.4, 15.2, 15.2, 1.6))]
draw(_GHOST + line('M4.4 17h15.2M4.4 20.2h15.2'), 'gnumeric-format-border-double-bottom')
draw(_GHOST + [('d', rect(4, 17.6, 16, 3, 1))], 'gnumeric-format-border-thick-bottom')
draw(line(rect(4.4, 4.4, 15.2, 15.2, 1.6)) + line(rect(6.4, 6.4, 11.2, 11.2, .8)), 'gnumeric-format-border-thick-outside')
draw(_GHOST + line('M4.4 4.4h15.2M4.4 19.6h15.2'), 'gnumeric-format-border-top-n-bottom')
draw(_GHOST + line('M4.4 4.4h15.2M4.4 17h15.2M4.4 20.2h15.2'), 'gnumeric-format-border-top-n-double-bottom')
draw(_GHOST + line('M4.4 4.4h15.2') + [('d', rect(4, 17.6, 16, 3, 1))], 'gnumeric-format-border-top-n-thick-bottom')
draw(line('M4 4v16M20 4v16M8 12h8M10.4 9.6 8 12l2.4 2.4M13.6 9.6 16 12l-2.4 2.4'), 'gnumeric-column-size adjustcol resizecol')
draw(line('M4 4h16M4 20h16M12 8v8M9.6 10.4 12 8l2.4 2.4M9.6 13.6 12 16l2.4-2.4'), 'gnumeric-row-size adjustrow resizerow mergecell-vertical')
draw(badge(TABLE, 'cross'), 'delete_table gnumeric-autofilter-delete')
draw(badge(TABLE, 'plus'), 'insertcellcopy')
draw(TABLE + dot(12, 14.4, 1.6), 'gnumeric-pivottable')
draw(TABLE + [('f', 'M8.8 5h6.4v14H8.8z')], 'stock_select-column')
draw(TABLE + [('f', 'M3.5 9.6h17v4.8h-17z')], 'stock_select-row')
draw(line('M4.4 6.6h7M7.6 6.6 5.8 18M5.2 11.6h5') + line('M14 9.6l5.6 7M19.6 9.6 14 16.6'), 'gnumeric-formulaguru')
draw(badge(like('extension'), 'plus'), 'gnumeric-component-insert-shaped')
draw(badge(like('link'), 'cross'), 'gnumeric-link-delete')
draw(badge(like('link'), 'up'), 'gnumeric-link-external')
draw(badge(like('link'), 'down'), 'gnumeric-link-internal')
draw(badge(like('edit-comment'), 'cross'), 'delete-comment')
# --- form widgets
draw(line('M5 19 19 5M11.6 5H19v7.4'), 'gnumeric-object-arrow')
draw(body(rect(3.6, 7.6, 16.8, 8.8, 3)) + line('M8.4 12h7.2'), 'gnumeric-object-button insert-button')
draw(like('checkbox-checked'), 'gnumeric-object-checkbox')
draw(ENTRY + line('M13.8 10.8l1.8 2 1.8-2M10.8 7v10'), 'gnumeric-object-combo')
draw(body(rect(5, 4, 14, 16, 2.6)) + line('M8.4 8.4h7.2M8.4 12h7.2M8.4 15.6h7.2'), 'gnumeric-object-list')
draw(body(rect(8.4, 3.6, 7.2, 16.8, 3)) + [('d', rect(10.4, 7, 3.2, 5.4, 1.4))], 'gnumeric-object-scrollbar')
draw(ENTRY + line('M13 7v10M15.2 11l1.6-1.6 1.6 1.6M15.2 13.2l1.6 1.6 1.6-1.6'), 'gnumeric-object-spinbutton')
draw(ENTRY + line('M7.2 10.4v3.2'), 'view-form widget-alternatives')
draw(badge(ENTRY + line('M7.2 10.4v3.2'), 'play'), 'view-form-action')
draw(line('M6.6 4h3.4M6.6 20h3.4M8.3 4v16') + line('M13.4 8h4.4a2.6 2.6 0 0 1 2.6 2.6v2.8a2.6 2.6 0 0 1-2.6 2.6h-4.4'), 'auto-type')
draw(ENTRY + dot(8, 12, 1) + dot(12, 12, 1) + dot(16, 12, 1), 'password-copy')
draw(badge(like('user'), 'right'), 'username-copy im-kick-user')
draw(badge(like('user'), 'cross'), 'im-ban-kick-user')
# --- charts
draw(CHART, 'gnumeric-graphguru labplot-xy-curve linear')
draw(AXES + dot(8, 14.6, 1.3) + dot(11.4, 9.4, 1.3) + dot(14.6, 12.6, 1.3) + dot(18.2, 6.6, 1.3), 'labplot-xy-curve-points')
draw(AXES + line('M7.4 15.4 11 10.6M13 12.4l5.8-5.6'), 'labplot-xy-curve-segments')
draw(CHART + dot(7.4, 15.4, 1.4) + dot(11, 10.8, 1.4) + dot(14, 13.4, 1.4) + dot(18.8, 6.8, 1.4), 'labplot-xy-interpolation-curve labplot-plot-axis-points')
draw(AXES + line('M7 15.6c4-.4 3.6-8.8 11.8-9.4'), 'labplot-xy-equation-curve')
draw(AXES + dot(8, 12.6, 1.2) + dot(12, 13, 1.2) + dot(15, 8.6, 1.2) + line('M7 16 19 6'), 'labplot-xy-fit-curve labplot-xy-smoothing-curve')
draw(AXES + line('M7 12c1.4-6 3-6 4.2 0s2.8 6 4 0 2.6-4.6 3.8-2'), 'labplot-xy-fourier-filter-curve')
draw(AXES + line('M7.6 16.6V13M10.4 16.6V6.4M13.2 16.6v-5M16 16.6v-7M18.8 16.6v-2.4'), 'labplot-xy-fourier-transform-curve')
draw(line('M12 3.6v16.8M3.6 12h16.8M9.8 5.8 12 3.6l2.2 2.2M18.2 9.8l2.2 2.2-2.2 2.2'), 'labplot-xy-plot-two-axes-centered coordinate')
draw(line('M12 3.6v16.8M3.6 12h16.8') + dot(12, 12, 2), 'labplot-xy-plot-two-axes-centered-origin')
draw(line('M5 4v15h15M5 4 3.2 6M5 4l1.8 2M20 19l-2-1.8M20 19l-2 1.8'), 'labplot-xy-plot-two-axes')
draw(line(rect(4.4, 4.4, 15.2, 15.2, 1)) + line('M9.4 19.6v-2M14.6 19.6v-2M4.4 9.4h2M4.4 14.6h2'), 'labplot-xy-plot-four-axes')
draw(line('M3.6 14h16.8M18 11.6l2.4 2.4-2.4 2.4M7 12.4v3.2M11 12.4v3.2M15 12.4v3.2'), 'labplot-axis-horizontal')
draw(line('M10 20.4V3.6M7.6 6 10 3.6 12.4 6M8.4 9h3.2M8.4 13h3.2M8.4 17h3.2'), 'labplot-axis-vertical')
draw(AXES + [('f', 'M7 16.6l4-6 3 3 5-7v10z')] + line('M7 16.6l4-6 3 3 5-7v10z'), 'office-chart-area office-chart-area-stacked')
draw(AXES + [('f', 'M7 16.6l4-6 3 3 5-7v10z')] + line('M7 16.6l4-6 3 3 5-7v10z') + dot(11, 10.6, 1.7), 'office-chart-area-focus-peak-node')
draw(AXES + [('f', 'M7 6h12v10.6H7z')] + line('M7 6h12v10.6H7zM7 13l5-3 7 2'), 'office-chart-area-percentage')
draw(AXES + body(rect(7, 8, 3, 8.6, .8)) + body(rect(11.6, 5, 3, 11.6, .8)) + body(rect(16.2, 10, 3, 6.6, .8)) + line('M7 12.6h3M11.6 10h3M16.2 13.4h3'), 'office-chart-bar-stacked')
draw(AXES + body(rect(7, 5, 3, 11.6, .8)) + body(rect(11.6, 5, 3, 11.6, .8)) + body(rect(16.2, 5, 3, 11.6, .8)) + line('M7 9h3M11.6 12h3M16.2 10h3'), 'office-chart-bar-percentage')
draw(AXES + line('M7.4 15.4l4-4.6 2.4 2') + line('M13.8 12.8l5.4-6', 'sd'), 'office-chart-line-forecast')
draw(AXES + line('M7.4 15.6l4-3 3 1.4 4.6-4M7.4 10.6l4-3 3 1.4 4.6-4'), 'office-chart-line-stacked')
draw(AXES + line('M7 5.6h12M7.4 13.6l4-3 3 1.4 4.6-3'), 'office-chart-line-percentage')
draw(body(circle(12, 12, 8.4)) + line('M12 12V3.6M12 12l6.6 5'), 'office-chart-pie')
draw(body(circle(12, 12, 8.4)) + line(circle(12, 12, 3.2)) + line('M12 8.8V3.6M14.6 14l4 3'), 'office-chart-ring')
draw(line(circle(12, 12, 8.4)) + body('M12 6l4.4 4-1.4 5.6-5.2-.6L7 10.4z') + dot(12, 12, 1), 'office-chart-polar office-chart-polar-stacked')
draw(AXES + body(circle(9.6, 13.4, 2.2)) + body(circle(15.6, 8, 3)), 'skg-chart-bubble')
draw(PAGE + line('M8.6 17v-2.6M12 17v-5M15.4 17v-3.6'), 'office-report')
draw(AXES + line('M7 15.4h2.4v-7h3v4h3V6.4h3.4v9') , 'view-object-histogram-logarithmic')
draw(SHEET, 'labplot-workbook')
draw(badge(SHEET, 'plus'), 'labplot-workbook-new')
draw(badge(TABLE, 'plus'), 'labplot-spreadsheet-new')
_MATRIX = line('M7 4.4H4.6v15.2H7M17 4.4h2.4v15.2H17') + [_part for _x in (8.8, 12, 15.2) for _y in (8, 12, 16) for _part in dot(_x, _y, 1)]
draw(_MATRIX, 'labplot-matrix')
draw(badge(_MATRIX, 'plus'), 'labplot-matrix-new')
draw(FRAME_CHART := body(FRAME) + line('M7 15.6l3.4-4 2.8 2 3.8-5'), 'labplot-worksheet')
draw(badge(FRAME_CHART, 'plus'), 'labplot-worksheet-new')
draw(body(FRAME) + line('M12 4.5v15M3.5 12h17'), 'labplot-editgrid')
draw(body(FRAME) + line('M9.2 4.5v15M14.8 4.5v15'), 'labplot-edithlayout')
draw(body(FRAME) + line('M3.5 9.5h17M3.5 14.5h17'), 'labplot-editvlayout')
draw(body(FRAME) + line('M9.4 9.4l5.2 5.2M14.6 9.4l-5.2 5.2'), 'labplot-editbreaklayout')
for _path, _rep in (('M12 4v9M8.6 9.8 12 13.2l3.4-3.4', 'labplot-shift-down-y'), ('M12 14V5M8.6 8 12 4.6 15.4 8', 'labplot-shift-up-y')):
    draw(line(_path + 'M4.4 18.6c2.4-3 4.8-3 7.6 0s5.2 3 7.6 0'), _rep)
for _path, _rep in (('M20 7h-9M14.2 3.8 11 7l3.2 3.2', 'labplot-shift-left-x'), ('M4 7h9M9.8 3.8 13 7l-3.2 3.2', 'labplot-shift-right-x')):
    draw(line(_path + 'M4.4 17.6c2.4-4 4.8-4 7.6 0s5.2 4 7.6 0'), _rep)
_GLASS = line(circle(10.4, 10.4, 6.6)) + line('M15.4 15.4l5 5')
for _digit in '12345':
    draw(_GLASS + word(_digit, 10.4, 10.4, 5.6), 'labplot-%sx-zoom' % _digit)
_WIDE, _TALL = 'M3.6 20h10M5.6 18l-2 2 2 2M11.6 18l2 2-2 2', 'M20 3.6v10M18 5.6l2-2 2 2M18 11.6l2 2 2-2'
_LENS = line(circle(10, 9.4, 5.8)) + line('M14.4 13.8l5 5')
draw(_LENS + line('M10 7v4.8M7.6 9.4h4.8') + line('M3.8 20h8M5.4 18.4 3.8 20l1.6 1.6M10.2 18.4l1.6 1.6-1.6 1.6'), 'labplot-zoom-in-x x-zoom-in')
draw(_LENS + line('M7.6 9.4h4.8') + line('M3.8 20h8M5.4 18.4 3.8 20l1.6 1.6M10.2 18.4l1.6 1.6-1.6 1.6'), 'labplot-zoom-out-x')
draw(_LENS + line('M10 7v4.8M7.6 9.4h4.8') + line('M20 3.6v8M18.4 5.2 20 3.6l1.6 1.6M18.4 10l1.6 1.6 1.6-1.6'), 'labplot-zoom-in-y y-zoom-in')
draw(_LENS + line('M7.6 9.4h4.8') + line('M20 3.6v8M18.4 5.2 20 3.6l1.6 1.6M18.4 10l1.6 1.6 1.6-1.6'), 'labplot-zoom-out-y y-zoom-out')
# --- pictures
SUN = body(circle(12, 12, 4)) + line('M12 3.6v2M12 18.4v2M3.6 12h2M18.4 12h2M6.1 6.1l1.4 1.4M16.5 16.5l1.4 1.4M17.9 6.1l-1.4 1.4M7.5 16.5l-1.4 1.4')
HALF = line(circle(12, 12, 8.4)) + line('M12 3.6a8.4 8.4 0 0 1 0 16.8z', 'd')
_SLIDERS = lambda label: word(label, 6.4, 12, 8) + line('M11 7h9.4M11 12h9.4M11 17h9.4') + dot(17, 7, 1.7) + dot(13.4, 12, 1.7) + dot(16, 17, 1.7)
draw(body(FRAME) + line('M6.6 16.4c6-.4 4.8-8.4 10.8-8.8') + dot(12, 12, 1.5), 'adjustcurves')
draw(_SLIDERS('H'), 'adjusthsl')
draw(line('M4 17h16') + body('M5 14c2-7 3.6-7.6 5.4-3s3.6-6 8.6 3z') + dot(5.4, 19.6, 1.2) + dot(12, 19.6, 1.2) + dot(18.6, 19.6, 1.2), 'adjustlevels')
draw(_SLIDERS('C'), 'adjustrgb channelmixer image-adjust')
draw(HALF, 'contrast bwtonal')
draw(tile(HALF_SMALL := line(circle(12, 12, 4.4)) + line('M12 7.6a4.4 4.4 0 0 1 0 8.8z', 'd')), 'color-mode-black-white color-mode-invert-image')
draw(tile(word('A', height=8)), 'color-mode-invert-text')
draw(like('paint-swatch'), 'colorfx colormanagement pattern')
_DROPS = body(circle(12, 8.8, 4.8)) + body(circle(8.6, 14.8, 4.8)) + body(circle(15.4, 14.8, 4.8))
draw(_DROPS, 'color-profile')
draw(badge(_DROPS, 'minus'), 'color-mode-hue-shift-negative')
draw(badge(_DROPS, 'plus'), 'color-mode-hue-shift-positive')
draw(tile(word('R', height=8)), 'colors-chromared')
draw(tile(word('G', height=8)), 'colors-chromagreen')
draw(tile(word('B', height=8)), 'colors-chromablue')
draw(tile(word('Y', height=8)), 'colors-luma')
draw(tile(word('16', height=7)), 'depth8to16')
draw(tile(word('8', height=8)), 'depth16to8')
draw(tile(word('WB', height=6)), 'whitebalance')
draw(SUN + word('+', 19.4, 19.4, 5), 'overexposure')
draw(SUN + word('-', 19.4, 19.4, 5), 'underexposure')
draw(body(FRAME) + line(circle(12, 12, 4.6)) + dot(6.4, 7.4, .9) + dot(17.6, 7.4, .9) + dot(6.4, 16.6, .9) + dot(17.6, 16.6, .9), 'antivignetting')
draw(body('M12 3.8c3.6 4.4 5.6 7.4 5.6 10a5.6 5.6 0 0 1-11.2 0c0-2.6 2-5.6 5.6-10z') + line('M9.4 14.2a2.8 2.8 0 0 0 2.4 2.6'), 'blurfx')
draw(line('M3.6 7.6c2.8-3 5.6-3 8.4 0s5.6 3 8.4 0M3.6 12c2.8-3 5.6-3 8.4 0s5.6 3 8.4 0M3.6 16.4c2.8-3 5.6-3 8.4 0s5.6 3 8.4 0'), 'distortionfx')
draw(body('M4 18.4 12 5.6l8 12.8z') + line('M12 5.6v12.8'), 'embosstool')
draw(body(FRAME) + [_part for _x, _y in ((7, 8), (10.6, 9.6), (14, 7.6), (17, 10), (8, 12.6), (12, 13), (16, 14), (9.6, 16.4), (13.6, 16.6), (6.4, 15.4)) for _part in dot(_x, _y, .8)], 'filmgrain')
draw(line('M12 3.6v5M12 15.4v5M3.6 12h5M15.4 12h5') + dot(12, 12, 2), 'hotpixels')
draw(body(circle(12, 12, 8.4)) + line(circle(12, 12, 4.6)) + line('M9.6 11.4a2.6 2.6 0 0 1 2-1.8'), 'lensautofix')
draw(line('M6 4.4c-2 5-2 10.2 0 15.2M18 4.4c2 5 2 10.2 0 15.2M6 4.4c4 1.4 8 1.4 12 0M6 19.6c4-1.4 8-1.4 12 0M12 5.4v13.2M4.6 12h14.8'), 'lensdistortion')
draw(like('draw-brush') + dot(18.6, 18, 1.4), 'oilpaint')
draw(line('M7.4 5h9.2l3.8 14H3.6zM6.2 9.6h11.6M5 14.2h14M12 5v14'), 'perspective')
draw(badge(like('insert-image'), 'turn'), 'restoration')
draw(badge(like('insert-image'), 'star'), 'tool_imageeffects')
draw(badge(like('insert-image'), 'pencil'), 'bitmap-trace pixelart-trace')
draw(body(FRAME) + [('d', rect(6, 7, 4, 4, .8)), ('d', rect(14, 7, 4, 4, .8)), ('d', rect(10, 11, 4, 4, .8))], 'paper-color')
draw(line(rect(4, 4, 16, 16, 3), 'sd'), 'inpainting')
draw(line(circle(12, 12, 8), 'sd'), 'step_object_Particle')
_FACE = line(circle(12, 10.4, 4.2)) + line('M4 8V6.4A2.4 2.4 0 0 1 6.4 4H8M16 4h1.6A2.4 2.4 0 0 1 20 6.4V8M20 16v1.6a2.4 2.4 0 0 1-2.4 2.4H16M8 20H6.4A2.4 2.4 0 0 1 4 17.6V16')
draw(_FACE + line('M9 17.4c2-1.6 4-1.6 6 0'), 'edit-image-face-detect edit-image-face-show')
draw(_FACE + line('M12 15.6v4M10 17.6h4'), 'edit-image-face-add')
draw(_FACE + line('M9.6 17l1.8 1.8 3.4-3.6'), 'edit-image-face-recognize')
draw(badge(like('draw-eraser'), 'dot'), 'tool_color_eraser')
draw(like('draw-line'), 'tool_line')
draw(body(PAGE_OUTLINE) + line('M8 14l2.8 2.8L16.4 11'), 'preflight-verifier')
draw(body(rect(3.6, 7.4, 16.8, 9.2, 2)) + line('M7 7.4v3M10.4 7.4v3.8M13.8 7.4v3M17.2 7.4v3.8'), 'kruler-north')
draw(body(rect(3.6, 7.4, 16.8, 9.2, 2)) + line('M7 16.6v-3M10.4 16.6v-3.8M13.8 16.6v-3M17.2 16.6v-3.8'), 'kruler-south')
draw(body(rect(7.4, 3.6, 9.2, 16.8, 2)) + line('M16.6 7h-3M16.6 10.4h-3.8M16.6 13.8h-3M16.6 17.2h-3.8'), 'kruler-east')
draw(body(rect(7.4, 3.6, 9.2, 16.8, 2)) + line('M7.4 7h3M7.4 10.4h3.8M7.4 13.8h3M7.4 17.2h3.8'), 'kruler-west')
draw(line('M4 8 20 16M4 12l12 6M8 6l12 6M4 16 20 8M4 12l12-6M8 18l12-6'), 'grid-axonometric')
draw(line('M9 3.6v16.8', 'sd') + line('M3.6 9h16.8', 'sd') + body(rect(12, 12, 7, 7, 1.6)), 'show-guides')
draw(line('M6 6h12v12H6z') + dot(6, 6, 1.9) + dot(18, 6, 1.9) + dot(18, 18, 1.9) + dot(6, 18, 1.9), 'show-node-handles bordertool')
draw(line('M4.4 18c1-9 4.4-12.6 7.6-8.4s6 1.6 7.6-4'), 'show-path-outline pathshape')
draw(body(FRAME) + line('M7 15c1.6-5 3.4-5 5 0s3.4 1 5-5'), 'backgroundtool')
draw(body('M12 6.4c1.6-3.4 6-2.6 6 .8 3 1 2.6 5.6-.8 5.8.8 3.4-3.2 5.4-5.2 2.8-2 2.6-6 .6-5.2-2.8-3.4-.2-3.8-4.8-.8-5.8 0-3.4 4.4-4.2 6-.8z') + line(circle(12, 11, 2.2)) + line('M12 16v4.6'), 'flower-shape')
draw(body('M9 4h6v5h5v6h-5v5H9v-5H4V9h5z'), 'cross-shape')
draw(body('M8 4.8h8l4.4 7.2L16 19.2H8L3.6 12z'), 'hexagon-shape')
draw(line('M4 6.4h16M4 17.6h16', 'sd') + line('M12 4v4.4M10 6.6l2 2 2-2M12 20v-4.4M10 17.4l2-2 2 2'), 'trim-margins')
draw(line(rect(6, 6, 12, 12, 2), 'sd') + line('M3.6 3.6 7 7M20.4 3.6 17 7M3.6 20.4 7 17M20.4 20.4 17 17'), 'trim-to-selection bboxnext')
draw(line(rect(6, 6, 12, 12, 2), 'sd') + line('M14 9.4 11 12l3 2.6'), 'bboxprev')

# --- presentations and video
draw(body(rect(3.4, 5, 17.2, 11.6, 2.4)) + line('M12 16.6v3M8.6 19.6h6.8M9.4 10.8h5M12.4 8.6l2.2 2.2-2.2 2.2'), 'animation-stage auto-transition')
draw(star_line := line('M11 5l1.8 4 4.4.4-3.3 2.9 1 4.3L11 14.4l-3.9 2.2 1-4.3-3.3-2.9 4.4-.4z') + line('M17.6 15l2.8 2.8M19.4 12.6h1.8M15.4 17.6v2.6'), 'entrance_animations')
draw(line('M11 5l1.8 4 4.4.4-3.3 2.9 1 4.3L11 14.4l-3.9 2.2 1-4.3-3.3-2.9 4.4-.4z') + line('M16.6 16.6l4 4M20.6 16.6l-4 4'), 'exit_animations')
draw(line('M4 17c3-9 8-1 11-7') + body(circle(17.4, 7, 2.6)) + dot(4, 17, 1.5), 'motion_path_animations')
draw(badge(body(rect(3.4, 5, 17.2, 11.6, 2.4)) + line('M12 16.6v3M8.6 19.6h6.8'), 'pencil'), 'edit_animation')
draw(body(rect(4, 6, 16, 12, 2.6)) + line('M10.4 9.4l4 2.6-4 2.6z'), 'videoclip-amarok')
draw(quiet(LAYERS), 'composite-track-off')
draw(LAYERS, 'composite-track-on')
draw(badge(LAYERS, 'eye'), 'composite-track-preview')
_TRACK = line('M3.6 18.4h16.8')
draw(_TRACK + body(rect(8, 9, 8, 5.4, 1.4)) + line('M12 9V3.6M9.8 5.8 12 3.6l2.2 2.2'), 'timeline-extract timeline-lift')
draw(_TRACK + line('M4 9.6h3.4M16.6 9.6H20M4 14.4h3.4M16.6 14.4H20') + line('M12 3.6v10.8M9.4 11.8l2.6 2.6 2.6-2.6'), 'timeline-insert')
draw(_TRACK + body(rect(4, 10.6, 16, 4.4, 1.4)) + line('M12 3.2v5M9.8 6 12 8.2 14.2 6'), 'timeline-overwrite')
draw(line('M5 5v14M19 5v14M8.4 12h7.2M10.4 9.8 8.2 12l2.2 2.2M13.6 9.8l2.2 2.2-2.2 2.2'), 'timeline-use-zone-on')
draw(quiet(line('M5 5v14M19 5v14M8.4 12h7.2')), 'timeline-use-zone-off')
draw(line('M8 5H5v14h3M11 12h8M15.8 8.8 19 12l-3.2 3.2'), 'zone-in')
draw(line('M16 5h3v14h-3M13 12H5M8.2 8.8 5 12l3.2 3.2'), 'zone-out')
_PREVIEW = body(rect(3.4, 5, 17.2, 10, 2.2)) + line('M10.4 7.8l3.8 2.2-3.8 2.2z')
draw(badge(_PREVIEW, 'plus'), 'preview-add-zone')
draw(badge(_PREVIEW, 'minus'), 'preview-remove-zone')
draw(badge(_PREVIEW, 'cross'), 'preview-remove-all')
draw(_PREVIEW + line('M4 19h16'), 'preview-render-on')
draw(quiet(_PREVIEW + line('M4 19h16')), 'preview-render-off')
draw(badge(FILMSTRIP, 'star'), 'show-all-effects')
draw(badge(CHIP, 'star'), 'show-gpu-effects')
draw(line('M12 3.6v16.8') + line('M9.4 7.4 4.8 12l4.6 4.6M14.6 7.4l4.6 4.6-4.6 4.6'), 'split')
draw(BOOK + line('M15 9.6h2.4M15 12.4h2.4'), 'story-editor kmouth-phrasebook')
draw(badge(BOOK, 'plus'), 'journal-new kmouth-phresebook-new')
draw(BOOK, 'view-pim-journal view-catalog')
# --- arrows and moves
_CORNERS = 'M4 8V4h4M20 8V4h-4M4 16v4h4M20 16v4h-4'
for _rep, _path in {'all': 'M12 3.8v16.4M3.8 12h16.4M9.8 6 12 3.8 14.2 6M9.8 18l2.2 2.2 2.2-2.2M6 9.8 3.8 12 6 14.2M18 9.8l2.2 2.2-2.2 2.2',
                    'down': 'M12 4.4v15.2M6.8 14.4 12 19.6l5.2-5.2', 'up': 'M12 19.6V4.4M6.8 9.6 12 4.4l5.2 5.2', 'left': 'M19.6 12H4.4M9.6 6.8 4.4 12l5.2 5.2',
                    'right': 'M4.4 12h15.2M14.4 6.8l5.2 5.2-5.2 5.2', 'horizontal': 'M4.4 12h15.2M8 8.4 4.4 12 8 15.6M16 8.4l3.6 3.6-3.6 3.6',
                    'vertical': 'M12 4.4v15.2M8.4 8 12 4.4 15.6 8M8.4 16l3.6 3.6 3.6-3.6'}.items():
    draw(line(_path) + dot(12, 12, 2.2), 'escape-direction-'+_rep)
draw(line('M19.4 9.6A8 8 0 0 0 5 8.4M4.6 14.4A8 8 0 0 0 19 15.6M5 4.4v4h4M19 19.6v-4h-4') + dot(12, 12, 1.8), 'exchange-positions-clockwise start-over')
draw(line('M12 3.6v16.8M7.6 8 12 3.6 16.4 8M7.6 16l4.4 4.4 4.4-4.4'), 'handle-sort')
draw(line('M18 5v14M18 12H5M10 7l-5 5 5 5'), 'kr_setjumpback')
draw(PAGES + line('M7.6 13h5.6M7.6 16h5.6'), 'drag-surface')
_BOTH = body(rect(3.4, 5, 6.8, 14, 1.8)) + body(rect(13.8, 5, 6.8, 14, 1.8))
draw(_BOTH + line('M5.4 9h2.8M5.4 12h2.8M15.8 9h2.8M15.8 15h2.8'), 'kr_comparedirs rabbitvcs-compare vcs-diff-cvs-cervisia')
draw(_BOTH + line('M11 12h2'), 'document-equal')
draw([('f', rect(3.4, 5, 6.8, 14, 1.8))] + _BOTH + line('M5.4 12h2.8'), 'document-compareleft')
draw([('f', rect(13.8, 5, 6.8, 14, 1.8))] + _BOTH + line('M15.8 12h2.8'), 'document-compareright')
draw(line('M5 9h14M5 15h14M16 4.6 8 19.4'), 'document-unequal')
draw(quiet(like('folder-sync')), 'kr_syncbrowse_off')
draw(body(circle(12, 12, 8.4)) + line('M12 12V3.6M12 12h8.4M12 12l-6 6'), 'kr_diskusage')
draw(badge(like('document-new'), 'turn'), 'document-replace')
draw(badge(like('archive'), 'eye'), 'document-preview-archive')
draw(badge(DRIVE, 'up'), 'backup')
draw(badge(like('edit-download'), 'clock'), 'download-later')
draw(badge(like('window-new'), 'dot'), 'fitmanual')
draw(line('M4 7.4h16M4 12h16M4 16.6h16') + dot(8, 7.4, 1.7) + dot(15.4, 12, 1.7) + dot(10, 16.6, 1.7), 'dialog-input-devices')
# --- people, music and media
draw(line('M4.6 6h2l2 9.4h8.2l2-6.6H8') + dot(9.6, 18.8, 1.4) + dot(16, 18.8, 1.4), 'amarok_cart_view')
draw(placed(line('M4.6 6h2l2 9.4h8.2l2-6.6H8') + dot(9.6, 18.8, 1.4) + dot(16, 18.8, 1.4), .8, 0, 3.4) + line('M19 3.4v5M16.5 5.9h5'), 'amarok_cart_add')
draw(placed(line('M4.6 6h2l2 9.4h8.2l2-6.6H8') + dot(9.6, 18.8, 1.4) + dot(16, 18.8, 1.4), .8, 0, 3.4) + line('M16.5 5.9h5'), 'amarok_cart_remove')
draw(line('M4 6h9M4 10.6h7M4 15.2h5') + small(like('audio-x-generic'), 16, 14.4, .66), 'amarok_lyrics')
draw(line('M5 19v-6M9.7 19V8M14.4 19v-8M19 19V5'), 'amarok_playcount')
draw(PLATTER, 'filename-album-amarok media-album-track')
draw(badge(PLATTER, 'turn'), 'media-album-repeat-amarok')
draw(badge(PLATTER, 'query'), 'media-random-albums-amarok')
draw(badge(like('audio-x-generic'), 'query'), 'media-random-tracks-amarok')
draw(badge(like('audio-x-generic'), 'eye'), 'media-track-show-active')
draw(like('audio-x-generic'), 'filename-title-amarok filename-filetype-amarok')
draw(line(circle(12, 9.6, 2.4)) + line('M12 14v6M7.8 14.6a6.6 6.6 0 1 1 8.4 0M5 17.6a10.4 10.4 0 0 1-1.2-2.4M19 17.6a10.4 10.4 0 0 0 1.2-2.4'), 'podcast-amarok')
draw(word('&', 12, 12, 10) if '&' in LETTERS else line('M18.4 19 8.8 8.2a2.6 2.6 0 1 1 4.6-.4c-.6 1.8-6.6 3.2-6.6 7a3.8 3.8 0 0 0 4 4c3.6 0 6-3 6.4-6.2'), 'filename-and-amarok')
draw(line('M4.4 16.4a8.4 8.4 0 1 1 15.2 0') + line('M12 14l4-4.6') + dot(12, 14, 1.6), 'filename-bpm-amarok')
draw(like('user') + small(like('audio-x-generic'), 18.6, 6.4, 0.42), 'filename-composer-amarok')
draw(line('M10 3.8 7.4 20.2M16.6 3.8 14 20.2M4.6 9h15.4M4 15h15.4'), 'filename-discnumber-amarok')
draw(line('M12 4v16', 'sd'), 'filename-divider')
draw(dot(12, 17, 2), 'filename-dot-amarok')
draw(line('M6 12h12'), 'dashboard-show')
draw(line('M16 4.4 8 19.6'), 'filename-slash-amarok')
draw(line('M5 10v5h14v-5'), 'filename-space-amarok')
draw(line('M5 18h14'), 'filename-underscore-amarok')
draw(HOURGLASS, 'filename-group-length')
draw(line('M4 7h10M4 12h10M4 17h6') + small(like('audio-x-generic'), 17, 15.6, .56), 'filename-group-tracks')
draw(word('A', 8, 12, 9) + line('M15 8h5M15 12h5M15 16h5'), 'filename-initial-amarok')
draw(line('M4 9.4v5.2M7.2 6v12M10.4 8.6v6.8M13.6 4.4v15.2M16.8 7.6v8.8M20 10v4'), 'filename-moodbar filename-sample-rate')
draw(badge(like('user'), 'star'), 'lastfm-personal')
draw(PEOPLE, 'lastfm-neighbour')
draw(badge(like('tag'), 'star'), 'lastfm-tag')
draw(like('audio-x-generic'), 'lilypond')
draw(line('M4 6h16M4 9.6h16M4 13.2h16M4 16.8h16') + dot(8.6, 15, 1.7) + dot(15.4, 9.6, 1.7), 'minuet-scales')
draw(line('M4 6h16M4 10h16M4 14h16M4 18h16') + dot(12, 8, 1.7) + dot(12, 12, 1.7) + dot(12, 16, 1.7), 'minuet-chords')
draw(line('M4 6h16M4 10h16M4 14h16M4 18h16') + dot(9, 16, 1.7) + dot(15, 8, 1.7), 'minuet-intervals')
draw(line('M6 17V6M18 17V6M6 6h12M6 9.4h12') + dot(4.6, 17.4, 2) + dot(16.6, 17.4, 2), 'minuet-rhythms')
draw(badge(PLATTER, 'down'), 'media-write-cd')
draw(badge(PLATTER, 'up'), 'tools-rip-video-cd tools-rip-video-dvd')
draw(placed(PLATTER, .8, -.6, -.6) + body('M17.4 12.6c2.2 2.4 3.4 4 3.4 5.4a3.2 3.2 0 0 1-6.4 0c0-1 .5-1.8 1.2-2.6l.7 1.2z'), 'tools-media-optical-burn stock_xfburn-format-dvdrw')
draw(placed(PLATTER, .72, 0, 0) + line('M20.4 11a7.4 7.4 0 0 1-9.4 9.4'), 'stock_xfburn-data-copy')
draw(badge(DRIVE, 'plus'), 'media-mount')
draw(badge(like('audio-x-generic'), 'up'), 'upload-media')
_WATCH = body(circle(12, 13, 7.4)) + line('M10 3.4h4M12 3.4v2.2M18 6.4l1.4 1.4')
draw(_WATCH + line('M12 9v4l2.6 1.6'), 'chronometer')
draw(_WATCH + line('M10.4 10.6v4.8M13.6 10.6v4.8'), 'chronometer-pause')
draw(_WATCH + line('M10.6 10l4.2 3-4.2 3z', 'd'), 'chronometer-start')
draw(body('M9.4 4h5.2l-.8 6.4h-3.6zM10.2 10.4h3.6V18a1.8 1.8 0 0 1-3.6 0z') + line('M8.4 4h7.2M12 13v1.6'), 'flashlight-off')
draw(body('M9.4 9h5.2l-.8 5h-3.6zM10.2 14h3.6v5a1.8 1.8 0 0 1-3.6 0z') + line('M12 3.4v2.4M6.4 5l1.6 1.8M17.6 5 16 6.8'), 'flashlight-on')
# --- messaging and accounts
for _letter, _rep in {'A': 'im-aim', 'F': 'im-facebook', 'GG': 'im-gadugadu', 'G': 'im-google', 'T': 'im-google-talk', 'IC': 'im-icq', 'I': 'im-identi.ca', 'M': 'im-msn', 'Q': 'im-qq', 'S': 'im-skype', 'X': 'im-twitter', 'Y': 'im-yahoo'}.items():
    draw(CHAT + word(_letter, 12, 10.4, 6), _rep)
draw(body(rect(3.4, 6, 17.2, 12, 3.6)) + line('M10.4 9.4l4.4 2.6-4.4 2.6z', 'd'), 'im-youtube')
draw(line('M9.6 5 8 19M16 5l-1.6 14M5 9.4h14.4M4.6 14.6H19'), 'irc-channel-active')
draw(quiet(line('M9.6 5 8 19M16 5l-1.6 14M5 9.4h14.4M4.6 14.6H19')), 'irc-channel-inactive')
draw(badge(like('user'), 'star'), 'irc-operator')
draw(badge(like('user'), 'minus'), 'irc-remove-operator')
draw(badge(like('user'), 'wave'), 'irc-voice')
draw(quiet(like('user')), 'irc-unvoice')
draw(badge(like('insert-emoticon'), 'plus'), 'smiley-add')
draw(badge(CHAT, 'plus'), 'kmouth-phrase-new')
draw(badge(like('mail-message'), 'right'), 'mail-forwarded-replied')
draw(badge(like('mail-message'), 'tick'), 'mail-mark-task')
draw(badge(like('mail-message'), 'lock'), 'mail-encrypted-part')
draw(badge(like('mail-message'), 'star'), 'mail-tagged')
draw(badge(like('mail-message'), 'eye'), 'mail-thread-watch')
draw(badge(like('mail-message'), 'pencil'), 'mail-signed-part')
draw(badge(like('mail-message'), 'query'), 'mail-signature-unknown')
draw(badge(like('document-sign'), 'tick'), 'mail-signed-verified mail-signed-fully')
draw(badge(like('mail-message'), 'gear'), 'stock_mail-filters-apply')
_CALENDAR = like('office-calendar')
draw(badge(_CALENDAR, 'left'), 'mail-meeting-request-reply')
draw(badge(_CALENDAR, 'query'), 'meeting-participant-no-response')
draw(badge(_CALENDAR, 'right'), 'meeting-participant-request-response')
draw(badge(_CALENDAR, 'star'), 'upcomingevents-amarok')
draw(badge(_CALENDAR, 'plus'), 'resource-calendar-insert')
draw(badge(_CALENDAR, 'link'), 'resource-calendar-child')
draw(badge(_CALENDAR, 'down'), 'resource-calendar-child-insert')
draw(badge(PEOPLE, 'plus'), 'resource-group-new')
draw(like('user') + line('M19 8.4v7.2M16.8 13.4l2.2 2.2 2.2-2.2'), 'sort-presence')
draw(body(circle(7, 12, 2.6)) + body(circle(17, 6.6, 2.6)) + body(circle(17, 17.4, 2.6)) + line('M9.4 10.8l5.2-3M9.4 13.2l5.2 3'), 'stock_shared-by-me')
draw(quiet(like('application-rss+xml')), 'news-unsubscribe')
draw(badge(like('application-rss+xml'), 'plus'), 'feed-subscribe')
# --- games, flags and sky
_FLAG = 'M5.8 20.4V4.6c4-2 7.2 1.6 12.4 0v8.8c-5.2 1.6-8.4-2-12.4 0'
draw(body(_FLAG, 'n'), 'flag-red')
draw([('f', _FLAG)]*3 + line(_FLAG), 'flag-green')
draw(body(_FLAG) + line('M9.4 9.4h5'), 'flag-blue')
draw(body(_FLAG) + line('M12 7v2.6M12 11.4h.01'), 'flag-yellow')
draw(line(_FLAG) + line('M5.8 4.6c4-2 7.2 1.6 12.4 0v8.8c-5.2 1.6-8.4-2-12.4 0z', 'd'), 'flag-black')
_CUP = body('M7.4 4h9.2v5.4a4.6 4.6 0 0 1-9.2 0z') + line('M7.4 5.8H4.2c0 3 1 4.6 3.4 4.8M16.6 5.8h3.2c0 3-1 4.6-3.4 4.8M12 14v3.6M8.4 20h7.2M9.4 20c0-1.6 1-2.4 2.6-2.4s2.6.8 2.6 2.4')
draw(_CUP, 'games-highscores')
draw(body(circle(12, 9.4, 5.4)) + line('M9 13.8 7.6 20.4l4.4-2.2 4.4 2.2-1.4-6.6'), 'approved')
draw(line('M4 18.4c2-4 4-4 5.4-.6s3-9 5-9 3 4.4 5.6 4.4') + dot(20, 5.4, 1.4), 'games-difficult')
draw(body(rect(4, 4, 7, 7, 1.8)) + body(rect(13, 4, 7, 7, 1.8)) + body(rect(4, 13, 7, 7, 1.8)) + line(rect(13, 13, 7, 7, 1.8), 'sd'), 'games-config-tiles')
draw(body(circle(12, 12, 8.4)) + line('M8.6 12.4l2.4 2.4 4.4-5'), 'games-solve')
draw(PLANET, 'kstars_planets')
draw(EARTH, 'kstars_xplanet map-globe')
_SKY = dot(5.6, 16.4, 1.4) + dot(9.4, 8, 1.4) + dot(15, 10.6, 1.4) + dot(18.6, 5.4, 1.4)
draw(_SKY + line('M5.6 16.4l3.8-8.4 5.6 2.6 3.6-5.2'), 'kstars_clines')
draw(_SKY + line('M5.6 16.4l3.8-8.4 5.6 2.6 3.6-5.2') + word('A', 16.8, 17, 5), 'kstars_cnames')
draw(_SKY + line('M4 19.4V5.6l9-2 7.4 3v11l-6 3z', 'sd'), 'kstars_cbound')
draw(body('M5 9.6c3-5 8-5.4 10.6-2.6l3.8-1-1 4c1 4.6-2.4 8.6-6.6 8.6-3.6 0-6.8-3.2-6.8-9z') + dot(14.4, 10.4, 1.1), 'kstars_constellationart')
draw(line('M12 12c0-2 3-2 3 .4 0 3-5.6 3.4-6 0C8.6 7.6 16 7 17.8 11.6 M12 12c0 2-3 2-3-.4', 's') + dot(5, 6, 1) + dot(19, 18, 1), 'kstars_deepsky')
draw(line('M4 13.6 15 6l2.6 4L6.2 16.8zM17.8 9.4l2.4-1.4-2-3-2.4 1.4M11 14.4 8 20.4M12 14l3.4 6.4'), 'kstars_ekos')
draw(body(FRAME) + line(SPARK_SMALL := 'M12 7.4l1.2 3.4 3.4 1.2-3.4 1.2L12 16.6l-1.2-3.4L7.4 12l3.4-1.2z'), 'kstars_fitsviewer')
draw(line(circle(12, 12, 8.4)) + line('M3.6 12h16.8M12 3.6c-5 5-5 11.8 0 16.8M12 3.6c5 5 5 11.8 0 16.8'), 'kstars_grid')
draw(line('M3.6 17.4h16.8M12 17.4V5M12 17.4C7.6 15 5.6 11 5.6 7.4M12 17.4c4.4-2.4 6.4-6.4 6.4-10M4.4 12.6c5 1.4 10.2 1.4 15.2 0'), 'kstars_hgrid')
draw(line('M3.6 16.4h16.8') + body('M6.6 16.4a5.4 5.4 0 0 1 10.8 0z') + line('M12 5v2.4M4.8 8.8l1.8 1.6M19.2 8.8l-1.8 1.6M8 20h8'), 'kstars_horizon')
draw(body(rect(4, 13, 16, 6.4, 2)) + dot(8, 16.2) + line('M12 16.2h4.4M12 13V9.4M8.8 8a4.4 4.4 0 0 1 6.4 0M6.4 5.4a8 8 0 0 1 11.2 0'), 'kstars_indi')
draw(line('M4 18c1-7 6-12.6 16-13.4M8.4 19.4C9.4 14.6 13 10.6 20 9.6', 's') + dot(9.4, 12, 1) + dot(13.6, 8.6, .9) + dot(14, 14.2, .9) + dot(6.4, 7, .9), 'kstars_mw')
draw(body('M10 8.4 15.6 14l-1.6 1.6L8.4 10z') + line('M4 8.6 8.6 4M20 15.4 15.4 20M5.6 5.6l3.8 3.8M18.4 18.4l-3.8-3.8M4.6 14.4a6 6 0 0 0 5 5'), 'kstars_satellites')
draw(body(circle(12, 12, 3)) + line('M12 3.4v3.4M12 17.2v3.4M3.4 12h3.4M17.2 12h3.4M6 6l2.4 2.4M15.6 15.6 18 18M18 6l-2.4 2.4M8.4 15.6 6 18'), 'kstars_supernovae black_sum')
draw(body(rect(3.6, 6, 16.8, 12, 1.4)) + line('M3.6 12h16.8M9.2 6v12M14.8 6v12'), 'map-flat')
draw(body('M12 4.4 21 18.4H3z') + line('M12 4.4v14M7.4 18.4 12 4.4M16.6 18.4 12 4.4M7.6 11.4h8.8'), 'map-gnomonic')
draw(body(rect(5, 3.6, 14, 16.8, 1.4)) + line('M5 7h14M5 10.4h14M5 13.6h14M5 17h14M12 3.6v16.8'), 'map-mercator')
draw(line('M4 12h3l2-6 3 12 3-9 1.6 3H20'), 'earthquake')
draw(body('M12 3.6l5 5-5 5-5-5z') + line('M12 13.6v6.8'), 'milestone')
# --- physics (Step)
_BALL = lambda x, y, r=2.6: body(circle(x, y, r))
draw(_BALL(12, 6, 2.4) + line('M12 8.4V20M5 14.4c.6 3.6 3.2 5.6 7 5.6s6.4-2 7-5.6M8.6 11.6h6.8'), 'anchor')
draw(_BALL(12, 12, 5) + line('M12 9.8v4.4M9.8 12h4.4'), 'step_object_ChargedParticle')
draw(_BALL(12, 12, 2.4) + line('M19.8 10.4A8 8 0 1 0 12 20M20.4 5.6l-.6 4.8-4.6-1.4'), 'step_object_CircularMotor')
draw(_BALL(5.4, 12) + _BALL(18.6, 12) + line('M10 12h4', 'sd') + line('M5.4 10.9v2.2M4.3 12h2.2M17.5 12h2.2'), 'step_object_CoulombForce')
draw(_BALL(5.4, 12) + _BALL(18.6, 12) + line('M9.4 12h1.8M14.6 12h-1.8'), 'step_object_GravitationForce')
draw(_BALL(6, 12, 2.8) + line('M8.8 12H20M16.4 8.4 20 12l-3.6 3.6'), 'step_object_LinearMotor')
draw(body(rect(3.6, 6, 16.8, 12, 2.8)) + line('M7 14.6a5.4 5.4 0 0 1 10 0M12 14.6l2.4-3'), 'step_object_Meter')
draw(dot(4.6, 7, 1.6) + dot(19.4, 7, 1.6) + line('M4.6 7c2 12.6 12.8 12.6 14.8 0'), 'step_object_Rope')
draw(SPRING, 'step_object_Spring')
draw(_BALL(12, 7.6, 3.2) + line('M12 10.8V20M8.4 16.4 12 20l3.6-3.6'), 'step_object_WeightForce')
draw(line(circle(12, 12, 8)) + line(circle(12, 12, 4)) + dot(12, 12, 1.4), 'highlight-pointer-spot')

# --- pointers, input and windows
draw(HAND, 'hand')
draw(body(MOUSE) + line('M12 3.6v6.4M6.8 10h10.4') + line('M12 4.4A4.6 4.6 0 0 0 7.4 9v1H12z', 'd'), 'input-mouse-click-left')
draw(body(MOUSE) + line('M12 7.2v3.6') + [('d', rect(10.6, 6.6, 2.8, 5.2, 1.4))], 'input-mouse-click-middle')
draw(body(MOUSE) + line('M12 3.6v6.4M6.8 10h10.4') + line('M12 4.4A4.6 4.6 0 0 1 16.6 9v1H12z', 'd'), 'input-mouse-click-right')
draw(line('M12 3.6v5.6M12 14.8v5.6M3.6 12h5.6M14.8 12h5.6'), 'crosshairs cursor-cross copy-coordinates')
draw(body(rect(3.6, 4, 7.4, 7, 1.8)) + body(rect(13, 4, 7.4, 7, 1.8)) + body(rect(3.6, 13, 7.4, 7, 1.8)) + body(rect(13, 13, 7.4, 7, 1.8)), 'virtual-desktops')
draw(badge(body(FRAME) + line('M3.5 9.5h17'), 'plus'), 'view-right-new')
draw(body(FRAME) + line('M3.5 16h17M7 17.8h3'), 'kt-show-statusbar')
draw(line('M4.6 7h14.8M4.6 12h14.8M4.6 17h8.4') + dot(18.6, 17, 1.3), 'menu_new')
draw(line('M12 19V7M6.6 12.4 12 7l5.4 5.4M5 4h14'), 'upindicator usermenu-up')
draw(line('M12 5v12M6.6 11.6 12 17l5.4-5.4M5 20h14'), 'usermenu-down')
draw(badge(line('M4.6 7h14.8M4.6 12h14.8M4.6 17h14.8'), 'cross'), 'usermenu-delete')
draw(BOOK, 'view-readermode')
draw([('f', _path) for _paint, _path in BOOK if _paint == 'f']*2 + BOOK, 'view-readermode-active')
draw(line('M4 5.4h4v4H4zM4 14.6h4v4H4z') + line('M12 7.4h8M12 16.6h8'), 'view-categories')
draw(badge(like('view-list-text'), 'minus'), 'view-categories-expenditures')
draw(badge(like('view-list-text'), 'plus'), 'view-categories-incomes')
draw(placed(line('M4 7h16M4 12h16M4 17h16'), 1), 'stock_thunar-shortcuts')
draw(body(rect(3.6, 7, 16.8, 10.4, 2.6)) + dot(7.4, 10.6, .9) + dot(10.4, 10.6, .9) + dot(13.4, 10.6, .9) + dot(16.4, 10.6, .9) + line('M8.4 14h7.2'), 'fcitx-vk-active')
draw(quiet(body(rect(3.6, 7, 16.8, 10.4, 2.6)) + dot(7.4, 10.6, .9) + dot(10.4, 10.6, .9) + dot(13.4, 10.6, .9) + dot(16.4, 10.6, .9) + line('M8.4 14h7.2')), 'fcitx-vk-inactive')
draw(tile(word('R', height=8)), 'rime-im')
# --- translation and errors
_STEP = {'next': 'M18 5v14M6 5.4l8 6.6-8 6.6', 'prev': 'M6 5v14M18 5.4 10 12l8 6.6'}
for _way in ('next', 'prev'):
    _arrow = placed(line(_STEP[_way]), .72, 0 if _way == 'next' else .2, 0)
    draw(_arrow + MARKS['cross'], 'error'+_way)
    draw(_arrow + MARKS['bang'], 'warn'+_way)
    draw(_arrow + MARKS['query'], _way+'fuzzy')
    draw(_arrow + MARKS['wave'], _way+'fuzzyuntrans')
    draw(_arrow + MARKS['minus'], _way+'untranslated')
draw(badge(like('document-properties'), 'query'), 'poedit-fuzzy')
draw(line('M4 6h7M7.5 4.4V6M10 6c-.6 3.6-2.6 6-6 7.4M5.4 8.6c1 2 2.6 3.4 4.8 4.4M11.6 20l4-9.4 4 9.4M13 17h5.2'), 'autocorrection')
draw(body(rect(4, 4, 16, 16, 3.6)), 'markasblank')
draw(line(rect(4, 4, 16, 16, 3.6), 'sd'), 'unmarkasblank')
# --- version control, torrents, plugins
draw(badge(like('document-properties'), 'pencil'), 'rabbitvcs-createpatch')
draw(badge(body(FOLDER), 'tick'), 'rabbitvcs-checkmods')
draw(badge(body(FOLDER), 'turn'), 'rabbitvcs-asynchronous')
draw(like('draw-brush'), 'rabbitvcs-cleanup')
draw(badge(like('vcs-branch'), 'cross'), 'vcs-remove-cvs-cervisia')
draw(badge(like('vcs-branch'), 'query'), 'vcs-status-cvs-cervisia')
draw(like('vcs-pull'), 'rabbitvcs-update')
draw(badge(like('globe'), 'right'), 'giggle-remote')
draw(badge(like('document-save'), 'tick'), 'geany-save-all')
draw(badge(like('view-filter'), 'plus'), 'kt-add-filters')
draw(badge(like('view-filter'), 'minus'), 'kt-remove-filters')
draw([_part for _x in (4, 9.6, 15.2) for _y in (4, 9.6, 15.2) for _part in ((('d', rect(_x, _y, 4.4, 4.4, 1)),) if (_x+_y) % 3 < 1.7 else (('s', rect(_x+.6, _y+.6, 3.2, 3.2, .8)),))], 'kt-chunks')
draw(body(rect(4, 8, 8, 8, 1.6)) + line('M15.4 8v8M19.4 8v8'), 'kt-stop-all')
draw(body(circle(12, 12, 8.4)) + line('M12 7.4v7M8.8 11.4l3.2 3.2 3.2-3.2M8.4 17h7.2'), 'torrents')
_XML = line('M8.6 6.4 3.6 12l5 5.6M15.4 6.4l5 5.6-5 5.6')
draw(badge(_XML, 'plus'), 'xml-element-new')
draw(badge(_XML, 'cross'), 'xml-node-delete xml-attribute-delete')
draw(badge(_XML, 'link'), 'xml-node-duplicate')
draw(badge(like('insert-text'), 'plus'), 'xml-text-new')
draw(_XML + line('M13.4 5.4l-2.8 13.2'), 'view-web-browser-dom-tree')
draw(body(circle(12, 12, 3)) + line('M12 3.6v5.4M12 15v5.4M4.4 7.8l4.8 2.6M19.6 7.8l-4.8 2.6M4.4 16.2l4.8-2.6M19.6 16.2l-4.8-2.6'), 'node')
draw(line('M4 17.4a8 8 0 0 1 8-12.8 8 8 0 0 1 8 12.8') + line('M12 14.6 16 8.8') + dot(12, 14.6, 1.7), 'quick')
draw(body(rect(5.4, 3.8, 13.2, 16.4, 2.6)) + line('M9.4 3.8v16.4', 's') + line('M12.6 8.4h3'), 'cm_packfiles')
# --- wallets, banks and certificates
draw(body(rect(3.6, 7, 16.8, 12.4, 3)) + line('M6.4 7l9.4-3.4 1.4 3.4M20.4 11h-4a2.2 2.2 0 0 0 0 4.4h4'), 'wallet-closed')
draw(body(rect(3.6, 9.4, 16.8, 10.4, 3)) + line('M5.4 9.4 14 3.8l3.8 5.6M20.4 12.6h-4a2 2 0 0 0 0 4h4M9.6 6.8l1.8 2.6'), 'wallet-open')
draw(BANK, 'view-bank view-institution')
for _rep, _mark in (('add', 'plus'), ('delete', 'cross'), ('edit', 'pencil')):
    draw(badge(BANK, _mark), 'view-bank-'+_rep)
    draw(badge(ACCOUNT, _mark), 'view-financial-account-'+_rep)
    draw(badge(like('tag'), _mark), 'view-financial-category-'+_rep)
draw(ACCOUNT, 'view-bank-account view-financial-account')
draw(badge(ACCOUNT, 'lock'), 'view-financial-account-close view-financial-account-closed')
draw(badge(ACCOUNT, 'turn'), 'view-financial-account-reopen')
_PIGGY = body('M5 12.6c0-3.6 3.2-5.8 7.2-5.8 1.2 0 2.2.2 3.2.5l2.4-1.7.2 3.3c.8.7 1.3 1.5 1.6 2.3h1v4h-1.6a6.4 6.4 0 0 1-2 2.1v2.5h-3v-1.4h-3.6v1.4h-3v-2.7A5.6 5.6 0 0 1 5 12.6z') + dot(15.6, 11.4, .95) + line('M9.6 9.6h2.8')
_CHEQUE = body(rect(3.4, 6.4, 17.2, 11.2, 2.4)) + line('M6.8 10h6M6.8 13.8h3.4M13.6 14.4c1-1.6 1.6-1.6 2 0s1.2 0 1.8-1')
_KINDS = {'asset': body('M4 11 12 4.6 20 11v6.4a2.4 2.4 0 0 1-2.4 2.4H6.4A2.4 2.4 0 0 1 4 17.4z') + word('$', 12, 14, 6), 'cash': body(rect(3.4, 6.6, 17.2, 10.8, 2)) + line(circle(12, 12, 2.6)) + dot(6.6, 12, .9) + dot(17.4, 12, .9),
          'checking': _CHEQUE, 'credit-card': like('credit-card'), 'investment': CHART, 'investment-security': CERTIFICATE,
          'liability': COIN[:2] + line('M8 12h8'), 'loan': HAND, 'savings': _PIGGY}
for _kind, _shapes in _KINDS.items():
    if _kind == 'credit-card':
        draw(quiet(_shapes), 'view-financial-account-credit-card-closed')
        continue
    draw(_shapes, 'view-financial-account-'+_kind)
    draw(quiet(_shapes), 'view-financial-account-'+_kind+'-closed')
draw(_CHEQUE, 'view-bank-account-checking')
draw(_PIGGY, 'view-bank-account-savings')
draw(MONEY_BAG + word('$', 12, 13.8, 6), 'view-financial-budget')
draw(like('tag'), 'view-financial-category')
draw(badge(COIN, 'minus'), 'view-financial-category-expense')
draw(badge(COIN, 'plus'), 'view-financial-category-income')
draw(line('M4 7h9M4 12h9M4 17h6') + body(circle(17.4, 14, 3.4)), 'view-financial-list')
_TRANSFER = line('M4 8.6h13.4M14 5.2l3.4 3.4-3.4 3.4M20 15.4H6.6M10 12l-3.4 3.4 3.4 3.4')
draw(badge(_TRANSFER, 'gear'), 'view-financial-transfer-reconcile')
draw(badge(_TRANSFER, 'tick'), 'view-financial-transfer-reconciled')
draw(badge(_TRANSFER, 'query'), 'view-financial-transfer-unreconciled')
draw(COIN, 'view-currency-list')
draw(BARCODE, 'view-barcode')
draw(badge(BARCODE, 'plus'), 'view-barcode-add')
for _rep, _mark in (('add', 'plus'), ('export', 'up'), ('export-secret', 'lock'), ('export-server', 'right'), ('import', 'down'), ('server-configure', 'gear'), ('sign', 'pencil')):
    draw(badge(CERTIFICATE, _mark), 'view-certificate-'+_rep)
draw(line('M12 5v14M5 12h14'), 'skrooge_more')
draw(line('M5 12h14'), 'skrooge_less')
draw(line('M8 6v8M4 10h8M17 10v8M13 14h8'), 'skrooge_much_more')
draw(line('M4 9h10M10 15h10'), 'skrooge_much_less')
draw(like('tag'), 'skrooge_type')
# --- tasks and plans
draw(TASK, 'view-task')
draw(badge(TASK, 'plus'), 'task-new')
draw(badge(TASK, 'link'), 'view-task-child')
draw(badge(body(rect(4, 4, 16, 16, 3.6)), 'clock'), 'view-pim-tasks-pending')
_GANTT = line('M4 4v16h16') + body(rect(6.6, 6, 7, 3, 1.4)) + body(rect(9.6, 10.6, 7, 3, 1.4))
for _rep, _mark in (('baselined', 'lock'), ('baselined-add', 'plus'), ('baselined-remove', 'minus'), ('calculus', 'gear'), ('child-insert', 'down'), ('edit', 'pencil'), ('insert', 'plus')):
    draw(badge(_GANTT, _mark), 'view-time-schedule-'+_rep)
_SORT = lambda first, last, arrow: word(first, 7, 7.4, 6.4) + word(last, 7, 16.8, 6.4) + line(arrow)
draw(_SORT('A', 'Z', 'M16.4 4.6v14.8M13 16l3.4 3.4 3.4-3.4'), 'view-sort-ascending-name sort-name')
draw(_SORT('Z', 'A', 'M16.4 4.6v14.8M13 16l3.4 3.4 3.4-3.4'), 'view-sort-descending-name')
draw(body(circle(12, 13.4, 6.4)) + line('M15 7.6l2-2.4c1-.8 2.4-.4 2.8.8M20.8 8.6l.8.6') + line('M9 12.4a3.4 3.4 0 0 1 2-2'), 'edit-bomb')
draw(badge(like('text-x-generic'), 'right'), 'document-revert-rtl')
draw(like('document-encrypt'), 'document-edit-sign-encrypt')
draw(body(rect(3.4, 4.4, 7.4, 6, 1.8)) + body(rect(13.2, 13.6, 7.4, 6, 1.8)) + line('M10.8 7.4h6.1v6.2'), 'umbrello_diagram_entityrelationship')
_SPEECH = line('M4 5h9M8.5 5v1.6M12 5c-.8 4-3.6 7-8 8.6M5.4 8c1.2 2.6 3.4 4.4 6 5.4M12.4 20l3.6-9 3.6 9M13.8 17h4.4')
draw(_SPEECH, 'foreign_green')
draw([(('n' if paint == 's' else paint), path) for paint, path in _SPEECH], 'foreign_red')
draw(quiet(like('globe')), 'offline')
draw(PAGE, 'gtk-file')
draw(line('M12 3.6v16.8M3.6 12h16.8M9.8 5.8 12 3.6l2.2 2.2M9.8 18.2l2.2 2.2 2.2-2.2M5.8 9.8 3.6 12l2.2 2.2M18.2 9.8l2.2 2.2-2.2 2.2'), 'labplot-transform-move')
draw(body('M6.6 4h10.8A2.6 2.6 0 0 1 20 6.6V14l-6 6H6.6A2.6 2.6 0 0 1 4 17.4V6.6A2.6 2.6 0 0 1 6.6 4z') + line('M20 14h-3.6A2.4 2.4 0 0 0 14 16.4V20M8 8.6h8M8 12h4.6'), 'view-pim-notes')
draw(like('draw-ellipse'), 'usecase')

draw(CHAT, 'applications-chat-panel discord-tray com.github.eneshecan.WhatsAppForLinux-tray riot-tray')
draw(badge(CHAT, 'red-dot'), 'com.github.eneshecan.WhatsAppForLinux-tray-attention discord-tray-unread')
draw(badge(like('audio-input-microphone-high'), 'pause'), 'audio-recorder-paused')
draw(BOOK, 'calibre-tray')
draw(CHIP, 'corectrl-panel optimus-indicator-intel prime-indicator-intel-symbolic')
_HEADSET = like('audio-headphones')
draw(_HEADSET, 'discord-tray-connected')
draw(off(_HEADSET), 'discord-tray-deafened')
draw(badge(_HEADSET, 'wave'), 'discord-tray-speaking')
# Cloud storage: the cloud and what it is doing.
_CLOUD = like('folder-cloud')
for _rep, _mark in {'dropboxstatus-busy dropboxstatus-busy2 insync-syncing state-sync': 'turn', 'dropboxstatus-idle insync-synced state-ok': 'tick', 'dropboxstatus-x': 'cross', 'insync-alert state-error state-warning': 'bang',
                    'insync-paused state-pause': 'pause', 'state-download': 'down', 'state-information': 'query'}.items():
    draw(badge(_CLOUD, _mark), _rep)
draw(_CLOUD, 'dropboxstatus-logo insync-normal')
draw(quiet(_CLOUD), 'insync-offline state-offline')
# Input methods: the character or the letters each one is known by.
draw(tile(line('M6.6 7h10.8c-.8 2.6-2.2 4.2-4.2 5.2M11.8 9.6c0 4-.8 6.2-3.2 7.8')), 'fcitx-anthy-panel')
draw(tile(line('M9.6 6.4c-.8 1.6-1.6 2.8-2.8 4M8.4 9h8.2c0 4.4-.6 7.6-3.2 8.2')), 'fcitx-bopomofo-panel')
draw(tile(line('M12 6 6.2 11M12 6l5.8 5M9.4 11h5.2v4.2M9.4 11v5.2a1.4 1.4 0 0 0 1.4 1.4h6')), 'fcitx-cangjie-panel')
draw(tile(line('M8 7h8v10H8zM8 12h8')), 'fcitx-chewing-panel')
draw(tile(line('M8.4 8.4h7.2M6.4 16h11.2')), 'fcitx-erbi-panel')
draw(tile(word('G', height=8)), 'fcitx-googlepinyin-panel gitify-tray')
draw(tile(line('M6.8 7.6h5.4c0 4-1.8 6.6-5.2 8.4M15.4 6.2v11.6M15.4 11.6h2.4')), 'fcitx-hangul-panel')
draw(tile(word('KKC', height=5.4, gap=1.1)), 'fcitx-kkc-panel')
draw(tile(line('M12 6v12M7 9h10v5.4H7z')), 'fcitx-pinyin-libpinyin-panel')
draw(tile(word('SI', height=7)), 'fcitx-sayura-panel')
draw(tile(line('M6 7.6h4.8c-.4 4-1.8 7-4.8 9M6.6 9.8l4.6 6.8M13 7.6h5c-.4 4-2 7-5.2 9M13.6 9.8l4.6 6.8')), 'fcitx-shuangpin-libpinyin-panel')
draw(tile(word('SKK', height=5.4, gap=1.1)), 'fcitx-skk-panel')
draw(tile(word('SP', height=7)), 'fcitx-sunpinyin-panel')
draw(tile(word('VN', height=7)), 'fcitx-unikey-panel')
draw(tile(line('M7.4 7h9.2M6.2 17.4h11.6M7.8 11.4h7.6v6M11.8 7l-1.6 10.4')), 'fcitx-wubi-panel')
draw(tile(line('M12.4 5.8 11 8M8 8h8v9.6H8zM8 11.2h8M8 14.4h8')), 'fcitx-ziranma-panel')
draw(body('M12 3.8c.6 3 5.6 5 5.6 10.4A5.8 5.8 0 0 1 12 20.2a5.8 5.8 0 0 1-5.6-6c0-2.4 1.2-4 2.4-5.2.4 1.4 1 2.2 1.8 2.6-.4-3 0-5.6 1.4-7.8z'), 'flameshot-tray')
draw(badge(tile(word('G', height=8)), 'red-dot'), 'gitify-tray-active')
draw(body(circle(12, 12, 2.6)) + [_part for _x, _y in ((12, 4.8), (18.2, 8.4), (18.2, 15.6), (12, 19.2), (5.8, 15.6), (5.8, 8.4)) for _part in dot(_x, _y, 1.7)], 'gnome-pie-symbolic')
draw(quiet(like('display-brightness')) + line('M9.8 9.8l4.4 4.4M14.2 9.8l-4.4 4.4', 'n'), 'gpm-brightness-lcd-invalid')
# The battery of something else: the thing, and its level in a small upright cell.
def cell(level, x=18.4):
    shell = rect(x-2.8, 6.2, 5.6, 13.4, 1.8)
    top = f'M{x-1:g} 4h2'
    if not level:
        return line(shell, 'n') + line(top, 'n')
    height = max(2, 9.4*level/100)
    return line(shell) + line(top) + [('dn' if level <= 20 else 'd', rect(x-1.1, 17.8-height+.1, 2.2, height, .8))]
_PHONE = body(rect(3.6, 4, 8.6, 15.6, 2.4)) + line('M7 16.6h1.8')
_MOUSE = body(rect(3.2, 5, 9, 14.6, 4.5)) + line('M7.7 8.2v2.6')
_KEYS = body(rect(2.8, 7, 10.4, 11, 2.2)) + dot(5.8, 10.4, .8) + dot(8, 10.4, .8) + dot(10.2, 10.4, .8) + line('M6 14.4h4')
for _level in (0, 20, 40, 60, 80, 100):
    draw(_KEYS + cell(_level), 'gpm-keyboard-%03d' % _level)
    draw(_PHONE + cell(_level), 'gpm-phone-%03d' % _level)
for _thing, _shapes in (('keyboard', _KEYS), ('mouse', _MOUSE)):
    for _name, _level in (('empty', 0), ('caution', 20), ('low', 40), ('medium', 60), ('good', 80), ('full', 100)):
        draw(_shapes + cell(_level), _thing+'-battery-'+_name)
draw(_MOUSE + cell(0), 'gpm-mouse-000')
draw(_MOUSE + cell(60), 'gpm-mouse-040')
draw(_MOUSE + cell(100), 'gpm-mouse-100')
draw(quiet(like('insert-image')) + SLASH, 'image-missing')
draw(red(like('notification')), 'indicator-messages-red')
draw(line('M6.4 4v16M12 4v16M17.6 4v16') + dot(6.4, 14, 2) + dot(12, 8, 2) + dot(17.6, 13, 2), 'jamesdsp-tray')
draw(body('M4 12c3.4-5.4 9-5.6 12.4-1.6L20 7.6v8.8l-3.6-2.8C13 17.6 7.4 17.4 4 12z') + dot(8.4, 11.2, 1), 'koi_tray')
_TICKET = body('M4 7h16v3.4a1.7 1.7 0 0 0 0 3.2V17H4v-3.4a1.7 1.7 0 0 0 0-3.2z') + line('M14.4 9.4v5.2', 'sd')
draw(badge(_TICKET, 'clock'), 'krb-expiring-ticket')
draw(badge(_TICKET, 'cross'), 'krb-no-valid-ticket')
draw(quiet(like('mail-message')), 'mailspring-tray-empty')
draw(like('mail-message'), 'mailspring-tray-full thunderbird-panel')
draw(badge(like('mail-message'), 'red-dot'), 'mailspring-tray-full-newitems thunderbird-attention-panel')
draw(body(rect(4, 4, 4.4, 16, 1.4)) + body(rect(9.8, 9.6, 4.4, 10.4, 1.4)) + body(rect(15.6, 4, 4.4, 16, 1.4)), 'manjaro-settings-manager')
draw(_CALENDAR, 'morgen-tray')
_CARD_GPU = body(rect(3.2, 6.4, 17.6, 10, 2.4)) + line(circle(9, 11.4, 2.6)) + line('M15 9.4h2.6M15 13.4h2.6M6 16.4v2.4')
draw(_CARD_GPU, 'nvidia-card-symbolic optimus-indicator-nvidia bumblebee-active-symbolic')
draw(quiet(_CARD_GPU), 'bumblebee-inactive-symbolic')
draw(badge(_CARD_GPU, 'link'), 'prime-indicator-hybrid-symbolic')
draw(like('configure-shortcuts'), 'onboard-panel')
_REVOLT = line(circle(12, 12, 7.6), 'sd') + dot(12, 12, 2.4)
draw(_REVOLT, 'org.perezdecastro.Revolt-status-online-symbolic')
draw(_REVOLT + dot(19.4, 5, 2.4), 'org.perezdecastro.Revolt-status-blink-symbolic')
# Packages.
_PACKAGE = body('M12 3.8 19 7.6v8.8L12 20.2 5 16.4V7.6z') + line('M5 7.6l7 3.8 7-3.8M12 11.4v8.8')
draw(_PACKAGE, 'package-installed-updated')
for _rep, _mark in {'package-available-locked package-installed-locked': 'lock', 'package-broken': 'bang', 'package-downgrade': 'down', 'package-install': 'tick', 'package-installed-outdated': 'clock', 'package-new': 'star',
                    'package-purge': 'cross', 'package-reinstall': 'turn', 'package-remove': 'minus', 'package-supported': 'eye', 'package-upgrade': 'up'}.items():
    draw(badge(red(_PACKAGE) if _rep == 'package-broken' else _PACKAGE, _mark), _rep)
draw(body('M4 6h16l-8 13.4z') + line('M12 19.4 9.2 11'), 'protonvpn-tray')
_HASH = line('M9.6 5 8 19M16 5l-1.6 14M5 9.4h14.4M4.6 14.6H19')
draw(_HASH, 'slack-indicator')
draw(badge(_HASH, 'dot'), 'slack-indicator-highlight')
draw(badge(_HASH, 'red-dot'), 'slack-indicator-unread')
draw(body('M12 3.8l8.2 8.2-8.2 8.2L3.8 12z') + line('M10.6 9l4.4 3-4.4 3z', 'd'), 'smartcode-stremio-tray')
draw(body(circle(12, 12, 8.4)) + line('M7.4 9.4c3.2-1 6.6-.8 9.6.8M8 12.4c2.6-.8 5.4-.6 7.8.8M8.6 15.2c2-.6 4-.4 6 .6'), 'spotify-indicator')
draw(body(circle(12, 12, 8.4)) + dot(12, 12, 2.4), 'start-here-symbolic')
draw(GAMEPAD, 'steam_tray_mono')
_TEAM = PEOPLE
draw(_TEAM, 'teams-for-linux-tray')
for _rep, _mark in {'teams-tray-activity': 'dot', 'teams-tray-available': 'tick', 'teams-tray-away': 'clock', 'teams-tray-busy': 'red-dot', 'teams-tray-dnd': 'minus', 'teams-tray-error': 'bang'}.items():
    draw(badge(_TEAM, _mark), _rep)
draw(quiet(_TEAM), 'teams-tray-offline')
_PLANE = like('document-send')
draw(_PLANE, 'telegram-panel')
draw(quiet(_PLANE), 'telegram-mute-panel')
draw(badge(_PLANE, 'red-dot'), 'telegram-attention-panel')
draw(CHECK_CIRCLE, 'ticktick-tray')
draw(like('edit-download'), 'uget-tray-default')
draw(badge(like('edit-download'), 'play'), 'uget-tray-downloading')
draw(badge(red(like('edit-download')), 'bang'), 'uget-tray-error')
draw(line('M8.6 6.4 3.6 12l5 5.6M15.4 6.4l5 5.6-5 5.6'), 'vscode-symbolic')
draw(body(circle(12, 12, 8.4)) + line('M10.2 8.8l5 3.2-5 3.2z', 'd'), 'youtube-music-tray')
# --- devices
draw(body(rect(3.6, 8, 16.8, 11.4, 2.8)) + line('M7 8l9.4-4M7 12h4M7 15.4h4') + line(circle(15.8, 13.7, 2.4)), 'radio')
draw(CHIP, 'cpu')
_PIE = body(circle(12, 12, 8.4)) + line('M12 12V3.6M12 12h8.4')
draw(_PIE, 'drive-partition')
draw(_PIE + line('M12 12l-6 6'), 'drive-multipartition')
draw(DATABASE, 'drive-virtual')
draw(badge(like('document-print'), 'plus'), 'gnome-dev-printer-new')
draw(badge(like('document-print'), 'link'), 'printer-network')
draw(like('audio-card'), 'gnome-dev-pci')
draw(body('M9.6 13.6h4.8l1 2.4H8.6z') + line('M12 13.4V7.6') + body(circle(12, 5.8, 2)) + body(rect(4.6, 15.6, 14.8, 4.4, 2)), 'joystick')
draw(badge(PLATTER, 'link'), 'media-optical-copy')
draw(like('network-wired'), 'network-rj11-female')
draw(badge(like('network-server'), 'gear'), 'network-server-database')
draw(badge(like('network-wired'), 'tick'), 'network-wired-activated')
draw(body(rect(9.4, 9.4, 5.2, 5.2, 1.4)) + line('M9.4 9.4 6.6 6.6M14.6 9.4l2.8-2.8M9.4 14.6l-2.8 2.8M14.6 14.6l2.8 2.8') + [_part for _x in (5.4, 18.6) for _y in (5.4, 18.6) for _part in line(circle(_x, _y, 2))], 'uav')
# --- places, small and in one colour
_FOLDER = body(FOLDER)
draw(PAGE, 'folder-documents-sidebar')
draw(FILMSTRIP, 'folder-videos-sidebar')
def in_folder(shapes):
    return _FOLDER + shapes
draw(in_folder(line('M9 11.6h1.6M13.4 11.6H15M9 15.4h1.6M13.4 15.4H15')), 'folder-applications')
draw(in_folder(line('M12 10.8v5M9.8 13.8l2.2 2.2 2.2-2.2')), 'folder-download')
draw(in_folder(line('M9 15.6h6a1.7 1.7 0 0 0 .2-3.4 3.2 3.2 0 0 0-6-.4A2 2 0 0 0 9 15.6z')), 'folder-dropbox folder-gdrive folder-mega')
draw(in_folder(line('M10 10.8v4.8M10 13.8c3 0 4.2-.6 4.2-2.6') + dot(10, 10.4, 1.2) + dot(10, 16, 1.2) + dot(14.2, 10.8, 1.2)), 'folder-github folder-github-symbolic folder-launchpad')
draw(_CLOUD, 'folder-google-drive-symbolic')
draw(in_folder(line('M8.8 13.4 12 10.6l3.2 2.8M9.8 12.8v3.2h4.4v-3.2')), 'folder_home')
draw(in_folder(line('M8.4 16l2.4-3 1.8 1.8 1.2-1.4 1.8 2.6') + dot(14.6, 11, .9)), 'folder-image')
draw(in_folder(line(circle(12, 13.4, 2.8)) + line('M9.2 13.4h5.6M12 10.6v5.6')), 'folder-network')
draw(in_folder(line('M9.6 11.2l2 2-2 2M12.8 15.6h2.4')), 'folder-root')
draw(in_folder(dot(10, 15.6, 1.3) + dot(14, 14.8, 1.3) + line('M11.2 15.6v-4.4l4-.8v4.4')), 'folder-sound')
draw(in_folder(line('M9 11.4h6M9 14h6M9 16.4h3.4')), 'folder-text')
draw([(('m' if _paint == 'f' else _paint), _path) for _paint, _path in like('trash-empty')], 'trashcan_full')
draw(body(circle(12, 12, 8.4)) + dot(12, 12, 2.4), 'start-here')

ALSO = {
    'CVnamespace': 'gtk-execute view-process-system',
    'Info-amarok': 'bqm-diff geany-build project_rebuild rabbitvcs-run',
    'SuggestionTM': 'database-index',
    'action-unavailable': 'gtg-task-dismiss stock_calc-cancel',
    'activities': 'diag_activity umbrello_diagram_activity',
    'actor': 'amarok_artist filename-artist-amarok gearhead-shape im-user presence_unknown social '
        'umbrello_diagram_usecase view-media-artist view-process-own x-clementine-artist',
    'add': 'bqm-add bqm-addqueue gtk-add gtk-new hb-add-queue im-irc irc-join-channel itmages-add kt-add-feeds '
        'lighttableadd media-track-add-amarok project_add rabbitvcs-add stock_new-bcard',
    'amarok_cart_view': 'view-media-publisher',
    'amarok_clock': 'accept_time_event clock-large gnumeric-pagesetup-hf-time knotes_alarm kt-bandwidth-scheduler '
        'shallow-history smallclock stock_new-appointment',
    'amarok_lyrics': 'view-media-lyrics',
    'amarok_playcount': 'dialog-memory soundkonverter-replaygain view-media-playcount view-statistics',
    'amarok_playlist': 'itemize view-media-playlist',
    'anchor': 'port step_object_Anchor step_object_Pin',
    'answer': 'Finished answer-correct blueman-trust check-filled checkbox checkmark enterprise games-endturn gtk-apply '
        'gtk-ok gtk-yes hb-complete kr_mountman kt-check-data poedit-validate stock_calc-accept stock_check-filled '
        'stock_mark stock_todo stock_yes',
    'approved': 'games-achievements',
    'arrow': 'cursor-arrow followmouse kmousetool_on labplot-cursor-arrow pointer preview_sel select',
    'audio-card': 'soundcard yast_soundcard',
    'audio-headphones': 'audio-headset',
    'audio-headsets': 'blueman-handsfree blueman-headset',
    'audio-speakers': 'blueman-loudspeaker',
    'auto-scale-x': 'labplot-auto-scale-x labplot-zoom-select-x',
    'auto-scale-y': 'labplot-auto-scale-y labplot-zoom-select-y',
    'back': 'gtk-go-back-ltr gtk-go-forward-rtl previous stock_left',
    'bad-signal': 'both-bad-signal idle-bad-signal receiving-bad-signal transmitting-bad-signal',
    'bad-signal-lock': 'both-bad-signal-lock idle-bad-signal-lock receiving-bad-signal-lock transmitting-bad-signal-lock',
    'battery': 'gnome-dev-battery',
    'bigskip': 'format-line-spacing-triple',
    'blueman-send-file': 'gnome-stock-mail-snd rabbitvcs-relocate stock_mail-send',
    'bluetooth': 'blueman-device network-bluetooth',
    'bookmark_add': 'bookmarks_list_add poedit-status-bookmark stock_add-bookmark stock_help-add-bookmark',
    'borderpainter': 'format-border-style',
    'bottom': 'gtk-goto-bottom kt-set-max-download-speed rabbitvcs-applypatch stock_bottom',
    'box': 'object_node step_object_Box tool_rectangle tool_rounded_rectangle',
    'button_cancel': 'cancel geany-close-all gtg-task-undone gtk-close gtk-no irc-close-channel kontes_close stock_close '
        'stock_no',
    'camera-photo': 'blueman-camera camera_unmount',
    'choice-rhomb': 'branch',
    'chronometer': 'chronometer-lap',
    'chronometer-start': 'player-time',
    'class': 'diag_class umbrello_diagram_class',
    'class-or-package': 'beamerblock',
    'cm_columnsview': 'stock_contact-list',
    'cm_packfiles': 'tap-create',
    'connect_creating': 'connect_established',
    'containment': 'generalisation generalise',
    'cpu': 'processor',
    'createpath': 'mpost',
    'dashboard-show': 'filename-dash-amarok',
    'delete': 'albumfolder-user-trash bqm-remove bqm-rmqueue editdelete entry-delete group-delete gtk-delete hb-remove '
        'knotes_delete kt-remove rabbitvcs-delete stock_delete stock_not',
    'delete-comment': 'gnumeric-comment-delete',
    'delete-table-row': 'removecell',
    'delete_table': 'deletecell',
    'dfrac': 'smallfrac',
    'dirsync': 'kr_syncbrowse_on',
    'display': 'blueman-desktop gnome-dev-computer system video-display',
    'displaymathmode': 'mathmode',
    'down': 'bqm-update expand gtk-go-down rabbitvcs-checkout stock_down',
    'download': 'cloud-download download-amarok get-hot-new-stuff',
    'drive-cdrom': 'gnome-dev-cdrom gnome-dev-dvd',
    'drive-harddisk-solidstate': 'drive-harddisk-system gnome-dev-harddisk gnome-dev-harddisk-1394 gnome-dev-harddisk-usb '
        'gnome-fs-blockdev',
    'drive-virtual': 'server-database',
    'dvd_unmount': 'gnome-dev-dvd-alt media-dvdrw',
    'dvipdf': 'pdflatex ps2pdf',
    'editclear': 'document-cleanup gtg-tags-none gtk-clear itmages-quit',
    'editcopy': 'gtk-copy gtk-dnd-multiple msgid2msgstr rabbitvcs-changes specific-setup stock_copy '
        'stock_gtk-dnd-multiple',
    'editcut': 'gtk-cut stock_cut',
    'editpaste': 'gtk-paste rabbitvcs-editconflicts stock_paste',
    'enumerate': 'makeidx media-standard-track-progression-amarok',
    'error': 'cards-block end_of_life filename-ignore-amarok gtk-cancel gtk-stop mail-thread-ignored',
    'exchange-positions': 'poedit-sync',
    'exit': 'cm_viewhistorynext gtk-quit stock_exit',
    'extract-archive': 'cab_extract cm_extractfiles ktnef_extract_all_to ktnef_extract_to tap-extract tap-extract-to',
    'favorite-genres-amarok': 'filename-genre-amarok view-media-genre',
    'fcitx-bopomofo-panel': 'fcitx-rime-panel fcitx-zhuyin-panel',
    'fcitx-pinyin-libpinyin-panel': 'fcitx-pinyin-panel',
    'fcitx-shuangpin-libpinyin-panel': 'fcitx-shuangpin-panel',
    'file-zoom-in': 'stock_zoom-page',
    'filename-album-amarok': 'media-album-cover media-album-cover-manager-amarok nocover view-media-album-cover '
        'x-clementine-albums',
    'filename-bpm-amarok': 'kt-speed-limits speedometer',
    'filename-discnumber-amarok': 'filename-track-amarok',
    'filename-filetype-amarok': 'new-audio-alarm tools-rip-audio-cd view-media-track',
    'filename-sample-rate': 'view-media-visualization',
    'fileopen': 'document-open-data gtk-open hb-source itmages-folder scriptopen',
    'fileprint': 'dvips gtk-print pdftex stock_print wizard_pstools',
    'filesave': 'browser-download epiphany-download gtk-floppy gtk-save modified stock_save',
    'find': 'cm_search filefind filegrep gtk-find lens projectgrep search-icon spacefm-find stock_search transsearch',
    'fitmanual': 'stock_new-window',
    'flag': 'languages lpi-translate set-language stock_mail-flag-for-followup stock_score-normal',
    'flag-blue': 'services stock_mail-flag-for-followup-done',
    'flag-green': 'poedit-status-cat-ok routeplanning stock_score-high stock_score-higher stock_score-highest',
    'flag-red': 'add-placemark kstars_flag poedit-status-cat-no stock_score-low stock_score-lower stock_score-lowest',
    'flag-yellow': 'poedit-status-cat-mid',
    'folder-gdrive': 'folder-google-drive insync-folder',
    'folder-image': 'folder-images folder-picture',
    'folder-sound': 'library-music',
    'folder-text': 'folder-txt folder_man folder_wordprocessing',
    'folder_home': 'folder-home gnome-fs-home gnome-home',
    'folder_new': 'action-albumfolder-importdir2 add-folder-to-archive albumfolder-importdir albumfolder-new group-new '
        'project_archive stock_new-dir',
    'font-face': 'stock_text-monospaced',
    'fork': 'activity-fork',
    'formula': 'x-shape-formula',
    'freerotation': 'itmages-rotate',
    'games-config-board': 'grid-rectangular',
    'games-hint': 'im-jabber im-local-xmpp',
    'gnome-dev-ethernet': 'network_fs',
    'gnome-dev-flashdisk': 'device-harddisk-usb drive-removable-usb gnome-dev-flashkey gnome-dev-unknown-usb',
    'gnome-dev-pci': 'network-card',
    'gnome-fs-directory': 'gtk-directory stock_folder',
    'gnumeric-formulaguru': 'gnumeric-pagesetup-hf-cell',
    'gnumeric-graphguru': 'office-chart-line step_object_Graph view-media-chart',
    'gnumeric-link-add': 'itmages-copy-link',
    'gnumeric-link-delete': 'remove-link',
    'gnumeric-object-line': 'menu_new_sep',
    'gnumeric-row-add': 'insert-table-row',
    'gnumeric-subscript': 'text_subscript',
    'gohome': 'akonadi-phone-home gtg-home gtk-home kfm_home',
    'good-signal': 'both-good-signal idle-good-signal receiving-good-signal transmitting-good-signal',
    'good-signal-lock': 'both-good-signal-lock idle-good-signal-lock receiving-good-signal-lock '
        'transmitting-good-signal-lock',
    'gpm-brightness-lcd': 'xfpm-brightness-lcd',
    'gpm-mouse-000': 'gpm-mouse-020',
    'gpm-mouse-040': 'gpm-mouse-060 gpm-mouse-080',
    'gpm-phone-000': 'phone-battery-empty xfpm-phone-000',
    'gpm-phone-020': 'phone-battery-caution xfpm-phone-020 xfpm-phone-030',
    'gpm-phone-040': 'phone-battery-low xfpm-phone-040',
    'gpm-phone-060': 'phone-battery-medium xfpm-phone-060',
    'gpm-phone-080': 'phone-battery-good xfpm-phone-080',
    'gpm-phone-100': 'phone-battery-full xfpm-phone-100',
    'graphics': 'convert dvipng fileview-preview games-config-background photos-amarok rabbitvcs-emblems viewimage '
        'x-shape-image',
    'group': 'meeting-attending resource-group view-process-users',
    'gsm-3g-full': 'nm-device-wwan nm-wwan-tower',
    'gtk-authentication': 'kt-encrypted rabbitvcs-lock',
    'gtk-color-picker': 'blurimage folder_color_picker tool_color_picker',
    'gtk-edit': 'cell_edit edit-entry edit-map editimage editor edittext entry-edit gnumeric-comment-edit '
        'gnumeric-link-edit group-edit media-track-edit-amarok open-for-editing',
    'gtk-file': 'tool_pagelayout view-pages-single',
    'gtk-fullscreen': 'gtk-leave-fullscreen itmages-resize stock_fullscreen window_fullscreen',
    'gtk-index': 'view-table-of-contents-ltr',
    'gtk-italic': 'artistictext-tool emph slanted',
    'gtk-jump-to-ltr': 'kr_jumpback rabbitvcs-switch',
    'gtk-properties': 'bonobo-component-browser items-tags kstars_advanced open-menu practice-setup rabbitvcs-properties '
        'stock_file-properties',
    'gtk-refresh': 'amarok_playlist_refresh chronometer-reset cm_refresh collection-rescan-amarok kt-change-tracker '
        'poedit-update rabbitvcs-refresh refactor refreshstructure reload3 reload_all_tabs reload_page '
        'stock_refresh stock_task-recurring',
    'gtk-revert-to-saved-ltr': 'gtk-revert-to-saved-rtl rabbitvcs-reset revert',
    'gtk-save-as': 'stock_save-as',
    'gtk-select-all': 'itmages-select-all region stock_select-all',
    'gtk-tab-duplicate': 'tab_duplicate',
    'gtk-tab-new': 'stock_new-tab tab_new',
    'gtk-zoom-fit': 'auto-scale-all labplot-auto-scale-all labplot-zoom-select page-zoom sticky_zoom view_fit_to_page '
        'viewmagfit',
    'handle-left': 'overflow-menu-left',
    'handle-right': 'overflow-menu-right',
    'hb-showqueue': 'playlist-sort sort_incr',
    'help-latex': 'exifinfo gnome-app-install-star hook-notifier kdocumentinfo kt-info-widget rabbitvcs-about '
        'setroubleshoot_icon stock_navigator',
    'hidemouse': 'kmousetool_off kr_unselect',
    'high-signal': 'both-high-signal idle-high-signal receiving-high-signal transmitting-high-signal',
    'high-signal-lock': 'both-high-signal-lock idle-high-signal-lock receiving-high-signal-lock '
        'transmitting-high-signal-lock',
    'hint': 'gnumeric-column-hide gnumeric-row-hide hide_table_column hide_table_row password-show-off',
    'history': 'giggle-history-view history_entry meld-version-control',
    'identity': 'addressbook-details adress-book-new bibtex component contents diag_component stock_new-address-book '
        'umbrello_diagram_component view-pim-contacts',
    'im-kick-user': 'privatebrowsing',
    'im-user-away': 'presence_away',
    'im-user-offline': 'presence_offline',
    'im-user-online': 'presence_online',
    'image-auto-adjust': 'password-generate playlist-generator',
    'imagecomment': 'callout-shape filename-comment-amarok gnumeric-comment-add kmouth-phrase pdf-annotations '
        'poedit-status-comment preferences-indicator-amarok tool_review view-conversation-balloon viewlog',
    'initial_state': 'gtk-media-next-rtl gtk-media-previous-ltr stock_media-prev',
    'inpainting': 'select-rectangular tool_rect_selection',
    'input-gaming': 'input-gamepad',
    'itmages-tools': 'view-media-equalizer',
    'keyboard': 'blueman-keyboard gnome-dev-keyboard gnome-settings-keybindings key_bindings kxkb plugin-commands '
        'preferences-desktop-keyboard preferences-desktop-keyboard-khotkeys '
        'preferences-desktop-keyboard-shortcuts preferences-desktop-keyboard-shortcuts2 system-config-keyboard '
        'xfce4-keyboard',
    'keyboard-battery-caution': 'xfpm-keyboard-020 xfpm-keyboard-030',
    'keyboard-battery-empty': 'xfpm-keyboard-000',
    'keyboard-battery-full': 'xfpm-keyboard-100',
    'keyboard-battery-good': 'xfpm-keyboard-080',
    'keyboard-battery-low': 'xfpm-keyboard-040',
    'keyboard-battery-medium': 'xfpm-keyboard-060',
    'kstars_catalog': 'view-media-favorite',
    'kstars_planets': 'kstars_solarsystem',
    'kstars_xplanet': 'l2h',
    'kt-show-statusbar': 'show-dialogs',
    'label': 'action-rss_tag giggle-tag gnumeric-object-label gtg-tag label-amarok',
    'labplot-TeX-logo': 'latex-config texcompiler',
    'labplot-format-text-symbol': 'math0 preview_math wizard_math',
    'labplot-spreadsheet-new': 'spreadsheetshape stock_insert-table',
    'labplot-xy-curve-points': 'office-chart-scatter',
    'laptop': 'blueman-laptop computer-laptop',
    'lastfm-personal': 'math9',
    'latex': 'animal dvisearch texlion',
    'lilypond': 'music-note-16th',
    'love': 'love-amarok',
    'loved_radio': 'lastfm-recommended',
    'low-signal': 'both-low-signal idle-low-signal receiving-low-signal transmitting-low-signal',
    'low-signal-lock': 'both-low-signal-lock idle-low-signal-lock receiving-low-signal-lock transmitting-low-signal-lock',
    'lpi-bug': 'rabbitvcs-bug umbr-message-lost',
    'mail-mark-task': 'mail-task',
    'mail_forward': 'gnome-stock-mail-fwd stock_mail-forward',
    'mail_new': 'gnome-stock-mail-new im-message-new',
    'mail_reply': 'gnome-stock-mail-rpl kt-restore-defaults stock_mail-reply',
    'mail_replyall': 'stock_mail-reply-to-all',
    'manjaro-settings-manager': 'manjaro-settings-manager-panel whiskermenu-manjaro',
    'media-album-repeat-amarok': 'media-repeat-album-amarok',
    'media-album-track': 'x-clementine-album',
    'media-cdrom': 'cdrom_unmount gnome-cd gnome-dev-cdrom-audio gnome-dev-disc-cdr gnome-dev-disc-cdrom '
        'gnome-dev-disc-cdrw gnome-dev-disc-dvdr gnome-dev-disc-dvdr-plus gnome-dev-disc-dvdram '
        'gnome-dev-disc-dvdrom gnome-dev-disc-dvdrw gtk-cdrom media-optical-audio media-optical-blu-ray '
        'media-optical-cd media-optical-cd-video media-optical-data media-optical-dvd media-optical-dvd-ram '
        'media-optical-dvd-rom media-optical-dvd-rw media-optical-dvd-video media-optical-mixed-cd '
        'media-optical-recordable media-optical-video',
    'media-cdrom-audio': 'cdwriter_unmount gnome-dev-disc-audio media-optical-cd-r media-optical-cdr',
    'media-flash-cf': 'gnome-dev-media-cf',
    'media-flash-ms': 'gnome-dev-media-ms',
    'media-flash-sd-mmc': 'gnome-dev-media-sdmmc media-memory-sd',
    'media-flash-smart-media': 'gnome-dev-media-sm media-memory-sm',
    'media-import-audio-cd': 'step_object_Disk tools-media-optical-format',
    'media-mount': 'media-mout',
    'media-playlist-repeat-amarok': 'media-repeat-playlist-amarok',
    'media-removable': 'device-notifier drive-removable-media-usb-pendrive gnome-dev-removable gnome-dev-removable-1394 '
        'gnome-dev-removable-usb media-flash-memory-stick removable-media unity-fallback-mount-helper '
        'usbpendrive_unmount',
    'medskip': 'format-line-spacing-double',
    'meeting-attending-tentative': 'show-offline',
    'modem': 'network-modem',
    'mouse': 'blueman-mouse blueman-pointing cs-mouse gnome-dev-mouse-ball gnome-dev-mouse-optical gnome-mouse '
        'gnome-mouse-properties gnome-settings-mouse input-mouse input_device_settings kmousetool '
        'preferences-desktop-mouse preferences-desktop-peripherals preferences_desktop_mouse xfce-mouse yast_mouse',
    'mouse-battery-caution': 'xfpm-mouse-020 xfpm-mouse-030',
    'mouse-battery-empty': 'xfpm-mouse-000',
    'mouse-battery-full': 'xfpm-mouse-100',
    'mouse-battery-good': 'xfpm-mouse-080',
    'mouse-battery-low': 'xfpm-mouse-040',
    'mouse-battery-medium': 'xfpm-mouse-060',
    'multimedia-player': 'gnome-dev-ipod music-player',
    'music-amarok': 'media-show-active-track-amarok',
    'network-wireless': 'gnome-dev-wavelan nm-device-wireless',
    'newline': 'smartnewline',
    'news-subscribe': 'view-pim-news',
    'next': 'gtk-go-back-rtl gtk-go-forward-ltr stock_right',
    'nvidia-card-symbolic': 'prime-indicator-nvidia-symbolic',
    'object': 'gnumeric-group',
    'offline': 'gtk-disconnect',
    'online': 'gtk-connect gtk-network internet-services itmages-open-browser offline-settings podcast-new relationship '
        'stock_timezone',
    'org.perezdecastro.Revolt-status-blink-symbolic': 'revolt-status-blink-symbolic',
    'org.perezdecastro.Revolt-status-online-symbolic': 'revolt-status-online-symbolic',
    'overexposure': 'step_object_Tracer',
    'phone': 'blueman-cellular blueman-smart-phone gnome-phone-manager multimedia-player-apple-ipod-touch '
        'multimedia-player-ipod-touch phone-motorola-droid smartphone stock_cell-phone',
    'player_eject': 'nemo-eject player-eject',
    'player_end': 'end_state gtk-media-next-ltr gtk-media-previous-rtl stock_media-next',
    'player_fwd': 'gtk-media-forward-ltr gtk-media-rewind-rtl kt-start-all stock_media-fwd',
    'player_pause': 'currenttrack_pause gtk-media-pause hb-pause kt-pause stock_media-pause tiny-pause',
    'player_play': 'currenttrack_play gtk-media-play-ltr hb-start kt-start player_start practice-start '
        'preferences-media-playback-amarok stock_media-play tiny-start umbrello_diagram_state',
    'player_record': 'gtk-media-record stock_media-rec',
    'player_rew': 'gtk-media-forward-rtl gtk-media-rewind-ltr stock_media-rew',
    'player_stop': 'gtk-media-stop itmages-stop kt-stop practice-stop stock_media-stop',
    'plugins': 'blueman-plugin gtg-plugin kt-plugins slideshow-plugin subsystem',
    'preview': 'dialog-icon-preview document-edit-verify filequickprint gtk-print-preview project_show rabbitvcs-show_log '
        'stock_print-preview wizard_pdftools',
    'printer': 'cs-printer cups cups-launcher cupsprinter foomatic-gui-logo gnome-cups-manager gnome-dev-printer gtklp '
        'gtklpq kdeprint_printer kjobviewer kprinter kprinter4 ooo-printer ooo-printeradmin ooo-printeradmin3.0 '
        'openofficeorg-20-printeradmin openofficeorg-printer openofficeorg-printeradmin '
        'openofficeorg23-printeradmin openofficeorg3-printeradmin openofficeorg3.0-printeradmin '
        'preferences-desktop-printer printer-mdk printer1 printmgr stock_printers system-config-printer vap '
        'xfce-printer yast-printer yast_printer',
    'printer-network': 'printer-remote',
    'rabbitvcs-cleanup': 'rabbitvcs-clear rabbitvcs-resolve',
    'rabbitvcs-commit': 'svn-commit',
    'rabbitvcs-export': 'document-export-ocal stock_task-assigned-to',
    'rabbitvcs-import': 'albumfolder-importimages document-import-ocal stock_task-assigned',
    'rabbitvcs-update': 'svn-update',
    'radio': 'audio-radio',
    'remove': 'gtk-remove im-ban-user kt-remove-feeds media-track-remove-amarok project_remove rabbitvcs-unstage '
        'remove-amarok stock_insert-rule',
    'scriptnew': 'amarok_scripts new-command-alarm view-services-scripted-amarok',
    'settings': 'albumfolder-properties cm_options configuration configure_kile configure_project games-config-custom '
        'games-config-options gtk-preferences hb-presets itmages-settings itmages-utils package_settings '
        'rabbitvcs-dbus rabbitvcs-settings settings-configure step_object_Controller stock_file-properites '
        'stock_folder_properties stock_properties',
    'shape-choose': 'shapes',
    'shuffle': 'dynamic-amarok randomize x-clementine-shuffle',
    'similarartists-amarok': 'view-media-similarartists',
    'smallskip': 'format-line-spacing-normal',
    'spotify-indicator': 'spotify-linux-32',
    'start': 'gtk-goto-first-ltr gtk-goto-last-rtl stock_first',
    'stateshape': 'statetool',
    'step_object_Gas': 'cookies step_object_GasParticle tool_spraycan',
    'step_object_Particle': 'tool_elliptical_selection',
    'step_object_Polygon': 'tool_polygon tool_polyline',
    'stock_last': 'gtk-goto-first-rtl gtk-goto-last-ltr',
    'stock_leave-fullscreen': 'window_nofullscreen',
    'stock_redo': 'gtk-undelete-rtl',
    'stock_shared-by-me': 'stock_shared-to-me umbrello_diagram_collaboration',
    'stock_xfburn-data-copy': 'tools-media-optical-copy',
    'stock_xfburn-format-dvdrw': 'tools-media-optical-burn-image',
    'stop': 'blueman-untrust hb-stop itmages-cancel rabbitvcs-stop stock_stop',
    'straight-connector': 'step_object_Stick x-shape-connection',
    'strong': 'gtk-bold',
    'structure': 'view-process-all-tree view-process-tree',
    'table': 'cell_layout labplot-spreadsheet tool_cellformatting wizard_tabular',
    'tablet': 'blueman-handheld cs-tablet input-tablet',
    'task-new': 'gtg-task-new view-task-add',
    'teams-for-linux-tray': 'teams-tray-noactivity',
    'teams-tray-available': 'teams-tray-onshift',
    'teams-tray-offline': 'teams-tray-offshift',
    'text-field': 'tool_text',
    'text-frame-link': 'tool_references',
    'text-wrap': 'multirow',
    'tool_brush': 'games-config-theme gnumeric-brush',
    'top': 'cloud-upload gtk-goto-top kt-set-max-upload-speed stock_top',
    'touchpad': 'input-touchpad touchpad-indicator',
    'trashcan_empty': 'gnome-dev-trash-empty gnome-fs-trash-empty gnome-stock-trash gnome-stock-trash-empty '
        'stock_trash_empty',
    'trashcan_full': 'gnome-dev-trash-full gnome-fs-trash-empty-accept gnome-fs-trash-full gnome-stock-trash-full '
        'stock_trash_full',
    'uav': 'uav-quadcopter',
    'umbr-message-asynchronous': 'umbr-coll-message-asynchronous',
    'umbr-message-synchronous': 'umbr-coll-message-synchronous',
    'umbrello_diagram_entityrelationship': 'entry-clone',
    'undo': 'gtg-task-undismiss gtk-undelete-ltr stock_undo',
    'unlock': 'gpg gpgsm rabbitvcs-unlock',
    'up': 'bqm-commit collapse gtk-go-up itmages-upload rabbitvcs-push stock_up',
    'usecase': 'tool_ellipse',
    'verb': 'verbatim',
    'view-bank-add': 'view-institution-add',
    'view-bank-delete': 'view-institution-delete',
    'view-bank-edit': 'view-institution-edit',
    'view-grid': 'burst cm_thumbnailsview kstars_guides show-grid view-process-all',
    'view-multiple-objects': 'stock_show-all',
    'view-pim-calendar': 'filename-year-amarok knotes_date view-media-recent view-resource-calendar',
    'view-pim-mail': 'gnumeric-link-email postalcode',
    'view-pim-notes': 'note step_object_Note',
    'view-task': 'gtg-task-done view-pim-tasks',
    'view-task-child': 'view-task-child-add',
    'view-time-schedule': 'filename-last-played umbrello_diagram_sequence',
    'visibility': 'gnumeric-column-unhide gnumeric-row-unhide gnumeric-visible password-show-on quickview '
        'show_table_column show_table_row',
}


# Every name with its drawing; the *-symbolic ones as fills only, for GTK.
PROGRAMS = {}
for _name, _shapes in DRAWINGS.items():
    for _other in [_name, *ALSO.get(_name, '').split()]:
        PROGRAMS.setdefault(_other, filled(_shapes) if _other.endswith('-symbolic') else _shapes)
