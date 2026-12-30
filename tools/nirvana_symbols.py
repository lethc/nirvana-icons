"""The *-symbolic icons that GTK applications ask for, in the rounded style.

Toolbars, menus and side panes of GTK programs use names that end in -symbolic: actions, devices, file
types, categories, emblems and settings panels. Most say the same as an action or a status that is already
drawn, so they take that drawing; the rest is drawn here. As in nirvana_status.py, each drawing is written
with strokes, turned into fills, and put over the Sevi file of the same name.

Two groups stay as they are: the places that have an original Deepin symbol (user-home-symbolic,
folder-music-symbolic...) and the logos of one program or brand.
"""
import nirvana_actions as actions
import nirvana_status as status
from nirvana_actions import ICONS
from nirvana_actions_code import HAMMER
from nirvana_actions_daily import rounded_polygon
from nirvana_actions_more import BUBBLE, ENVELOPE, FOLDER, PAGE
from nirvana_outline import mirrored, outline_path
from nirvana_shapes import FRAME, body, circle, rect
from nirvana_status import (ALL_RAYS, BELL, BLUETOOTH, CAMERA, CAPS, CHECK_CIRCLE, CLOCK, CLOUD, DISC, LAPTOP, LOW_CLOUD, MICROPHONE,
                            MONITOR, NUMBER, PHONE, PIN, PLUG, RING, STOPWATCH, SUN_BEHIND, TABLET, TOUCHPAD, WRAP, battery, names, off,
                            plain, quiet, red)

SUFFIX = '-symbolic'
DRAWINGS = []


def draw(shapes, text):
    """A drawing and the names that take it, written without their -symbolic ending."""
    DRAWINGS.append((shapes, [name+SUFFIX for name in names(text)]))


def mirror(shapes):
    return [(paint, mirrored(path)) for paint, path in shapes]


def dots(*centres, radius=1.3, paint='d'):
    return [(paint, circle(x, y, radius)) for x, y in centres]


def bold(path, width=3.):
    """A letter with a thick line."""
    return [('d', outline_path(path, width))]


def star(x, y, radius):
    from math import cos, radians, sin
    points = [(x+r*cos(radians(a)), y+r*sin(radians(a)))
              for i in range(10) for a, r in ((-90+36*i, radius if i % 2 == 0 else radius*.48),)]
    return rounded_polygon(points, 1)


PLUS = [('s', 'M18.6 15.8v5.2M16 18.4h5.2')]
MINUS = [('s', 'M16 18.4h5.2')]
TICK = [('s', 'M4.8 12.8l4.6 4.6L19.2 7')]
DOWN_CIRCLE = body(RING) + [('s', 'M12 8v8M8.6 12.8 12 16.2l3.4-3.4')]
LINED_PAGE = PAGE + [('s', 'M8.6 12h6.8M8.6 15.6h4.6')]
BOOK = body('M12 6.6C10 5.2 7 4.8 3.8 5.2v12.6c3.2-.4 6.2 0 8.2 1.4 2-1.4 5-1.8 8.2-1.4V5.2C17 4.8 14 5.2 12 6.6z') + [('s', 'M12 6.6v12.6')]
PUZZLE = body('M5.6 8.2h3.7a2.3 2.3 0 1 1 4.2 0h3.7a1.4 1.4 0 0 1 1.4 1.4v2.9a2.3 2.3 0 1 0 0 4.2v2.5a1.4 1.4 0 0 1-1.4 1.4H5.6a1.4 1.4 0 0 1-1.4-1.4V9.6a1.4 1.4 0 0 1 1.4-1.4z')
HEART = 'M12 20C7 16.4 3.6 13.2 3.6 9.3A4.5 4.5 0 0 1 8 4.7c1.7 0 3.1.9 4 2.3.9-1.4 2.3-2.3 4-2.3a4.5 4.5 0 0 1 4.4 4.6C20.4 13.2 17 16.4 12 20z'
TARGET = [('s', circle(12, 12, 5.6)), ('d', circle(12, 12, 2)), ('s', 'M12 3.4v3M12 17.6v3M3.4 12h3M17.6 12h3')]
FACE = body(RING) + dots((9.2, 10), (14.8, 10), radius=1.15) + [('s', 'M8.4 14.2a4.2 4.2 0 0 0 7.2 0')]
TRAY = body('M4 13.4h4l1.4 2.4h5.2l1.4-2.4h4v3.8a2.8 2.8 0 0 1-2.8 2.8H6.8A2.8 2.8 0 0 1 4 17.2z')
FILM = body(rect(3.8, 4.4, 16.4, 15.2, 2.8)) + [('s', 'M8 4.4v15.2M16 4.4v15.2M3.8 9.4H8M3.8 14.6H8M16 9.4h4.2M16 14.6h4.2')]
NOTE = body(circle(7.2, 17, 2.7)) + body(circle(16.8, 15.2, 2.7)) + [('s', 'M9.9 17V6.6l9.6-2v10.6')]
PALETTE = body('M12 3.8a8.25 8.25 0 1 0 0 16.5c1.3 0 1.9-.9 1.6-1.9-.4-1.4.3-2.6 1.9-2.6h2.2a2.7 2.7 0 0 0 2.7-2.8C20.2 7.6 16.6 3.8 12 3.8z') \
    + dots((8, 12.4), (9.6, 8.4), (14, 7.8), radius=1.15)
GAMEPAD = body('M7.6 6.8h8.8a4.6 4.6 0 0 1 4.5 3.7l.8 4.6a2.5 2.5 0 0 1-4.3 2.1L15.6 15H8.4l-1.8 2.2a2.5 2.5 0 0 1-4.3-2.1l.8-4.6a4.6 4.6 0 0 1 4.5-3.7z') \
    + [('s', 'M8.4 9.4v3M6.9 10.9h3')] + dots((14.8, 11.8), (17, 10), radius=1.05)
PHOTO_CAMERA = body('M6 7.4h2.2l1.2-1.9a1.4 1.4 0 0 1 1.2-.7h2.8a1.4 1.4 0 0 1 1.2.7l1.2 1.9H18a2.6 2.6 0 0 1 2.6 2.6v6.6a2.6 2.6 0 0 1-2.6 2.6H6a2.6 2.6 0 0 1-2.6-2.6V10A2.6 2.6 0 0 1 6 7.4z')
DRIVE = body('M3.9 14.4 6.2 7a2.2 2.2 0 0 1 2.1-1.6h7.4A2.2 2.2 0 0 1 17.8 7l2.3 7.4') \
    + body(rect(3.4, 13, 17.2, 6.2, 2.6)) + dots((16.8, 16.1), radius=1.1)
STICK = body(rect(6.8, 9.4, 10.4, 11.2, 2.8)) + [('s', 'M9 9.4V4.8a1.2 1.2 0 0 1 1.2-1.2h3.6A1.2 1.2 0 0 1 15 4.8v4.6')]
CARD = body('M10.4 3.6H16a2.5 2.5 0 0 1 2.5 2.5v11.8a2.5 2.5 0 0 1-2.5 2.5H8a2.5 2.5 0 0 1-2.5-2.5V8.4z')
PLATTER = body(RING) + [('s', circle(12, 12, 2.4))]
# The disc with its lower right part open, for a mark.
OPEN_PLATTER = [('f', RING), ('s', 'M20.4 11.6A8.4 8.4 0 1 0 11.6 20.4'), ('s', circle(12, 12, 2.2))]
SERVER = body(rect(4, 4, 16, 7, 2.4)) + body(rect(4, 13, 16, 7, 2.4)) + dots((7.6, 7.5), (7.6, 16.5), radius=1.1) + [('s', 'M13 7.5h3.6M13 16.5h3.6')]
HEADPHONES = [('s', 'M4.6 14v-1.8a7.4 7.4 0 0 1 14.8 0V14')] + body(rect(3.8, 13.2, 4, 6.2, 1.9)) + body(rect(16.2, 13.2, 4, 6.2, 1.9))
BOX_3D = body('M4.4 8.6 6.2 5a1.8 1.8 0 0 1 1.6-1h8.4a1.8 1.8 0 0 1 1.6 1l1.8 3.6v8.8a2.6 2.6 0 0 1-2.6 2.6H7a2.6 2.6 0 0 1-2.6-2.6z') \
    + [('s', 'M4.4 8.6h15.2M12 4v4.6M9.6 12.4h4.8')]
GRID = [part for x in (4, 13.4) for y in (4, 13.4) for part in body(rect(x, y, 6.6, 6.6, 1.9))]
FLASK = body('M9.8 3.8h4.4M10.4 3.8v5.4L5.5 17a2.1 2.1 0 0 0 1.8 3.2h9.4a2.1 2.1 0 0 0 1.8-3.2l-4.9-7.8V3.8') + [('s', 'M7.6 14.6h8.8')]
CAP = body('M12 5 21 9.2l-9 4.2-9-4.2z') + [('s', 'M6.8 11.2v4.6c1.4 1.4 3.2 2 5.2 2s3.8-.6 5.2-2v-4.6M21 9.2v5.2')]
CASE = body(rect(3.6, 7.4, 16.8, 12, 2.8)) + [('s', 'M8.8 7.4V6a1.8 1.8 0 0 1 1.8-1.8h2.8A1.8 1.8 0 0 1 15.2 6v1.4M3.6 12.6h16.8M12 11.6v2')]
CHAT = body(BUBBLE)
MAP = body('M3.8 6.8 9.2 4.4l5.6 2.4 5.4-2.4v12.8l-5.4 2.4-5.6-2.4-5.4 2.4z') + [('s', 'M9.2 4.4v12.8M14.8 6.8v12.8')]
TERMINAL = body(FRAME) + [('s', 'M7.4 9.2l3 2.8-3 2.8M12.8 15h4')]
CALCULATOR = body(rect(5, 3.4, 14, 17.2, 3)) + [('s', 'M8.6 7.4h6.8')] \
    + dots((8.8, 12), (12, 12), (15.2, 12), (8.8, 16.4), (12, 16.4), (15.2, 16.4), radius=1.05)
CONTACTS = ICONS['address-book-new']
PULSE = body(FRAME) + [('s', 'M6.6 12.4h2.2l1.8-3.6 2.6 6.4 1.8-2.8h2.4')]
NOTEPAD = body(rect(4.6, 5, 14.8, 15.4, 3)) + [('s', 'M8.6 3.6v2.8M12 3.6v2.8M15.4 3.6v2.8M8.4 11h7.2M8.4 15h4.4')]
WINDOW = body(FRAME) + [('s', 'M3.5 9h17')] + dots((6.6, 6.8), radius=.9)
KEYBOARD = ICONS['configure-shortcuts']
SHARE_SCREEN = MONITOR + [('s', 'M12 12.8V7.8M9.6 9.8 12 7.6l2.4 2.2')]
ACCESS = body(RING) + dots((12, 7.6), radius=1.25) + [('s', 'M7.8 10.4c2.8.8 5.6.8 8.4 0M12 11v2.8M12 13.8l-1.9 3.2M12 13.8l1.9 3.2')]
PRIVACY = body('M12 3.8c4.4 0 7.2 1.9 7.2 5.8 0 5-3.4 8.8-7.2 10.6-3.8-1.8-7.2-5.6-7.2-10.6 0-3.9 2.8-5.8 7.2-5.8z') + [('s', 'M7.8 10.6c1-.9 2.2-.9 3.2 0M13 10.6c1-.9 2.2-.9 3.2 0M10 15c1.3.7 2.7.7 4 0')]
THERMOMETER = body('M9.4 13V6.2a2.6 2.6 0 0 1 5.2 0V13a4.4 4.4 0 1 1-5.2 0z') + [('d', circle(12, 16.6, 2)), ('s', 'M12 9v7')]
CHIP = body(rect(6.4, 6.4, 11.2, 11.2, 2.4)) + [('s', 'M9.4 6.4V3.6M14.6 6.4V3.6M9.4 20.4v-2.8M14.6 20.4v-2.8M6.4 9.4H3.6M6.4 14.6H3.6M20.4 9.4h-2.8M20.4 14.6h-2.8'),
                                                ('d', rect(10, 10, 4, 4, 1))]
TRASH = plain(ICONS['trash-empty'])

# --- names whose action or status drawing says the same
SAME = names('''address-book-new align-horizontal-{center,left,right,left-to-anchor,right-to-anchor}
    align-vertical-{top,center,bottom,top-to-anchor,bottom-to-anchor} application-exit application-menu appointment-new archive bookmark-new
    call-{start,stop,voicemail} contact-new
    document-{edit,new,open,print,print-preview,properties,import,export,save,save-as,send}
    edit-{clear-all,clear,copy,cut,delete,find,find-replace,flag,paste,undo,redo,select-all,select} folder-new folder-open
    format-indent-{less,more} format-justify-{left,center,right,fill}
    format-text-{bold,italic,underline,strikethrough,direction-ltr,direction-rtl} globe go-{first,last,top,bottom,jump}
    help-{about,contents} insert-{image,link,text} link list-{add,remove}
    mail-{archive,mark-important,mark-notjunk,mark-junk,mark-read,mark-unread,message-new,send-receive,send,sent,flag,forward,reply-all,reply-sender}
    media-{eject,record,playback-start,playback-pause,playback-stop,seek-backward,seek-forward,skip-backward,skip-forward}
    object-{flip-horizontal,flip-vertical,group,ungroup,inverse,rotate-left,rotate-right}
    path-{break-apart,combine,difference,division,exclusion,intersection,union} process-stop search
    selection-{bottom,lower,raise,top} sidebar-places system-{lock-screen,log-out,run,suspend,switch-user,users} tab-new tag tag-new tools tools-check-spelling
    view-{filter,fullscreen,presentation,refresh,restore,sort-ascending,sort-descending}
    window-{close,maximize,minimize,restore,new,keep-above,keep-below,pin,unpin,shade,unshade}
    zoom-{in,out,original,fit-best}''')
for _name in SAME:
    draw(plain(ICONS[_name]), _name)

# --- names that share the drawing of another one
for _drawing, _names in {
    'archive-extract': 'extract-archive', 'archive-insert': 'add-files-to-archive', 'bookmark-new': 'bookmark-add file-library',
    'bookmarks': 'ephy-bookmarks', 'call-stop': 'call-end', 'color-picker': 'color-select colorimeter-colorhug', 'edit-comment': 'xapp-annotations-text',
    'dialog-text-and-font': 'font-select', 'document-properties': 'document-page-setup', 'document-import': 'document-revert', 'document-export': 'document-revert-rtl export',
    'document-print': 'scan-type-adf printer{,-network}', 'documentinfo': 'help-info', 'draw-highlight': 'xapp-format-text-highlight',
    'edit-clear-list': 'list-remove-all', 'edit-find': 'file-search preferences-system-search', 'edit-flag': 'flag marker', 'edit-rename': 'edit list-edit mail-drafts',
    'tag': 'edit-tag ephy-bookmark-tag', 'window-shade': 'collapse-all', 'window-unshade': 'expand-all', 'format-font-size-less': 'format-text-smaller', 'format-font-size-more': 'format-text-larger',
    'format-list-unordered': 'format-unordered-list view-list{,-bullet}',
    'format-indent-less': 'format-indent-more-rtl', 'format-indent-more': 'format-indent-less-rtl',
    'format-text-color': 'font-color format-toolbar-toggle', 'format-text-direction-ltr': 'format-text-direction',
    'format-text-strikethrough': 'format-text-strikethrough-fr', 'format-text-underline-squiggle': 'xapp-annotations-squiggly',
    'go-first': 'go-last-rtl go-jump-rtl', 'go-last': 'go-first-rtl', 'go-home': 'twitter-home', 'go-jump-today': 'calendar-go-today',
    'go-next-symbolic': 'go-previous-rtl', 'go-previous-symbolic': 'go-next-rtl', 'help-about': 'gtk-about',
    'help-contents': 'view-dual gnome-help help-app help-browser help org.gnome.Yelp system-help', 'help-hint': 'emoji-objects',
    'insert-image': 'view-list-images', 'kdenlive-show-video': 'view-reveal eye-open-negative-filled xapp-prefs-display', 'list-add': 'value-increase',
    'list-remove': 'value-decrease', 'mail-forward': 'forward mail-reply-rtl mail-reply-sender-rtl reply-rtl',
    'mail-reply-sender': 'mail-reply reply forward-rtl mail-forward-rtl', 'mail-reply-all': 'reply-all', 'mail-mark-junk': 'mail-spam',
    'measure': 'applications-engineering', 'media-repeat-single': 'media-playlist-repeat-once',
    'media-seek-backward': 'media-seek-forward-rtl', 'media-seek-forward': 'media-seek-backward-rtl',
    'media-skip-backward': 'media-skip-forward-rtl', 'media-skip-forward': 'media-skip-backward-rtl', 'merge': 'object-merge',
    'edit-undo': 'edit-redo-rtl', 'edit-redo': 'edit-undo-rtl', 'object-crop': 'image-crop', 'object-flip-horizontal': 'image-flip-horizontal view-mirror',
    'object-flip-vertical': 'image-flip-vertical', 'object-inverse': 'image-invert', 'object-rotate-left': 'image-rotate-left',
    'object-rotate-right': 'image-rotate{,-right}', 'object-unlocked': 'screensaver-unlock', 'show-menu': 'open-menu',
    'system-suspend-hibernate': 'system-hibernate preferences-desktop-screensaver', 'system-switch-user': 'screensaver-switch-users', 'tab-detach': 'detach window-pop-out',
    'tools': 'applications-utilities', 'tools-check-spelling': 'error-correct accessories-dictionary', 'tools-report-bug': 'bug apport error-app',
    'tools-wizard': 'special-effects', 'transform-move': 'image-navigator object-move nemo-desktop-scale', 'transform-scale': 'image-resize',
    'view-filter': 'filter view-filter-rtl', 'view-hidden': 'view-conceal eye-not-looking', 'view-list-tree': 'sidebar-tree',
    'view-presentation': 'xapp-diaporama x-office-presentation', 'view-preview': 'image-x-generic media-image emblem-photos folder-images xapp-prefs-preview eog multimedia-photo-viewer '
    'gallery-app gnome-photos org.gnome.Photos image-viewer-app image-viewer org.gnome.eog shotwell multimedia-photo-manager preferences-desktop-wallpaper',
    'view-refresh': 'emblem-synchronizing arch-unknown', 'window-close': 'close', 'window-new': 'application-add', 'window-pin': 'view-pin xapp-pin',
    'window-unpin': 'xapp-unpin', 'zoom-fit-best': 'view-zoom-fit', 'zoom-fit-height': 'view-zoom-fit-height', 'zoom-fit-width': 'view-zoom-fit-width',
    'zoom-in': 'view-zoom-in', 'zoom-out': 'view-zoom-out', 'zoom-original': 'view-zoom-original', 'edit-download': 'folder-download',
    'document-share': 'send-to emblem-shared folder-publicshare preferences-desktop-sharing preferences-system-sharing',
    'document-new-from-template': 'folder-templates', 'character-set': 'config-language preferences-desktop-locale font-x-generic preferences-desktop-font xapp-text-case keyboard-layout-filled '
    'accessories-character-map gnome-characters org.gnome.Characters',
    'configure-toolbars': 'xapp-prefs-toolbar', 'document-save': 'media-floppy media-zip',
    'globe': 'applications-internet internet-web-browser org.gnome.Epiphany web-browser webbrowser-app',
    'mail-archive': 'internet-mail org.gnome.Geary', 'network-connect': 'preferences-system-network-proxy',
    'preferences-system': 'emblem-system applications-system application-x-executable gnome-control-center org.gnome.Settings preferences-desktop preferences-system '
    'preferences-other settings-app system-settings xapp-prefs-behavior configurator-app ca.desrt.dconf-editor dconf-editor session-properties',
    'view-calendar': 'calendar-app calendar gnome-calendar office-calendar org.gnome.Calendar text-calendar vcalendar x-office-calendar',
    'mail-message': 'evolution mail-app org.gnome.Evolution',
}.items():
    draw(plain(ICONS[_drawing]), _names)

# --- actions
draw(body(RING)+[('s', 'M6.4 6.4l11.2 11.2')], 'action-unavailable')
draw(DOWN_CIRCLE, 'browser-download aptdaemon-download arch-lit')
draw(plain(ICONS['system-log-out']), 'brisk_system-log-out')
draw([('s', 'M7 8.6l5-5 5 5M7 15.4l5 5 5-5')], 'ca.desrt.dconf-editor.big-rows')
draw([('s', 'M7 4l5 5 5-5M7 20l5-5 5 5')], 'ca.desrt.dconf-editor.small-rows')
draw(PHOTO_CAMERA+[('s', 'M9 12.6a3.2 3.2 0 0 1 5.8-1M15 14a3.2 3.2 0 0 1-5.8 1')], 'camera-switch')
draw(quiet(CAPS), 'caps-lock-off')
draw(quiet(NUMBER), 'num-lock-off')
draw([('s', 'M4 6h16M4 11h5.6M4 16h4.6'), ('s', circle(15.2, 14.6, 3.6)), ('s', 'M17.9 17.3l2.7 2.7')], 'category-search')
draw(CLOCK, 'change-date preferences-system-time slideshow clock-app gnome-clocks org.gnome.Clocks org.gnome.clocks')
draw(CHAT+[('s', 'M12 7.6v5.8M9.1 10.5h5.8')], 'chat-message-new')
draw(CHAT, 'comment internet-chat empathy messaging-app org.gnome.Empathy')
draw([('s', 'M2.8 12.8l4 4 8.4-9M12 16.2l.8.6 8.4-9')], 'dino-double-tick')
draw(TICK, 'dino-tick object-select emblem-ok')
draw(mirror(ICONS['edit-clear']), 'edit-clear-rtl')
draw(mirror(ICONS['mail-reply-all']), 'reply-all-rtl')
draw(mirror(ICONS['media-playback-start']), 'media-playback-start-rtl')
draw(BOOK+[('s', 'M6.8 9.6c.8 0 1.5.1 2.2.3M6.8 13.2c.8 0 1.5.1 2.2.3M17.2 9.6c-.8 0-1.5.1-2.2.3M17.2 13.2c-.8 0-1.5.1-2.2.3')],
     'ephy-reader-mode ebook-reader-app gnome-books org.gnome.Books evince org.gnome.Evince docviewer-app')
draw(PUZZLE, 'extension application-x-addon xapp-prefs-plugins extensions')
draw(body(star(10.6, 10.8, 8))+PLUS, 'favorite-new new-star star-new xapp-favorite')
draw(body(star(10.6, 10.8, 8))+MINUS, 'xapp-unfavorite')
draw([('s', circle(12, 12, 7.4))], 'fcitx-fullwidth-active')
draw([('sf', circle(12, 12, 7.4))], 'fcitx-fullwidth-inactive')
_PUNCTUATION = [('s', circle(7.6, 12, 3)), ('s', circle(16, 10.4, 2.4)), ('s', 'M18.4 10.4c0 3-1 5.2-3 6.8')]
draw(_PUNCTUATION, 'fcitx-punc-active')
draw(quiet(_PUNCTUATION), 'fcitx-punc-inactive')
draw(KEYBOARD, 'fcitx-kbd fcitx-vk-active input-keyboard preferences-desktop-keyboard preferences-desktop-keyboard-shortcuts')
draw(quiet(KEYBOARD), 'fcitx-vk-inactive')
draw(body(rect(5, 3.6, 14, 16.8, 3))+[('s', 'M9 3.6v16.8M12.4 8h3.2')], 'file-catalog')
draw(TARGET, 'find-location')
draw(quiet(body(FRAME))+[('d', rect(3.5, 4.5, 17, 4.4, 2))], 'focus-top-bar')
draw(quiet(body(FRAME))+dots((10.4, 8), (13.6, 8), (16.8, 8), radius=1.1), 'focus-legacy-systray')
draw([('sf', 'M15.4 17.4v.2a2.6 2.6 0 0 1-2.6 2.6H6.4a2.6 2.6 0 0 1-2.6-2.6v-6.4a2.6 2.6 0 0 1 2.6-2.6h.2')]+body(rect(8.4, 4, 12, 11.6, 2.8))+[('s', 'M8.4 8.2h12')],
     'focus-windows')
draw([('s', 'M11 6.6h9M11 12h5.6M11 17.4h9M4.2 5.4l1.8-1.2v5.4M4 14.8a1.8 1.8 0 1 1 3.1 1.2L4 19.8h3.6')], 'format-ordered-list view-list-ordered')
draw([('s', 'M10.4 6h10M15.4 6v13M3.6 11.4h6.6M6.9 11.4V19')], 'font-size')
draw(bold('M7 18.4V5.6l10 12.8V5.6'), 'format-text-bold-es')
draw(bold('M16.8 8A6 6 0 1 0 18 12.6h-4.6'), 'format-text-bold-fr')
draw([('s', 'M17 8.4c-.6-2-2-3-4-2.9-3.6.3-6 4.2-6 7.8 0 3.2 1.7 5.3 4.4 5.2 1.6-.1 2.9-.8 4-2.2')], 'format-text-italic-es')
draw([('s', 'M16 6.2c-1-1.2-2.4-1.8-4.1-1.8-2.3 0-3.9 1.1-3.9 3 0 3.9 8.2 2 8.2 5.8 0 2-1.8 3-4.2 3-1.8 0-3.3-.6-4.4-1.8M6.4 20.4h11.2')], 'format-text-underline-fr')
_PLAIN_TEXT = [('s', 'M5 7.4V5h12.4v2.4M11.2 5v13.6M8.6 18.6h4.6')]
draw(_PLAIN_TEXT+[('s', 'M16 14.6l4.6 4.6M20.6 14.6 16 19.2')], 'format-text-{clear,remove}-formatting')
draw(quiet(_PLAIN_TEXT)+[('sf', 'M16 14.6l4.6 4.6M20.6 14.6 16 19.2')], 'format-text-remove')
draw([('d', HEART), ('s', HEART)], 'heart-filled emblem-favorite')
draw([('s', 'M4 4.4v12.8a2.8 2.8 0 0 0 2.8 2.8H20'), ('d', rect(7.4, 11.6, 2.8, 5, .9)), ('d', rect(11.6, 6.4, 2.8, 10.2, .9)), ('d', rect(15.8, 9.4, 2.8, 7.2, .9))],
     'histogram gnome-usage org.gnome.Usage usage-app')
draw(body(FRAME)+dots((8, 8.8), (12, 8.8), (16, 8.8), (10, 12), (14, 12), (8, 15.2), (12, 15.2), (16, 15.2), radius=.95), 'image-denoise')
draw(body(FRAME)+[('s', 'M7 16.2c5.4 0 4.6-8.4 10-8.4')], 'image-filter')
draw(red(ICONS['kdenlive-show-video']), 'image-red-eye')
draw(body(rounded_polygon([(12, 4.4), (20.4, 19), (3.6, 19)], 1.8)), 'image-sharpen')
draw(body(rounded_polygon([(3.6, 8), (18, 4.4), (20.4, 16), (6, 19.6)], 2))+[('sd', 'M6.6 12h11.4')], 'image-straighten object-straighten')
draw(FACE, 'insert-emoticon emoji-body')
draw(body(circle(12, 7.8, 4))+body(rounded_polygon([(4, 14.4), (10, 14.4), (10, 20.2), (4, 20.2)], 1.4))+body(rounded_polygon([(17, 13.6), (20.8, 20.2), (13.2, 20.2)], 1.2)),
     'insert-object')
draw([('s', 'M19.4 6.4v4.2a3.4 3.4 0 0 1-3.4 3.4H5M8.8 10.2 5 14l3.8 3.8')], 'keyboard-enter')
draw(body('M12 4.4l7 7.6h-3.8v6.6H8.8V12H5z'), 'keyboard-shift-filled')
draw(dots(*((x, y) for x in (9, 15) for y in (6.4, 12, 17.6)), radius=1.5), 'list-drag-handle')
draw(PIN, 'location mark-location')
draw(MAP, 'map gnome-maps maps-app org.gnome.Maps')
draw(TRAY+[('s', 'M12 3.8v7.4M8.8 8.2l3.2 3.2 3.2-3.2')], 'inbox mail-inbox')
draw(TRAY+[('s', 'M12 11.4V4M8.8 7 12 3.8 15.2 7')], 'mail-outbox outbox')
draw(body(rect(3.6, 4, 15.4, 10.8, 2.8))+[('s', 'M4.8 6.2l6.5 4.4 6.5-4.4M10.4 19h9.6M17.4 16.4 20 19l-2.6 2.6')], 'mail-move')
draw([('s', 'M6.4 4v4.6M6.4 13.4V20M12 4v8.6M12 17.4V20M17.6 4v1.6M17.6 10.4V20'), ('s', circle(6.4, 11, 2.2)), ('s', circle(12, 15, 2.2)), ('s', circle(17.6, 8, 2.2))],
     'media-eq multimedia-equalizer multimedia-volume-control gnome-tweak-tool org.gnome.Tweaks org.gnome.tweaks tweaks-app unity-tweak-tool utilities-tweak-tool')
draw(body(rounded_polygon([(5.4, 8.4), (18.6, 8.4), (12, 16)], 1))+[('s', 'M5.4 4.8h13.2')], 'media-mount')
draw(body(rect(4.4, 4.4, 15.2, 15.2, 3.4))+[('s', 'M8.6 15.8h6.8'), ('d', rounded_polygon([(12, 7.8), (16, 12.8), (8, 12.8)], .8))], 'mount-archive')
draw(body(rounded_polygon([(4, 6), (12.4, 12), (4, 18)], 1.4))+[('s', 'M15.8 6.4v11.2M19.8 6.4v11.2')], 'media-playback-play-pause')
draw(body(FRAME)+[('s', 'M7 15.6h5M15 15.6h2M7 12h2M12 12h5')], 'media-view-subtitles')
draw([('s', 'M6 4.4v15.2M12 4.4v15.2M18 4.4v15.2')], 'nemo-auto-arrange')
draw(dots((6.4, 12), (12, 12), (17.6, 12), radius=1.6), 'nemo-horizontal-layout view-more-horizontal')
draw(dots((4.4, 12), (12, 12), (19.6, 12), radius=1.6), 'nemo-horizontal-layout-wide')
draw(dots((12, 6.4), (12, 12), (12, 17.6), radius=1.6), 'nemo-vertical-layout view-more')
draw(dots((12, 4.4), (12, 12), (12, 19.6), radius=1.6), 'nemo-vertical-layout-wide')
draw(BELL, 'notification-alert twitter-mentions preferences-system-notifications')
draw(PALETTE, 'palette applications-graphics preferences-color')


def small_triangle(*points):
    path = rounded_polygon(points, .8)
    return [('d', path), ('s', path)]


draw(small_triangle((7.4, 10), (16.6, 10), (12, 14.8)), 'pan-down')
draw(small_triangle((7.4, 14), (12, 9.2), (16.6, 14)), 'pan-up')
draw(small_triangle((10, 7.4), (14.8, 12), (10, 16.6)), 'pan-end')
draw(small_triangle((14, 7.4), (14, 16.6), (9.2, 12)), 'pan-start')
_PANE = 'M9 4.5H7A3.5 3.5 0 0 0 3.5 8v8A3.5 3.5 0 0 0 7 19.5h2z'
draw(body(FRAME)+[('s', 'M9 4.5v15'), ('d', _PANE)], 'sidebar-show')
draw(body(FRAME)+[('s', 'M9 4.5v15')], 'sidebar-hide view-sidebar view-left-pane')
draw(body(FRAME)+[('s', 'M10.4 8.8l3.2 3.2-3.2 3.2')], 'pane-hide')
draw(body(FRAME)+[('s', 'M13.6 8.8 10.4 12l3.2 3.2')], 'pane-show')
draw(body(FRAME)+[('s', 'M15 4.5v15')], 'view-right-pane')
draw(body(FRAME)+[('s', 'M3.5 9.4h17')], 'view-top-pane')
draw(body(FRAME)+[('s', 'M3.5 14.6h17')], 'view-bottom-pane')
draw(body(FRAME)+[('s', 'M9.2 4.5v15M14.8 4.5v15')], 'view-column')
draw([part for x, y in ((4, 4), (13.4, 4), (4, 13.4)) for part in body(rect(x, y, 6.6, 6.6, 1.6))]+dots((14.6, 14.6), (19, 14.6), (16.8, 16.8), (14.6, 19), (19, 19), radius=1.1),
     'qrscanner')
draw(STOPWATCH, 'scan-type-batch tools-timer')
_TURNING = body(rounded_polygon([(12, 6), (18, 12), (12, 18), (6, 12)], 1.6)) + [('s', 'M3.8 9.6a8.6 8.6 0 0 1 5.8-5.8M20.2 14.4a8.6 8.6 0 0 1-5.8 5.8')]
draw(_TURNING, 'screen-rotate-auto-on')
draw(off(_TURNING), 'screen-rotate-auto-off')
draw(body(rounded_polygon([(8, 5), (16, 12), (16, 19), (8, 19)], 1)), 'selection-end')
draw(body(rounded_polygon([(8, 5), (16, 5), (16, 19), (8, 12)], 1)), 'selection-start')
draw(body(rounded_polygon([(8.6, 3.8), (15.4, 3.8), (20.2, 8.6), (20.2, 15.4), (15.4, 20.2), (8.6, 20.2), (3.8, 15.4), (3.8, 8.6)], 1.2))
     + [('s', 'M12 7.8v5')]+dots((12, 16.2), radius=1.1), 'spam')
draw(ENVELOPE, 'twitter-dm')
draw(body(RING)+[('s', circle(12, 10, 2.7)), ('s', 'M6.9 18.2a5.4 5.4 0 0 1 10.2 0')], 'twitter-profile user-info')
draw([('d', rect(x, y, 3.8, 3.8, 1.2)) for x in (4, 10.1, 16.2) for y in (4, 10.1, 16.2)], 'view-app-grid preferences-desktop-apps')
draw([part for x in (3.2, 9.4, 15.6) for y in (5, 13.4) for part in body(rect(x, y, 4.4, 5.6, 1.3))], 'view-compact')
draw(body(rect(5.4, 8.6, 13.2, 6.8, 2))+[('s', 'M5.4 3v.6a2 2 0 0 0 2 2h9.2a2 2 0 0 0 2-2V3M5.4 21v-.6a2 2 0 0 1 2-2h9.2a2 2 0 0 1 2 2v.6')], 'view-continuous')
draw(body(rect(7.6, 6.4, 8.8, 11.2, 2.2))+[('s', 'M4.6 8v8M19.4 8v8')], 'view-coverflow')
draw(GRID, 'view-grid')
draw([('s', 'M8.4 5h11.2M8.4 9.7h11.2M8.4 14.3h11.2M8.4 19h11.2')]+dots((4.6, 5), (4.6, 9.7), (4.6, 14.3), (4.6, 19), radius=1.1), 'view-list-compact')
draw(FILM, 'view-list-video media-video video-x-generic emblem-videos multimedia-video-player mediaplayer-app org.gnome.Totem totem')
draw([('s', 'M8 3.8h8.6A3.4 3.4 0 0 1 20 7.2v9')]+body(rect(4, 7, 12.8, 13.2, 3)), 'view-paged')
draw([('s', 'M4 8h16M15 3.4 19.8 8 15 12.6')]+dots((6, 17.6), (12, 17.6), (18, 17.6), radius=1.5), 'xapp-go-history-next')
draw([('s', 'M4 8h16M9 3.4 4.2 8 9 12.6')]+dots((6, 17.6), (12, 17.6), (18, 17.6), radius=1.5), 'xapp-go-history-previous')
draw([('s', 'M4 14v3a1.8 1.8 0 0 0 1.8 1.8h12.4A1.8 1.8 0 0 0 20 17v-3'), ('s', circle(8, 10.6, 2.6)), ('s', 'M10.6 7.8v5.4M14.4 5v8.2'), ('s', circle(17, 10.6, 2.6))],
     'xapp-search-entire-word')
draw(WRAP, 'xapp-search-wrap')
draw(dots((6.6, 17.4), radius=1.7)+[('s', 'M14.8 4.6v9.6M10.6 7l8.4 4.8M19 7l-8.4 4.8')], 'xapp-use-regex')

# --- devices
draw(PLUG, 'ac-adapter')
draw([('s', 'M4 3.8v16.4')]+body(rect(4, 6.4, 16.4, 9.8, 2.4))+[('s', circle(11, 11.3, 2.4)), ('s', 'M16.4 9.8v3M8.6 16.2v2.6M12.4 16.2v2.6')], 'audio-card')
draw(HEADPHONES, 'audio-headphones headphones')
draw(HEADPHONES+[('s', 'M18.2 19.4c-.4 1.2-1.4 1.8-2.8 1.8h-2')], 'audio-headset')
draw(MICROPHONE, 'audio-input-microphone')
draw(body(rect(6, 3.2, 12, 17.6, 3))+[('s', circle(12, 14.4, 3.2))]+dots((12, 7.2), radius=1.3), 'audio-speakers')
draw(battery(100), 'battery gnome-power-manager org.gnome.PowerStats power-statistics preferences-system-power')
draw(BLUETOOTH, 'bluetooth preferences-bluetooth')
draw(PHOTO_CAMERA+[('s', circle(12, 13, 3.2))], 'camera-photo accessories-camera camera-app org.gnome.Cheese cheese')
draw(CAMERA, 'camera-video')
draw(body(circle(12, 10, 6.4))+[('s', circle(12, 10, 2.3)), ('s', 'M12 16.4v3.8M7.6 20.2h8.8')], 'camera-web')
draw(LAPTOP, 'computer-laptop laptop')
draw(body(rect(3, 7, 18, 9.4, 3))+[('s', circle(8.8, 11.7, 2.4)), ('s', 'M14.6 10.2h3M14.6 13.2h3M6.4 16.4v1.8M17.6 16.4v1.8')], 'display-projector')
draw(DRIVE, 'drive-harddisk-solidstate drive-harddisk-system baobab disk-usage-app org.gnome.baobab disk-utility-app gnome-disks org.gnome.DiskUtility org.gnome.Disks')
draw(DRIVE+[('s', circle(12, 9.2, 1.4))], 'drive-harddisk-ieee1394')
draw(DRIVE+[('s', 'M12 11V7.6M10.4 8.8 12 7.2l1.6 1.6')], 'drive-harddisk-usb usb-creator-gtk')
draw([part for y in (3.8, 9.5, 15.2) for part in body(rect(4, y, 16, 5, 2))+dots((16.8, y+2.5), radius=.95)], 'drive-multidisk')
draw(body(rect(3.4, 13.6, 17.2, 5.8, 2.6))+[('f', 'M4.9 13.6a7.2 7.2 0 0 1 14.2 0z'), ('s', 'M4.9 13.6a7.2 7.2 0 0 1 14.2 0M10 13.6a2 2 0 0 1 4 0')]+dots((16.8, 16.5), radius=1), 'drive-optical')
draw(body(rect(3.4, 8, 17.2, 8, 3))+dots((16.8, 12), radius=1.1)+[('s', 'M7 12h5')], 'drive-removable-media')
draw(STICK+dots((10.6, 6.6), (13.4, 6.6), radius=.75), 'drive-removable-media-usb media-removable')
draw([('s', 'M5.2 8.4A8.2 8.2 0 0 1 18.8 8.4M4.2 13.4a7.9 7.9 0 0 1 15.6-2.2c.2 1.2.2 2.4.1 3.6M7 17.6c.6-1.7.6-3 .6-4.6a4.4 4.4 0 0 1 8.8 0c0 2.4-.2 4.4-.9 6.4M12 13c0 3-.4 5.2-1.6 7.4')],
     'fingerprint')
draw(dots(*((x, y) for x in (6.6, 12, 17.4) for y in (4.6, 9.6, 14.6)), radius=1.5)+dots((12, 19.6), radius=1.5), 'input-dialpad')
draw(GAMEPAD, 'input-gaming applications-games games-app org.gnome.Games')
draw(body(rect(6.8, 3.2, 10.4, 17.6, 5.2))+[('s', 'M12 6.8v3.4')], 'input-mouse')
draw(body(rect(3.2, 5, 17.6, 14, 3))+[('s', 'M9 15.2l.7-2.6 5-5 1.9 1.9-5 5z')], 'input-tablet pda')
draw(TOUCHPAD, 'input-touchpad')
draw(CARD+[('s', 'M10.6 7.4v2.4M13 7.4v2.4M15.4 7.4v2.4')], 'gnome-dev-media-sdmmc media-flash media-memory-sd')
draw(CARD+[('s', rect(8.8, 11.4, 6.4, 5.6, 1.4)), ('s', 'M12 11.4V17')], 'media-sim-card')
draw(PLATTER, 'media-optical{,-bd,-cd-audio,-dvd}')
draw(OPEN_PLATTER+[('s', circle(16, 19, 1.7)), ('s', 'M17.7 19v-5l3 1.2')], 'media-optical-audio')
draw(OPEN_PLATTER+[('s', rect(14.6, 14.6, 6, 6.2, 1.4)), ('s', 'M16.6 17.7h2')], 'media-optical-data')
draw(OPEN_PLATTER+[('d', rounded_polygon([(15.4, 14.4), (21, 17.8), (15.4, 21.2)], .8))], 'media-optical-video')
draw(body(rect(3.2, 5.6, 17.6, 12.8, 2.8))+[('s', circle(8.6, 11, 2)), ('s', circle(15.4, 11, 2)), ('s', 'M7.4 18.4l1-2.4h7.2l1 2.4')], 'media-tape')
draw(body(rect(3.4, 12.6, 17.2, 6.8, 2.6))+[('s', 'M16.6 12.6V8.4M13.6 6.6a4.2 4.2 0 0 1 6 0')]+dots((7.2, 16), (10.6, 16), radius=1.05), 'modem')
draw(body(rect(6.4, 3, 11.2, 18, 3))+[('s', circle(12, 15, 2.5)), ('s', 'M9.8 6.8h4.4')], 'multimedia-player')
draw(SERVER, 'network-server')
draw(PHONE, 'phone smartphone multimedia-player-apple-ipod-touch phone-{apple-iphone,google-nexus-one,htc-g1-white,palm-pre,samsung-galaxy-s} org.gnome.Shell.Extensions.GSConnect')
draw(TABLET, 'tablet computer-apple-ipad')
draw(body(rect(3.4, 13.4, 17.2, 6, 2.6))+[('s', 'M4.4 13.6 18.6 6.4M7 16.4h6')]+dots((16.8, 16.4), radius=1), 'scanner org.gnome.SimpleScan')
draw(body(rect(3.4, 7.4, 17.2, 12, 3))+[('s', 'M8.4 3.8 12 7.4l3.6-3.6')], 'tv')
draw(body(rect(5.4, 3.4, 13.2, 17.2, 3))+[('s', 'M13 7.4l-3.4 5h4.8l-3.4 5')], 'uninterruptible-power-supply')
draw(MONITOR, 'video-display preferences-desktop-display')

# --- file types
draw(body('M12.4 17H6a2.6 2.6 0 0 1-2.6-2.6V7A2.6 2.6 0 0 1 6 4.4h12A2.6 2.6 0 0 1 20.6 7v3')+[('s', 'M7 8.4h8M7 12h3.4'), ('s', circle(16.8, 14.4, 2.6)), ('s', 'M15.4 16.8v3.8l1.4-1 1.4 1v-3.8')],
     'application-certificate')
draw(PAGE+[('s', 'M8.6 13a4.4 4.4 0 0 1 4.4 4.4M8.6 10a7.4 7.4 0 0 1 7.4 7.4')]+dots((9.2, 16.8), radius=1.1), 'application-rss+xml internet-news-reader')
draw(CHIP, 'application-x-appliance freon-gpu-temperature preferences-system-devices')
draw(body(rect(3.2, 5.4, 17.6, 13.2, 3))+[('s', 'M3.2 9.8h17.6M6.8 14.8h3.6')], 'credit-card payment-card')
draw(NOTE, 'audio-x-generic media-audio emblem-music folder-sound mpi multimedia-audio-player gnome-music music-app org.gnome.Music')
draw(BOX_3D, 'package-x-generic folder-applications file-roller org.gnome.ArchiveManager packages-app gnome-software system-software-install software-properties{,-gtk}')
draw([('s', 'M4 6h16M4 11h8.4M4 16h5')]+body(circle(14.6, 17.4, 2.3))+[('s', 'M16.9 17.4v-7l3.4 1.4')], 'playlist org.gnome.Lollypop-play-queue')
draw([('s', 'M12 4v16M8 20h8M5.4 6.4h13.2')]+body('M2.8 13l2.6-6.4L8 13a2.8 2.8 0 0 1-5.2 0z')+body('M16 13l2.6-6.4 2.6 6.4a2.8 2.8 0 0 1-5.2 0z'), 'text-x-copying')
draw(LINED_PAGE, 'text-x-generic x-office-document emblem-documents folder-text documents-app gnome-documents org.gnome.Documents gnome-logs log-viewer-app logviewer org.gnome.Logs')
draw([('s', 'M8 7.4 3.6 12 8 16.6M16 7.4l4.4 4.6-4.4 4.6M13.8 5.4l-3.6 13.2')], 'application-x-class-file application-xml html text-html text-htmlh text-xml')
draw(CONTACTS, 'x-office-address-book address-book-app gnome-contacts office-address-book office-addressbook org.gnome.Contacts')
draw(PAGE+[('s', 'M8 17.2l2.6-3.4 2 2.2 1.4-1.6 2 2.8')]+dots((9.6, 10.8), radius=1.1), 'x-office-drawing')
draw(PAGE+[('s', rect(8.4, 11.4, 7.2, 5.8, 1.2)), ('s', 'M8.4 14.3h7.2M12 11.4v5.8')], 'x-office-spreadsheet')

# --- categories
draw(HAMMER, 'applications-development builder')
draw(CAP, 'applications-education')
draw(body(FRAME)+[('d', rounded_polygon([(10, 8.6), (15.6, 12), (10, 15.4)], .9))], 'applications-multimedia')
draw(CASE, 'applications-office')
draw(body(circle(7.4, 7.4, 3.4))+body(rect(13.4, 4, 6.8, 6.8, 1.8))+body(rect(4, 13.4, 6.8, 6.8, 1.8))+body(rounded_polygon([(16.8, 13), (20.8, 20.2), (12.8, 20.2)], 1.2)),
     'applications-other preferences-desktop-default-applications')
draw(FLASK, 'applications-science')
draw(WINDOW, 'cs-desklets')
draw(body(RING)+[('s', 'M12 3.6v16.8M3.6 12h16.8M6.2 6c3 3.4 3 8.6 0 12M17.8 6c-3 3.4-3 8.6 0 12')], 'emoji-activity')
draw([('s', 'M5 4v4.4a2.6 2.6 0 0 0 5.2 0V4M7.6 4v16.4M16 14.2V4c2.6 1 3.6 3.6 3.6 6.4 0 2.4-1.2 3.6-3.6 3.8zM16 14.2v6.2')], 'emoji-food')
draw(body('M19.8 4.2c.8 8.6-2.4 13.6-8.2 13.6-3.4 0-5.6-2.2-5.6-5.2 0-5 5-7.6 13.8-8.4z')+[('s', 'M4.2 20.2c1.8-4.4 4.6-7.4 8.8-9.2')], 'emoji-nature')
draw(body('M4 15.6v-2.8a2 2 0 0 1 1-1.7l1.4-.8L8 6.6A2 2 0 0 1 9.8 5.4h4.4A2 2 0 0 1 16 6.6l1.6 3.7 1.4.8a2 2 0 0 1 1 1.7v2.8a1.4 1.4 0 0 1-1.4 1.4H5.4A1.4 1.4 0 0 1 4 15.6z')
     + [('s', 'M6.6 10.4h10.8M6.4 17v2M17.6 17v2')]+dots((7.6, 13.8), (16.4, 13.8), radius=1.05), 'emoji-travel')
draw(body(rect(4.6, 11.4, 14.8, 8.8, 2.4))+body(rect(3.4, 7.6, 17.2, 3.8, 1.4))+[('s', 'M12 7.6v12.6M12 7.6C9 7.6 7.4 6.6 7.8 5c.4-1.7 3.4-1.4 4.2 2.6.8-4 3.8-4.3 4.2-2.6.4 1.6-1.2 2.6-4.2 2.6')],
     'event-birthday')

# --- emblems and places
draw(CHECK_CIRCLE, 'emblem-default to-do-app org.gnome.Todo')
draw(body(RING)+[('s', 'M12 7.6v5.2')]+dots((12, 16.2), radius=1.15), 'emblem-important')
draw(CLOUD, 'folder-cloud')
draw(body(FOLDER), 'folder filemanager-app nautilus org.gnome.Nautilus system-file-manager')
draw(red(body(FOLDER)), 'folder-red')

# --- settings panels and the generic applications
draw(ACCESS, 'preferences-desktop-accessibility')
draw(SHARE_SCREEN, 'preferences-desktop-remote-desktop')
draw(MONITOR+dots((12, 13), radius=1.05)+[('s', 'M12 7.6v2.4')], 'preferences-system-details')
draw(SERVER, 'preferences-system-network')
draw(body('M12 3.2l6.7 2.4a.9.9 0 0 1 .6.85v5c0 4.3-2.9 7.7-7.3 9.35-4.4-1.65-7.3-5.05-7.3-9.35v-5a.9.9 0 0 1 .6-.85z')
     + [('s', circle(12, 9.6, 2)), ('s', 'M8.6 15.8a3.4 3.4 0 0 1 6.8 0')], 'preferences-system-parental-control')
draw(PRIVACY, 'preferences-system-privacy')
draw(CLOUD+[('d', circle(12, 14, 1.4))], 'preferences-desktop-online-accounts goa-panel')
draw(TERMINAL, 'utilities-terminal bash gksu-root-terminal gnome-terminal org.gnome.Terminal org.gnome.Console root-terminal-app terminal-app terminal')
draw(CALCULATOR, 'accessories-calculator gnome-calculator calculator-app org.gnome.Calculator')
draw([('s', 'M4 8V6.4A2.4 2.4 0 0 1 6.4 4H8M16 4h1.6A2.4 2.4 0 0 1 20 6.4V8M20 16v1.6a2.4 2.4 0 0 1-2.4 2.4H16M8 20H6.4A2.4 2.4 0 0 1 4 17.6V16')]+body(circle(12, 12, 3.4)),
     'accessories-screenshot applets-screenshooter gnome-screenshot org.gnome.Screenshot screenshot-app')
draw(PULSE, 'gnome-system-monitor org.gnome.SystemMonitor system-monitor-app utilities-system-monitor')
draw(NOTEPAD, 'accessories-text-editor gedit org.gnome.Gedit org.gnome.gedit text-editor bijiben notes-app org.gnome.Bijiben org.gnome.Notes org.gnome.bijiben')
draw(LOW_CLOUD+SUN_BEHIND, 'gnome-weather org.gnome.Weather org.gnome.Weather.Application weather-app')
draw(status.KEY, 'org.gnome.seahorse.Application password-manager passwords-app seahorse')
draw(ICONS['help-contextual'], 'help-faq')
draw(status.UP_CIRCLE, 'software-store software-updater system-software-update update-manager')
draw(ICONS['edit-clear-list'], 'backups-app org.gnome.DejaDup deja-dup')

# --- system marks
draw(DISC+ALL_RAYS, 'budgie-brightness-controller-1')
draw(TRASH, 'budgie-trash-empty')
draw([(('m' if paint == 'f' else paint), path) for paint, path in TRASH], 'budgie-trash-full')
draw(body('M6.4 7.6l.8 10.4a2.4 2.4 0 0 0 2.4 2.2h4.8a2.4 2.4 0 0 0 2.4-2.2l.8-10.4z')
     + [('s', 'M4.6 7.6h14.8M9.4 7.6V5.8a1.6 1.6 0 0 1 1.6-1.6h2a1.6 1.6 0 0 1 1.6 1.6v1.8M12 17v-5M9.8 13.8 12 11.6l2.2 2.2')], 'budgie-trash-restore')
draw(THERMOMETER, 'freon-temperature nvidia-temp sensors-temperature temp')
draw(body(rect(3.2, 7, 17.6, 9.4, 2))+[('s', 'M7.4 10v3.4M12 10v3.4M16.6 10v3.4M6.4 16.4v2.4M10.2 16.4v2.4M13.8 16.4v2.4M17.6 16.4v2.4')], 'nvidia-ram')
draw(body(rect(3.2, 5.6, 17.6, 12.8, 3))+[('s', circle(8.8, 12, 2.6)), ('s', 'M14.8 9.8h2.8M14.8 13.8h2.8')], 'gser-icon-playing')
draw(quiet(body(rect(3.2, 5.6, 17.6, 12.8, 3))+[('s', circle(8.8, 12, 2.6)), ('s', 'M14.8 9.8h2.8M14.8 13.8h2.8')]), 'gser-icon-stopped')
draw(dots((12, 12), radius=4), 'pager-checked')
draw([('s', circle(12, 12, 1.6))]+body('M12 10.4c-2.6-1.2-3-5.6-.2-6.6 2.8-.8 5 2.2 1.6 5.6M13.4 12.8c2.4-1.6 6.4.2 5.8 3.2-.8 2.8-4.4 2.6-5.8-1.8M10.6 12.8c.2 2.9-3.4 5.4-5.6 3.4-2-2.1.2-5 4.8-4z'),
     'freon-fan sensors-fan')
draw(body('M13.6 3.2 6.2 13.4h4.7l-1.1 7.4 8-10.4h-5z'), 'freon-voltage sensors-voltage')
draw(body('M7 10.4l1.2-4.8a1.6 1.6 0 0 1 2-1.1l1.8.5 1.8-.5a1.6 1.6 0 0 1 2 1.1l1.2 4.8z')+[('s', 'M3.4 10.6h17.2M10.2 16.2a2.4 2.4 0 0 1 3.6 0'), ('s', circle(7.6, 16.6, 2.6)), ('s', circle(16.4, 16.6, 2.6))],
     'user-not-tracked')


# The shapes as they are installed: fills only.
SYMBOLS = {}
for _shapes, _names in DRAWINGS:
    for _name in _names:
        if _name in SYMBOLS:
            raise KeyError('two drawings for '+_name)
        SYMBOLS[_name] = status.filled(_shapes)

# What GTK looks for first in a language written from right to left: the drawing seen in a mirror...
for _name in names('''document-{export,import,revert} edit-{clear,redo,undo} format-indent-{less,more} format-unordered-list
        go-{first,jump,last,next,previous} mail-{drafts,forward,reply-all,reply-sender,send,sent} reply-all
        media-playback-start media-seek-{backward,forward} media-skip-{backward,forward} media-playlist-{consecutive,no-repeat,repeat,shuffle}
        pan-{end,start} pane-{hide,show} selection-{end,start} semi-starred tag view-{filter,left-pane,right-pane,wrapped} xapp-go-history-{next,previous}'''):
    _name += SUFFIX
    _shapes = SYMBOLS.get(_name) or status.STATUS.get(_name) or ICONS[_name]
    SYMBOLS[_name+'-rtl'] = mirror(_shapes)
# ... unless it has letters or numbers, which are never mirrored.
SYMBOLS['media-playlist-repeat-one-symbolic-rtl'] = SYMBOLS['media-playlist-repeat-song-symbolic-rtl'] = status.STATUS['media-playlist-repeat-one-symbolic']
SYMBOLS['format-text-direction-symbolic-rtl'] = SYMBOLS['format-text-direction-rtl-symbolic']
SYMBOLS['format-ordered-list-symbolic-rtl'] = status.filled([('s', 'M4 6.6h9M7.4 12H13M4 17.4h9M17.2 5.4l1.8-1.2v5.4M16.8 14.8a1.8 1.8 0 1 1 3.1 1.2l-3.1 3.8h3.6')])


def svg(name, mode):
    return actions.document(SYMBOLS[name], mode, status.PAINT)


# The finished files, committed like those of the actions; `--export` rewrites them.
PREBUILT = actions.PREBUILT.parent/'symbols'


def export(destination=PREBUILT):
    return actions.export_icons(destination, SYMBOLS, svg)


def apply_symbols(themes, modes=('Light', 'Dark'), prebuilt=PREBUILT, interface=None):
    """Put the symbols over the Sevi files of the same names; return the count written.

    In every directory: the names say -symbolic, and a few have a copy among the applications too.
    """
    return status.replace_icons(themes, modes, SYMBOLS, status.committed(prebuilt, svg),
                                lambda section, entry: True, interface)


if __name__ == '__main__':
    status.command_line('Install the rounded symbolic icons into installed Nirvana themes.', 'interface-icons/symbols', export, apply_symbols)
