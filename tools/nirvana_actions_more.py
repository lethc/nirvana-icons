"""The rest of the standard action icons, in the same rounded two-tone style.

nirvana_actions.py draws the sixty names Dolphin's menus ask for. This module adds the families
that applications of every kind ask for (the freedesktop icon naming specification and the KDE
and GTK extensions of it: go-*, document-*, edit-*, media-*, format-*, zoom-*, mail-*, window-*,
help-*, insert-*, system-*, dialog-*, object-*...). `MORE` holds new drawings; `ALIASES` maps a
name onto a drawing that already says the same thing (go-next-view is go-next), so one shape
serves every spelling of it. nirvana_actions merges both into ICONS when it loads.

Application-specific families (gnumeric, kdenlive, labplot, rabbitvcs, Inkscape's tools, the
gtk-* stock names) are not here: they keep the Sevi icons.
"""
from nirvana_shapes import FRAME, body, circle, rect

PAGE_OUTLINE = 'M7.5 3.5H14l5 5V18a2.5 2.5 0 0 1-2.5 2.5h-9A2.5 2.5 0 0 1 5 18V6a2.5 2.5 0 0 1 2.5-2.5z'
PAGE = body(PAGE_OUTLINE) + [('s', 'M14 3.5V7a1.5 1.5 0 0 0 1.5 1.5H19')]
FOLDER = ('M4 7.5A2.5 2.5 0 0 1 6.5 5h3.2a1.5 1.5 0 0 1 1.1.5l1.2 1.3a1.5 1.5 0 0 0 1.1.5H17.5A2.5 2.5 0 0 1 20 9.8'
          'V16.5A2.5 2.5 0 0 1 17.5 19h-11A2.5 2.5 0 0 1 4 16.5z')
BUBBLE = ('M6.5 4.5h11A2.5 2.5 0 0 1 20 7v7a2.5 2.5 0 0 1-2.5 2.5H12.5l-4 3.5v-3.5h-2A2.5 2.5 0 0 1 4 14V7a2.5 2.5 0 0 1 2.5-2.5z')
BOOKMARK = ('M8.5 3.8h7A2.5 2.5 0 0 1 18 6.3v13.4a.6.6 0 0 1-.95.5L12 16.6l-5.05 3.6a.6.6 0 0 1-.95-.5V6.3A2.5 2.5 0 0 1 8.5 3.8z')
PLANE = 'M20 4 4.7 10.3a.6.6 0 0 0 0 1.1l5.4 2.1 2.1 5.4a.6.6 0 0 0 1.1 0z'
LOCK = body(rect(5.5, 10.5, 13, 9.5, 3)) + [('s', 'M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5'), ('d', circle(12, 15.2, 1.1))]
ENVELOPE = body(rect(3.5, 5.5, 17, 13, 3)) + [('s', 'M4.5 7.5 12 13l7.5-5.5')]
SHIELD = 'M12 3.8 5 6.3V12c0 4 2.8 6.6 7 8.2 4.2-1.6 7-4.2 7-8.2V6.3z'
MAGNIFIER = [('s', circle(10.5, 10.5, 6)), ('s', 'M15 15l5 5')]
PERSON = body(circle(9, 8, 3.4)) + [('s', 'M3.5 19.5v-.8a5 5 0 0 1 5-5h1a5 5 0 0 1 5 5v.8')]
CALENDAR = body(rect(3.5, 5, 17, 15.5, 3.5)) + [('s', 'M3.5 10h17M8 3.5v3M16 3.5v3')]
ARROW_UP = 'M12 19V5M6.5 10.5 12 5l5.5 5.5'

MORE = {
    # go-*
    'go-down': [('s', 'M12 5v14M6.5 13.5 12 19l5.5-5.5')],
    'go-top': [('s', 'M5 4.5h14M12 20V9M6.5 14.5 12 9l5.5 5.5')],
    'go-bottom': [('s', 'M5 19.5h14M12 4v11M6.5 9.5 12 15l5.5-5.5')],
    'go-first': [('s', 'M5.5 5v14M18 5.5 9.5 12l8.5 6.5')],
    'go-last': [('s', 'M18.5 5v14M6 5.5l8.5 6.5L6 18.5')],
    'go-left': [('s', 'M19 12H5M10.5 6.5 5 12l5.5 5.5')],
    'go-right': [('s', 'M5 12h14M13.5 6.5 19 12l-5.5 5.5')],
    'go-next-skip': [('s', 'M7 5.5 13.5 12 7 18.5M17.5 5v14')],
    'go-previous-skip': [('s', 'M17 5.5 10.5 12 17 18.5M6.5 5v14')],
    'go-jump': [('s', 'M5 18v-2.5a5 5 0 0 1 5-5h9M15 6.5l4 4-4 4')],
    'go-jump-locationbar': body(rect(3.5, 7, 17, 10, 3.5)) + [('s', 'M9 12h6M12.5 9.5 15 12l-2.5 2.5')],
    'go-parent-folder': body(FOLDER) + [('s', 'M12 16v-5M9.6 13.2 12 10.8l2.4 2.4')],
    # document-*
    'document-new': PAGE + [('s', 'M12 11.5v6M9 14.5h6')],
    'document-save': body(rect(4, 4, 16, 16, 3)) + [('s', 'M8 4v4a1 1 0 0 0 1 1h5.5a1 1 0 0 0 1-1V4M8 20v-4.5a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1V20')],
    'document-save-as': body(rect(3.5, 3.5, 14, 14, 3)) + [('s', 'M7 3.5v3.5a1 1 0 0 0 1 1h4.5a1 1 0 0 0 1-1V3.5'),
                                                          ('s', 'M12.5 20.5l.5-2.8 5.3-5.3a1.4 1.4 0 0 1 2 2l-5.3 5.3z')],
    'document-print': [('s', 'M7 8V4.5h10V8')] + body(rect(3.5, 8, 17, 8.5, 2.6)) + [('s', 'M7 14h10v5.5a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1z'), ('d', circle(17, 11.2, .85))],
    'document-print-preview': PAGE + [('s', circle(11.8, 13.6, 2.7)), ('s', 'M13.8 15.6 16.4 18.2')],
    'document-export': PAGE + [('s', 'M8.5 14.5h7M13 12l2.5 2.5L13 17')],
    'document-import': PAGE + [('s', 'M15.5 14.5h-7M11 12l-2.5 2.5L11 17')],
    'document-send': body(PLANE) + [('s', 'M10.1 13.5 20 4')],
    'document-share': [('s', circle(17, 6.5, 2.5)), ('s', circle(7, 12, 2.5)), ('s', circle(17, 17.5, 2.5)), ('s', 'M9.2 10.8l5.6-3.1M9.2 13.2l5.6 3.1')],
    'document-edit': PAGE + [('s', 'M10.5 18l.4-2.4 4.5-4.5a1.2 1.2 0 0 1 1.7 1.7L12.6 17.3z')],
    'document-encrypt': PAGE + body(rect(9, 13.2, 6, 4.8, 1.4)) + [('s', 'M10.2 13.2v-1a1.8 1.8 0 0 1 3.6 0v1')],
    'document-decrypt': PAGE + body(rect(9, 13.2, 6, 4.8, 1.4)) + [('s', 'M10.2 13.2v-1a1.8 1.8 0 0 1 3.4-.8')],
    'document-sign': PAGE + [('s', 'M9 15.2l2.2 2.2 4-4.6')],
    'document-close': PAGE + [('s', 'M10 12.5l4 4M14 12.5l-4 4')],
    'document-open-recent': PAGE + [('s', circle(12, 14.6, 3.6)), ('s', 'M12 12.8v2l1.3.9')],
    # edit-*
    'edit-clear': body('M8.5 5h11A1.5 1.5 0 0 1 21 6.5v11a1.5 1.5 0 0 1-1.5 1.5h-11L3 12z') + [('s', 'M12.5 9.5l5 5M17.5 9.5l-5 5')],
    'edit-find-replace': [('s', circle(10, 10, 5.8)), ('s', 'M14.3 14.3 19.5 19.5M7.2 8.8h5.2l-1.7-1.7M12.8 11.2H7.6l1.7 1.7')],
    'edit-comment': body(BUBBLE) + [('s', 'M8.5 9h7M8.5 12h4.5')],
    'edit-link': [('s', 'M10.2 13.8a3.6 3.6 0 0 0 5.1 0l3-3a3.6 3.6 0 0 0-5.1-5.1l-1 1M13.8 10.2a3.6 3.6 0 0 0-5.1 0l-3 3a3.6 3.6 0 0 0 5.1 5.1l1-1')],
    'edit-flag': [('s', 'M6 4v16.5')] + body('M6 5h11l-2.5 3.8 2.5 3.8H6z'),
    'edit-select': body('M6.5 4.5l11 5.6a.7.7 0 0 1-.1 1.3l-4.6 1.5-1.6 4.7a.7.7 0 0 1-1.3 0z'),
    'edit-select-none': [('sd', rect(4, 4, 16, 16, 3.5))],
    'edit-download': [('s', 'M12 4.5v10M7.8 10.8 12 15l4.2-4.2M5 19h14')],
    # media-*
    'media-playback-start': body('M8 5.5 19 12 8 18.5z'),
    'media-playback-pause': body(rect(6.5, 5, 3.8, 14, 1.6)) + body(rect(13.7, 5, 3.8, 14, 1.6)),
    'media-playback-stop': body(rect(6, 6, 12, 12, 2.6)),
    'media-record': body(circle(12, 12, 7.5), 'n'),
    'media-seek-backward': body('M11.5 7 4.5 12l7 5z') + body('M19.5 7l-7 5 7 5z'),
    'media-seek-forward': body('M12.5 7l7 5-7 5z') + body('M4.5 7l7 5-7 5z'),
    'media-skip-backward': [('s', 'M6 6v12')] + body('M19 6.5 9 12l10 5.5z'),
    'media-skip-forward': [('s', 'M18 6v12')] + body('M5 6.5 15 12 5 17.5z'),
    'media-eject': body('M12 5 19.5 14h-15z') + [('s', 'M5.5 18.5h13')],
    'media-playlist-shuffle': [('s', 'M4 7h2.5a5 5 0 0 1 4 2l3 6a5 5 0 0 0 4 2H20M17 14.5l3 2.5-3 2.5M4 17h2.5a5 5 0 0 0 3.5-1.4M14 8.4A5 5 0 0 1 17.5 7H20M17 4.5l3 2.5-3 2.5')],
    'media-playlist-repeat': [('s', 'M17 3.5l3 3-3 3M20 6.5H8A4 4 0 0 0 4 10.5v.5M7 20.5l-3-3 3-3M4 17.5h12a4 4 0 0 0 4-4V13')],
    'media-repeat-single': [('s', 'M17 3.5l3 3-3 3M20 6.5H8A4 4 0 0 0 4 10.5v.5M7 20.5l-3-3 3-3M4 17.5h12a4 4 0 0 0 4-4V13M11 10.4l1.4-.9v5')],
    # format-*
    'format-justify-left': [('s', 'M4.5 6.5h15M4.5 10.5h9.5M4.5 14.5h15M4.5 18.5h9.5')],
    'format-justify-center': [('s', 'M4.5 6.5h15M7.2 10.5h9.6M4.5 14.5h15M7.2 18.5h9.6')],
    'format-justify-right': [('s', 'M4.5 6.5h15M10 10.5h9.5M4.5 14.5h15M10 18.5h9.5')],
    'format-justify-fill': [('s', 'M4.5 6.5h15M4.5 10.5h15M4.5 14.5h15M4.5 18.5h15')],
    'format-indent-more': [('s', 'M4.5 6.5h15M12 10.5h7.5M12 14.5h7.5M4.5 18.5h15M4.5 9.5 8 12.5l-3.5 3')],
    'format-indent-less': [('s', 'M4.5 6.5h15M12 10.5h7.5M12 14.5h7.5M4.5 18.5h15M8 9.5 4.5 12.5 8 15.5')],
    'format-list-ordered': [('s', 'M10.5 7h9.5M10.5 12h9.5M10.5 17h9.5M4.6 6l1.4-1v4.2M4.6 11.4a1.2 1.2 0 0 1 2.3.5c0 .9-1.2 1.4-2.3 2.6H7M4.6 16.4h2.2l-1.2 1.4a1.1 1.1 0 1 1-1 1.7')],
    'format-text-bold': [('s', 'M8 5v14M8 5h4.5a3.4 3.4 0 0 1 0 6.8H8M8 11.8h5.3a3.6 3.6 0 0 1 0 7.2H8')],
    'format-text-italic': [('s', 'M10 4.5h7M7 19.5h7M14.5 4.5 9.5 19.5')],
    'format-text-underline': [('s', 'M7.5 4.5v7a4.5 4.5 0 0 0 9 0v-7M5.5 20h13')],
    'format-text-strikethrough': [('s', 'M16.5 7.5A4 3.2 0 0 0 12 5.2c-2.4 0-4.2 1.3-4.2 3.1 0 4.2 8.6 2.4 8.6 6.8 0 1.9-1.9 3.4-4.4 3.4A4.8 3.8 0 0 1 7 16.7M4.5 12h15')],
    'format-text-color': [('s', 'M6.5 16 12 4.5 17.5 16M8.4 12h7.2'), ('d', rect(5, 18.2, 14, 2, 1))],
    'format-font-size-more': [('s', 'M3.8 17.5 8.4 7l4.6 10.5M5.4 14h6M17 8v6M14 11h6')],
    'format-font-size-less': [('s', 'M3.8 17.5 8.4 7l4.6 10.5M5.4 14h6M14 11h6')],
    'format-text-code': [('s', 'M8.5 7.5 4 12l4.5 4.5M15.5 7.5 20 12l-4.5 4.5M13.5 5 10.5 19')],
    'format-text-direction-ltr': [('s', 'M14 4.5v9M17.5 4.5v9M14 4.5h-3.5a3.5 3.5 0 0 0 0 7H14M5 18h14M16 15l3 3-3 3')],
    'format-text-direction-rtl': [('s', 'M14 4.5v9M17.5 4.5v9M14 4.5h-3.5a3.5 3.5 0 0 0 0 7H14M19 18H5M8 15l-3 3 3 3')],
    # zoom-*
    'zoom-in': MAGNIFIER + [('s', 'M8 10.5h5M10.5 8v5')],
    'zoom-out': MAGNIFIER + [('s', 'M8 10.5h5')],
    'zoom-original': MAGNIFIER + [('s', 'M9.3 8.8l1.5-.9v5.2')],
    'zoom-fit-best': [('s', 'M4 9V6.5A2.5 2.5 0 0 1 6.5 4H9M15 4h2.5A2.5 2.5 0 0 1 20 6.5V9M20 15v2.5a2.5 2.5 0 0 1-2.5 2.5H15M9 20H6.5A2.5 2.5 0 0 1 4 17.5V15')] + body(rect(8.5, 8.5, 7, 7, 1.8)),
    'zoom-fit-width': [('s', 'M4 6v12M20 6v12M8.5 12h7M10.5 9.5 8 12l2.5 2.5M13.5 9.5 16 12l-2.5 2.5')],
    'zoom-fit-height': [('s', 'M6 4h12M6 20h12M12 8.5v7M9.5 10.5 12 8l2.5 2.5M9.5 13.5 12 16l2.5-2.5')],
    # mail-*
    'mail-message': ENVELOPE,
    'mail-message-new': body(rect(3, 7, 15, 12, 3)) + [('s', 'M4 9l6.5 4.8L17 9M19.5 3.8v4.6M17.2 6.1h4.6')],
    'mail-mark-read': body('M4 10.2 12 4l8 6.2v7.3A2.5 2.5 0 0 1 17.5 20h-11A2.5 2.5 0 0 1 4 17.5z') + [('s', 'M4.5 10.5 12 16l7.5-5.5')],
    'mail-mark-unread': body(rect(3, 6.5, 16, 12.5, 3)) + [('s', 'M4 8.5l7 5 7-5'), ('d', circle(19, 6, 2.4))],
    'mail-send': body(PLANE) + [('s', 'M10.1 13.5 20 4')],
    'mail-reply-sender': [('s', 'M10 6.5 4.5 12l5.5 5.5M4.5 12h9a6 6 0 0 1 6 6')],
    'mail-reply-all': [('s', 'M13 6.5 7.5 12l5.5 5.5M7.5 12H15a5 5 0 0 1 5 5M8 6.5 3 12l5 5.5')],
    'mail-forward': [('s', 'M14 6.5 19.5 12 14 17.5M19.5 12h-9a6 6 0 0 0-6 6')],
    'mail-attachment': [('s', 'M18 11.2l-6.6 6.6a3.8 3.8 0 0 1-5.4-5.4l7-7a2.5 2.5 0 0 1 3.6 3.6l-7 7a1.2 1.2 0 0 1-1.8-1.8L14 8.6')],
    'mail-mark-important': [('s', 'M12 5v9'), ('d', circle(12, 18.2, 1.15))],
    'mail-mark-junk': body(SHIELD) + [('s', 'M9.7 9.7l4.6 4.6M14.3 9.7l-4.6 4.6')],
    'mail-mark-notjunk': body(SHIELD) + [('s', 'M9 12.2l2.2 2.2 4-4.4')],
    'mail-archive': body(rect(3.5, 4.5, 17, 5, 2)) + body('M5 9.5V17a2.5 2.5 0 0 0 2.5 2.5h9A2.5 2.5 0 0 0 19 17V9.5') + [('s', 'M10 13h4')],
    'mail-send-receive': [('s', 'M5 8h13M14.5 4.5 18 8l-3.5 3.5M19 16H6M9.5 12.5 6 16l3.5 3.5')],
    # window-*
    'window-close': [('s', 'M6.5 6.5l11 11M17.5 6.5l-11 11')],
    'window-maximize': [('s', rect(5, 5, 14, 14, 3))],
    'window-minimize': [('s', 'M6 17.5h12')],
    'window-restore': body(rect(4.5, 8.5, 11, 11, 2.8)) + [('s', 'M8.5 8V7.5a3 3 0 0 1 3-3h5a3 3 0 0 1 3 3v5a3 3 0 0 1-3 3H16')],
    'window-pin': [('s', 'M9 4.5h6M10 4.5v5L7.5 13h9L14 9.5v-5M12 13v6.5')],
    'window-unpin': [('s', 'M9 4.5h6M10 4.5v5L7.5 13h9L14 9.5v-5M12 13v6.5M5 5l14 14')],
    'window-keep-above': body(rect(4, 10, 16, 10, 3)) + [('s', 'M12 8.2V3.8M9.8 6l2.2-2.2L14.2 6')],
    'window-keep-below': body(rect(4, 4, 16, 10, 3)) + [('s', 'M12 15.8v4.4M9.8 18 12 20.2 14.2 18')],
    # help-*
    'help-about': body(circle(12, 12, 8.3)) + [('s', 'M12 11v5.3'), ('d', circle(12, 7.9, 1.05))],
    'help-hint': [('s', 'M9.5 16.5a5.8 5.8 0 1 1 5 0v1a1.2 1.2 0 0 1-1.2 1.2h-2.6a1.2 1.2 0 0 1-1.2-1.2z'), ('s', 'M10.2 21h3.6')],
    'help-donate': body('M12 19.5S4.2 15 4.2 9.4A4.2 4.2 0 0 1 12 7.3a4.2 4.2 0 0 1 7.8 2.1C19.8 15 12 19.5 12 19.5z'),
    # insert-*
    'insert-text': [('s', 'M5.5 6.5V5h13v1.5M12 5v14M9.5 19h5')],
    'insert-table': body(FRAME) + [('s', 'M3.5 9.5h17M9.5 9.5v10M3.5 14.5h17')],
    'insert-horizontal-rule': [('s', 'M4 12h16M8 7l4-3 4 3M8 17l4 3 4-3')],
    'insert-math-expression': [('s', 'M17.5 5.5h-11l6 6.5-6 6.5h11')],
    'insert-page-break': [('sd', 'M4 12h16'), ('s', 'M7 9V5.5A1.5 1.5 0 0 1 8.5 4h7A1.5 1.5 0 0 1 17 5.5V9M7 15v3.5A1.5 1.5 0 0 0 8.5 20h7a1.5 1.5 0 0 0 1.5-1.5V15')],
    # folder-*, system-*, tools-*
    'folder-new': body(FOLDER) + [('s', 'M12 10.5v5M9.5 13h5')],
    'system-lock-screen': LOCK,
    'system-shutdown': [('s', 'M12 4v8M7.2 6.8a7.5 7.5 0 1 0 9.6 0')],
    'system-suspend': body('M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z'),
    'system-users': PERSON + [('s', 'M15.5 5.6a3.2 3.2 0 0 1 0 5.8M18 14.4a4.5 4.5 0 0 1 2.5 4v1')],
    'tools': [('s', 'M14.7 4.2a4.6 4.6 0 0 0-4.4 6l-5.7 5.7a2 2 0 0 0 2.8 2.8l5.7-5.7a4.6 4.6 0 0 0 6-4.4c0-.5-.1-.9-.2-1.3l-2.8 2.8-2.4-.5-.5-2.4 2.8-2.8a4.6 4.6 0 0 0-1.3-.2z')],
    'tools-check-spelling': [('s', 'M4 16.5 8.5 6l4.5 10.5M5.7 12.8h5.6M13.5 15.8l2.5 2.5 4.5-5')],
    # dialog-*
    'dialog-ok': body(circle(12, 12, 8.3)) + [('s', 'M8.2 12.3l2.6 2.6 5-5.3')],
    'dialog-cancel': body(circle(12, 12, 8.3)) + [('s', 'M9 9l6 6M15 9l-6 6')],
    'dialog-error': body(circle(12, 12, 8.3), 'n') + [('n', 'M9 9l6 6M15 9l-6 6')],
    'dialog-warning': body('M10.6 4.9 3.9 17a1.6 1.6 0 0 0 1.4 2.3h13.4a1.6 1.6 0 0 0 1.4-2.3L13.4 4.9a1.6 1.6 0 0 0-2.8 0z') + [('s', 'M12 9.8v4'), ('d', circle(12, 16.6, 1))],
    # tab-*, bookmark-*, personal information
    'bookmark-remove': body(BOOKMARK) + [('s', 'M9.8 8.2l4.4 4.4M14.2 8.2l-4.4 4.4')],
    'appointment': CALENDAR,
    'appointment-new': CALENDAR + [('s', 'M12 12.8v4.4M9.8 15h4.4')],
    'address-book-new': body(rect(5, 3.5, 13, 17, 2.5)) + [('s', 'M3.5 7.5h3M3.5 12h3M3.5 16.5h3'), ('s', circle(12, 10, 2.2)), ('s', 'M8.6 16.4a3.4 3.4 0 0 1 6.8 0')],
    'contact-new': body(circle(10, 8, 3.4)) + [('s', 'M3.8 19.5v-.8a5.2 5.2 0 0 1 5.2-5.2h2M18 13.5v6M15 16.5h6')],
    'call-start': body('M7.2 4h2.6a1 1 0 0 1 1 .8l.7 3a1 1 0 0 1-.3 1l-1.4 1.1a11 11 0 0 0 4.3 4.3l1.1-1.4a1 1 0 0 1 1-.3l3 .7a1 1 0 0 1 .8 1v2.6a2 2 0 0 1-2.2 2A15.5 15.5 0 0 1 5.2 6.2 2 2 0 0 1 7.2 4z'),
    'call-stop': body('M7.2 4h2.6a1 1 0 0 1 1 .8l.7 3a1 1 0 0 1-.3 1l-1.4 1.1a11 11 0 0 0 4.3 4.3l1.1-1.4a1 1 0 0 1 1-.3l3 .7a1 1 0 0 1 .8 1v2.6a2 2 0 0 1-2.2 2A15.5 15.5 0 0 1 5.2 6.2 2 2 0 0 1 7.2 4z', 'n'),
    'list-remove': [('s', 'M5 12h14')],
    'list-remove-user': body(circle(10, 8, 3.4)) + [('s', 'M3.8 19.5v-.8a5.2 5.2 0 0 1 5.2-5.2h2M15 16.5h6')],
    # view-*, object-*
    'view-fullscreen': [('s', 'M4 9V6a2 2 0 0 1 2-2h3M15 4h3a2 2 0 0 1 2 2v3M20 15v3a2 2 0 0 1-2 2h-3M9 20H6a2 2 0 0 1-2-2v-3')],
    'view-sort-ascending': [('s', 'M7 19V5M3.8 8.2 7 5l3.2 3.2M14 7h2.5M14 12h4.5M14 17h6')],
    'view-sort-descending': [('s', 'M7 5v14M3.8 15.8 7 19l3.2-3.2M14 7h6M14 12h4.5M14 17h2.5')],
    'object-flip-horizontal': [('sd', 'M12 3.5v17')] + body('M9.5 7 4 17.5h5.5z') + [('s', 'M14.5 7 20 17.5h-5.5z')],
    'object-flip-vertical': [('sd', 'M3.5 12h17')] + body('M6.5 9.5 12 4l5.5 5.5z') + [('s', 'M6.5 14.5 12 20l5.5-5.5z')],
    'object-rotate-left': [('s', 'M5 10a7.5 7.5 0 1 1 1.8 6.6M5 5.5V10h4.5')],
    'object-rotate-right': [('s', 'M19 10a7.5 7.5 0 1 0-1.8 6.6M19 5.5V10h-4.5')],
    'object-group': body(rect(3.5, 3.5, 10, 10, 2.4)) + body(rect(10.5, 10.5, 10, 10, 2.4)),
    'object-ungroup': [('s', rect(3.5, 3.5, 8, 8, 2.2)), ('s', rect(12.5, 12.5, 8, 8, 2.2))],
    'object-order-front': [('s', rect(3.5, 3.5, 10, 10, 2.4))] + body(rect(10.5, 10.5, 10, 10, 2.4)),
    'object-order-back': body(rect(3.5, 3.5, 10, 10, 2.4)) + [('s', rect(10.5, 10.5, 10, 10, 2.4))],
}

# name -> a drawing that already says the same thing.
ALIASES = {}
for _alias, _source in {
    'go-down-search': 'go-down', 'go-up-search': 'go-up', 'go-down-skip': 'go-down', 'go-up-skip': 'go-up',
    'go-home-large': 'go-home', 'go-next-view': 'go-next', 'go-next-view-page': 'go-next', 'go-next-context': 'go-next',
    'go-next-use': 'go-next', 'go-previous-view': 'go-previous', 'go-previous-view-page': 'go-previous',
    'go-previous-context': 'go-previous', 'go-previous-use': 'go-previous', 'go-first-view': 'go-first',
    'go-first-view-page': 'go-first', 'go-last-view': 'go-last', 'go-last-view-page': 'go-last',
    'go-jump-today': 'appointment', 'go-jump-declaration': 'go-jump', 'go-jump-definition': 'go-jump',
    'document-open': 'document-open-folder', 'document-open-remote': 'document-open-folder',
    'document-save-all': 'document-save', 'document-save-as-template': 'document-save-as',
    'document-multiple': 'edit-copy', 'document-duplicate': 'edit-duplicate', 'document-preview': 'document-print-preview',
    'document-print-direct': 'document-print', 'document-print-frame': 'document-print', 'document-revert': 'view-restore',
    'document-new-from-template': 'document-new', 'document-export-table': 'document-export',
    'document-edit-encrypt': 'document-encrypt', 'document-edit-decrypt': 'document-decrypt',
    'document-edit-sign': 'document-sign', 'document-encrypted': 'document-encrypt', 'document-share-link': 'edit-link',
    'edit-add': 'list-add', 'edit-clone': 'edit-duplicate', 'edit-delete-remove': 'edit-delete', 'edit-delete-shred': 'edit-delete',
    'edit-clear-all': 'edit-clear-history', 'edit-clear-list': 'edit-clear-history', 'edit-undo-history': 'view-restore',
    'edit-reset': 'view-restore', 'edit-mark': 'bookmark-new', 'edit-none': 'edit-select-none', 'edit-select-original': 'edit-select',
    'edit-clear-locationbar-ltr': 'edit-clear', 'edit-clear-locationbar-rtl': 'edit-clear', 'edit-find-user': 'edit-find',
    'edit-find-mail': 'edit-find', 'edit-find-project': 'edit-find',
    'media-repeat-all': 'media-playlist-repeat', 'media-repeat-none': 'media-playlist-repeat',
    'media-repeat-track': 'media-repeat-single', 'media-playlist-repeat-song': 'media-repeat-single',
    'media-playlist-normal': 'format-list-unordered', 'media-playlist-play': 'media-playback-start',
    'media-record-active': 'media-record',
    'format-list-unordered': 'view-list-details', 'format-text-superscript': 'format-font-size-more',
    'format-text-subscript': 'format-font-size-less',
    'zoom': 'zoom-in', 'zoom-in-large': 'zoom-in', 'zoom-out-large': 'zoom-out', 'zoom-double-size': 'zoom-in',
    'zoom-half-size': 'zoom-out', 'zoom-pixels': 'zoom-original', 'zoom-fit-page': 'zoom-fit-best',
    'zoom-best-fit': 'zoom-fit-best', 'zoom-fit-drawing': 'zoom-fit-best', 'zoom-fit-selection': 'zoom-fit-best',
    'zoom-center-page': 'zoom-fit-best', 'zoom-select-fit': 'zoom-fit-best', 'zoom-in-x': 'zoom-fit-width',
    'zoom-out-x': 'zoom-fit-width', 'zoom-in-y': 'zoom-fit-height', 'zoom-out-y': 'zoom-fit-height',
    'mail-unread': 'mail-mark-unread', 'mail-unread-new': 'mail-mark-unread',
    'mail-mark-unread-new': 'mail-mark-unread', 'mail-read': 'mail-mark-read', 'mail-queued': 'mail-send',
    'mail-queue': 'mail-send', 'mail-sent': 'mail-send', 'mail-replied': 'mail-reply-sender',
    'mail-reply-author': 'mail-reply-sender', 'mail-reply-list': 'mail-reply-sender', 'mail-reply-custom': 'mail-reply-sender',
    'mail-reply-custom-all': 'mail-reply-all', 'mail-forward-custom': 'mail-forward', 'mail-forwarded': 'mail-forward',
    'mail-forward-attachment': 'mail-forward', 'mail-flag': 'edit-flag', 'mail-flagged': 'edit-flag',
    'mail-receive': 'edit-download', 'mail-message-new-list': 'mail-message-new', 'mail-deleted': 'edit-delete',
    'mail-encrypted': 'system-lock-screen', 'mail-signed': 'document-sign', 'mail-invitation': 'appointment-new',
    'window': 'window-new', 'window-duplicate': 'window-new', 'window-next': 'go-right', 'window-previous': 'go-left',
    'help-whatsthis': 'help-contextual', 'help-feedback': 'edit-comment', 'help-keybord-shortcuts': 'configure-shortcuts',
    'help-donate-ars': 'help-donate', 'help-donate-aud': 'help-donate', 'help-donate-brl': 'help-donate',
    'help-donate-cad': 'help-donate', 'help-donate-chf': 'help-donate', 'help-donate-cny': 'help-donate',
    'help-donate-gbp': 'help-donate', 'help-donate-inr': 'help-donate', 'help-donate-jpy': 'help-donate',
    'help-donate-mxn': 'help-donate', 'help-donate-pln': 'help-donate', 'help-donate-rub': 'help-donate',
    'help-donate-sek': 'help-donate', 'help-donate-try': 'help-donate', 'help-donate-uah': 'help-donate',
    'help-donate-usd': 'help-donate',
    'insert-image': 'view-preview', 'insert-link': 'edit-link', 'insert-table-of-contents': 'view-list-details',
    'insert-tableofcontents': 'view-list-details', 'insert-text-frame': 'insert-text',
    'folder-open': 'document-open-folder', 'system-log-out': 'application-exit', 'system-reboot': 'view-refresh',
    'system-search': 'search', 'system-suspend-hibernate': 'system-suspend',
    'tools-wizard': 'quickwizard', 'tab': 'tab-new', 'tab-new-background': 'tab-new', 'tab-duplicate': 'tab-new',
    'tab-close-other': 'tab-close', 'tab-detach': 'window-new',
    'dialog-apply': 'dialog-ok', 'dialog-yes': 'dialog-ok', 'dialog-ok-apply': 'dialog-ok', 'dialog-close': 'dialog-cancel',
    'dialog-no': 'dialog-cancel', 'dialog-messages': 'edit-comment',
    'bookmark-edit': 'bookmark-new', 'bookmark-add-folder': 'bookmark-new', 'bookmark-toolbar': 'bookmarks',
    'list-add-user': 'contact-new', 'list-resource-add': 'list-add', 'list-add-font': 'list-add',
    'application-menu': 'show-menu', 'call-voicemail': 'call-start',
    'view-close': 'window-close', 'view-calendar': 'appointment', 'view-calendar-day': 'appointment',
    'view-calendar-month': 'appointment', 'view-calendar-week': 'appointment', 'view-calendar-workweek': 'appointment',
    'view-calendar-agenda': 'appointment', 'view-calendar-list': 'appointment', 'view-calendar-tasks': 'appointment',
    'view-calendar-timeline': 'appointment', 'view-calendar-upcoming-days': 'appointment',
    'view-calendar-upcoming-events': 'appointment', 'view-calendar-whatsnext': 'appointment',
    'view-calendar-journal': 'appointment', 'view-calendar-holiday': 'appointment',
    'view-calendar-birthday': 'appointment', 'view-calendar-time-spent': 'appointment',
    'view-calendar-special-occasion': 'appointment', 'view-calendar-wedding-anniversary': 'appointment',
    'object-visible': 'view-visible', 'object-hidden': 'view-hidden', 'object-locked': 'system-lock-screen',
    'object-order-raise': 'object-order-front', 'object-order-lower': 'object-order-back',
    'object-group-calligra': 'object-group', 'object-ungroup-calligra': 'object-ungroup',
    'object-order-front-calligra': 'object-order-front', 'object-order-back-calligra': 'object-order-back',
    'object-order-raise-calligra': 'object-order-front', 'object-order-lower-calligra': 'object-order-back',
}.items():
    ALIASES[_alias] = _source
