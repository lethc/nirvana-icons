"""Rounded action icons for Kate and the other code editors (KDevelop, Qt Creator).

Their tool views and menus: code-*, quickopen-*, project-*, debug-*, run-*, view-history, symbols,
arrow-*, link, globe and the text-case actions. Like the other sets it holds `MORE` (new drawings) and
`ALIASES` (names that share a drawing); nirvana_actions merges both into ICONS when it loads.
"""
from nirvana_shapes import FRAME, body, circle, rect
from nirvana_actions_more import FOLDER


def node(x, y):
    """A small solid dot: a breakpoint, a step target."""
    return ('d', circle(x, y, 1.6))


HAMMER = body('M13.4 3.6 20.4 10.6 17.6 13.4 10.6 6.4z') + [('s', 'M13.5 10.5 5 19')]
CARD = body(rect(3.5, 5, 17, 14, 3)) + [('s', 'M3.5 9.5h17')]
BRACES = [('s', 'M9 4.5C7 4.5 7 6 7 8v1.5C7 10.7 6 11.8 4.5 12 6 12.2 7 13.3 7 14.5V16c0 2 0 3.5 2 3.5'
               'M15 4.5c2 0 2 1.5 2 3.5v1.5c0 1.2 1 2.3 2.5 2.5-1.5.2-2.5 1.3-2.5 2.5V16c0 2 0 3.5-2 3.5')]
BOLT = body('M13.2 3.5 6 13.2h5.2l-.9 7.3 7.2-9.7h-5.3z')
DOUBLE = {
    'up': 'M6.5 12.5 12 7l5.5 5.5M6.5 18.5 12 13l5.5 5.5',
    'down': 'M6.5 11.5 12 17l5.5-5.5M6.5 5.5 12 11l5.5-5.5',
    'left': 'M12.5 6.5 7 12l5.5 5.5M18.5 6.5 13 12l5.5 5.5',
    'right': 'M11.5 6.5 17 12l-5.5 5.5M5.5 6.5 11 12l-5.5 5.5',
}


def built(badge):
    """The hammer of the build actions with a small badge drawn bottom right."""
    return HAMMER + badge


MORE = {
    # --- code outline ---
    'code-context': BRACES,
    'code-block': body(FRAME) + [('s', 'M9.2 9.8 7 12l2.2 2.2M14.8 9.8 17 12l-2.2 2.2')],
    'code-class': body(rect(4, 4, 7, 5.5, 1.8)) + body(rect(13.5, 10.2, 6.5, 4.4, 1.6)) + body(rect(13.5, 16.2, 6.5, 4, 1.6))
                  + [('s', 'M7.5 9.5v8.7h6M7.5 12.4h6')],
    'code-function': [('s', 'M14.5 4.5c-2.5 0-3 1.2-3.4 3.5L9.5 17c-.4 2.3-1 3-3 3M7 11.5h8')],
    'code-variable': [('s', 'M8 4.5c-2.5 3-2.5 12 0 15M16 4.5c2.5 3 2.5 12 0 15M10.5 9.5l3 5M13.5 9.5l-3 5')],
    'code-typedef': body(FRAME) + [('s', 'M8.5 9h7M12 9v6.5')],
    'symbols': [('s', 'M9.5 4.5 8 19.5M16 4.5l-1.5 15M5 9h14.5M4.5 15H19')],
    'quickopen': BOLT,
    # --- projects ---
    'project-open': CARD + [('s', 'M7.5 13.8h6')],
    'project-development-new-template': CARD + [('s', 'M12 11.8v5M9.5 14.3h5')],
    'project-development-close': CARD + [('s', 'M10 12l4 4M14 12l-4 4')],
    # --- debugger ---
    'debug-step-over': [('s', 'M5 15a7 7 0 0 1 14 0M16.7 12.6 19 15l2.3-2.4'), node(12, 19)],
    'debug-step-into': [('s', 'M12 4v9M8.5 9.5 12 13l3.5-3.5'), node(12, 19)],
    'debug-step-out': [('s', 'M12 14V5M8.5 8.5 12 5l3.5 3.5'), node(12, 19)],
    'debug-run-cursor': body('M5 5.5l9 6.5-9 6.5z') + [('s', 'M18.5 5v14')],
    'debug-execute-from-cursor': body('M10 5.5l9 6.5-9 6.5z') + [('s', 'M5.5 5v14')],
    # --- build ---
    'run-build': HAMMER,
    'run-build-clean': built([('s', 'M18 14.5l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z')]),
    'run-build-configure': built([('s', circle(18, 18, 2)), ('s', 'M18 14.2v1.2M18 20.6v1.2M14.2 18h1.2M20.6 18h1.2')]),
    'run-build-file': built(body('M15.5 14.5h3l2 2v4.5h-5z')),
    'run-build-install': built([('s', 'M18 14.5v5M16 17.8l2 2 2-2')]),
    'run-build-install-root': built([('s', 'M18 14v4.6M16 16.8l2 1.9 2-1.9M15.5 21h5')]),
    'run-build-prune': built([('s', 'M15.5 15.5l5 5M20.5 15.5l-5 5')]),
    # --- navigation and text ---
    'view-history': [('s', 'M4 12a8 8 0 1 0 2.6-5.9M4 5v4h4M12 8v4.2l2.8 1.8')],
    'view-list-text': [('s', 'M4.5 6h15M4.5 10.5h15M4.5 15h15M4.5 19.5h8')],
    'view-split-top-bottom': [('f', 'M3.5 12h17v4a3.5 3.5 0 0 1-3.5 3.5H7A3.5 3.5 0 0 1 3.5 16z'), ('s', FRAME), ('s', 'M3.5 12h17')],
    'sidebar': body(FRAME) + [('s', 'M9.5 4.5v15M5.5 9h1.2M5.5 12h1.2')],
    'folder-sync': body(FOLDER) + [('s', 'M15 13.5a2.8 2.8 0 0 0-5 .5M10 11.6v2.4h2.4M9 17.2a2.8 2.8 0 0 0 5-.5M14 19.6v-2.4h-2.4')],
    'merge': [('s', circle(6.5, 6, 2.3)), ('s', circle(6.5, 18, 2.3)), ('s', circle(17.5, 12, 2.3)),
              ('s', 'M6.5 8.3v7.4M6.5 8.5c0 3.2 2.2 3.5 6 3.5h2.7')],
    'media-playlist-append': [('s', 'M4 7h11M4 12h7M4 17h7M17 13v6M14 16h6')],
    'link': [('s', 'M10 14a3.5 3.5 0 0 0 5 0l3-3a3.5 3.5 0 0 0-5-5l-1 1M14 10a3.5 3.5 0 0 0-5 0l-3 3a3.5 3.5 0 0 0 5 5l1-1')],
    'globe': [('f', circle(12, 12, 8.5)), ('s', circle(12, 12, 8.5)), ('s', 'M3.5 12h17M12 3.5c3 2.4 3 14.6 0 17M12 3.5c-3 2.4-3 14.6 0 17')],
    'pin': body('M9 4.5h6l-.6 5 3 3.5H6.6l3-3.5z') + [('s', 'M12 13v7')],
    'folder-windows': body(FOLDER) + [('s', 'M9 13.5h6M9 16.5h6')],
    'dialog-information': [('f', circle(12, 12, 8.5)), ('s', circle(12, 12, 8.5)), ('s', 'M12 11v5.5'), ('d', circle(12, 7.9, 1.1))],
    'vcs-branch': [('s', circle(7, 6, 2.3)), ('s', circle(7, 18, 2.3)), ('s', circle(17, 8, 2.3)),
                   ('s', 'M7 8.3v7.4M17 10.3c0 3.8-10 2.2-10 5.4')],
    'vcs-commit': [('s', 'M3.5 12h5.2M15.3 12h5.2'), ('f', circle(12, 12, 3.3)), ('s', circle(12, 12, 3.3))],
    'vcs-push': [('s', 'M12 19.5V8M7.5 12 12 7.5l4.5 4.5M5.5 4.5h13')],
    'vcs-pull': [('s', 'M12 4.5V16M7.5 12 12 16.5l4.5-4.5M5.5 19.5h13')],
    'format-text-blockquote': [('s', 'M4.5 10.5h4v5h-4zM4.5 10.5c0-2.5 1.2-4 3.5-4.5M13.5 10.5h4v5h-4zM13.5 10.5c0-2.5 1.2-4 3.5-4.5M4.5 19.5h15')],
    'format-text-symbol': [('s', 'M5 19h4.2a6.5 6.5 0 1 1 5.6 0H19')],
    'format-text-uppercase': [('s', 'M3 18 6.5 6 10 18M4.2 14h4.6M12.5 18 16 6l3.5 12M13.7 14h4.6')],
    'format-text-lowercase': [('s', circle(7, 14.5, 3.6)), ('s', 'M10.6 11v7.5'), ('s', circle(17, 14.5, 3.6)), ('s', 'M20.6 11v7.5')],
    'format-text-capitalize': [('s', 'M3.5 18 8.5 5.5l5 12.5M5.6 13.5h5.8'), ('s', circle(17.8, 14.8, 3)), ('s', 'M20.8 11.8v6.7')],
}
for _direction, _path in DOUBLE.items():
    MORE['arrow-%s-double' % _direction] = [('s', _path)]

ALIASES = {
    'quickopen-class': 'code-class', 'quickopen-function': 'code-function', 'quickopen-file': 'quickopen',
    'project-development': 'project-open', 'project-development-close-all': 'project-development-close',
    'project-defaults': 'project-open', 'document-swap': 'swap-panels',
    'debug-run': 'media-playback-start', 'debug-execute-to-cursor': 'debug-run-cursor',
    'debug-step-instruction': 'debug-step-over', 'debug-step-into-instruction': 'debug-step-into',
    'run-clean': 'run-build-clean', 'run-install': 'run-build-install', 'sidebar-places': 'sidebar',
    'arrow-up': 'go-up', 'arrow-down': 'go-down', 'arrow-left': 'go-previous', 'arrow-right': 'go-next',
    'dialog-warning-symbolic': 'dialog-warning', 'data-warning': 'dialog-warning', 'data-error': 'dialog-error',
    'data-information': 'dialog-information', 'output_win': 'edit-comment', 'edit-copy-path': 'edit-copy',
    'vcs-merge': 'merge',
}
