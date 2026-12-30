"""The everyday status icons, in the rounded style of the actions.

Batteries, networks, sound, Bluetooth, brightness, notifications, weather and the other small marks that
panels, trays and settings show. Each drawing is written once, with the strokes of nirvana_actions.py, and
serves both kinds of name: the plain ones keep the strokes, and the *-symbolic ones are turned into filled
shapes by nirvana_outline.py, which is all that GTK can recolour.

Besides the paints of nirvana_actions.py there are the quiet ones, for the part of a level that is not
reached: `sf` a pale stroke, `m` a pale solid, `dn` a solid in the negative colour.

A drawing takes the place of the Sevi file of the same name, in the directory and at the size where that
file is. Nothing is added elsewhere, because a new directory would hide the larger coloured icon that a few
of these names also have (network-wired, blueman...).
"""
from pathlib import Path
import re

import nirvana_actions as actions
from nirvana_actions import ICONS
from nirvana_actions_daily import rounded_polygon
from nirvana_dark import write_override
from nirvana_outline import outline_path
from nirvana_shapes import body, circle, rect

FAINT = '.38'
PAINT = dict(actions.PAINT)
PAINT.update({
    'sf': ('ColorScheme-Text', dict(actions.LINE, **{'stroke-opacity': FAINT})),
    'm': ('ColorScheme-Text', {'fill': 'currentColor', 'fill-opacity': FAINT, 'stroke': 'none'}),
    'dn': ('ColorScheme-NegativeText', {'fill': 'currentColor', 'stroke': 'none'}),
})
# At 16 px the symbolic icons need a line a little heavier than the 22 px ones.
SYMBOLIC_WIDTH = 1.9


def names(text):
    """'a-{b,c}{,-d}' -> a-b, a-b-d, a-c, a-c-d."""
    result = []
    for word in text.split():
        pending = [word]
        while pending:
            item = pending.pop(0)
            match = re.search(r'\{([^{}]*)\}', item)
            if match is None:
                result.append(item)
            else:
                pending = [item[:match.start()]+option+item[match.end():] for option in match[1].split(',')]+pending
    return list(dict.fromkeys(result))  # nested braces repeat some


def quiet(shapes):
    """The same drawing, pale: something that is off, absent or out of reach.

    Its strokes become one path, because two pale strokes that cross would show a darker spot.
    """
    pale = {'s': 'sf', 'n': 'sf', 'd': 'm', 'dn': 'm', 'nf': 'f'}
    result, strokes = [], []
    for paint, path in shapes:
        paint = pale.get(paint, paint)
        if paint == 'sf':
            strokes.append(path)
        else:
            result.append((paint, path))
    return result+([('sf', ''.join(strokes))] if strokes else [])


def red(shapes):
    return [({'s': 'n', 'f': 'nf', 'd': 'dn', 'sf': 'n', 'm': 'dn'}.get(paint, paint), path) for paint, path in shapes]


def plain(shapes):
    """The same drawing without the negative colour.

    GTK puts some symbolic icons on a surface that is already red (a destructive button, an error bar),
    where a red icon would not be seen; there the shape alone has to say it.
    """
    return [({'n': 's', 'nf': 'f', 'dn': 'd'}.get(paint, paint), path) for paint, path in shapes]


SLASH = [('s', 'M4.6 4.6l14.8 14.8')]


def off(shapes):
    return quiet(shapes)+SLASH


# Marks for a corner, centred on x, y.
def lock_mark(x=18.6, y=17.2):
    return [('d', rect(x-3.2, y-.6, 6.4, 5, 1.5)), ('s', f'M{x-1.6:g} {y-.6:g}v-1.1a1.6 1.6 0 0 1 3.2 0v1.1')]


def cross_mark(x=18.6, y=18.4):
    return [('n', f'M{x-2:g} {y-2:g}l4 4M{x+2:g} {y-2:g}l-4 4')]


def bang_mark(x=19, y=17.2):
    return [('n', f'M{x:g} {y-3:g}v3.6'), ('dn', circle(x, y+3.4, 1.1))]


def query_mark(x=18.8, y=17):
    return [('s', f'M{x-1.8:g} {y-1.9:g}a1.9 1.9 0 1 1 2.8 1.7c-.7.4-1 .8-1 1.3'), ('d', circle(x, y+3.7, 1.05))]


def dots_mark(x=18.3, y=20):
    return [('d', circle(x+shift, y, .95)) for shift in (-2.8, 0, 2.8)]


CHECK_CIRCLE = body(circle(12, 12, 8.4)) + [('s', 'M8.2 12.3l2.6 2.6 5-5.4')]
MINUS_CIRCLE = body(circle(12, 12, 8.4)) + [('s', 'M8.2 12h7.6')]
CLOCK = body(circle(12, 12, 8.4)) + [('s', 'M12 7.4V12l3 1.9')]
UP_CIRCLE = body(circle(12, 12, 8.4)) + [('s', 'M12 16V8M8.6 11.2 12 7.8l3.4 3.4')]

# --- batteries
SHELL = body(rect(2.6, 6.8, 16.8, 10.4, 3.2)) + [('s', 'M21.6 10.4v3.2')]
BOLT = 'M12.3 3.6 6.7 12.6h3.9l-.9 7.8 5.7-9.3h-4z'


def battery(level, charging=False):
    """The level as a bar inside the shell. While charging it is pale, so the bolt over it reads."""
    parts = list(SHELL)
    if level:
        width = max(1.8, 12*level/100)
        paint = 'm' if charging else 'dn' if level <= 10 else 'd'
        parts.append((paint, rect(5, 9.2, width, 5.6, min(1.3, width/2))))
    elif not charging:
        parts = red(parts)
    return parts+([('d', BOLT)] if charging else [])


BATTERY_CHARGED = SHELL + [('m', rect(5, 9.2, 12, 5.6, 1.3)), ('s', 'M8 12.1l2.2 2.2 4-4.6')]
BATTERY_MISSING = quiet(SHELL) + [('s', 'M9 9.3l4 5.4M13 9.3l-4 5.4')]
PLUG = body('M6.4 8h11.2v3.4a5.6 5.6 0 0 1-11.2 0z') + [('s', 'M9.2 8V3.8M14.8 8V3.8M12 17v3.4')]

# --- networks
WAVES = ['M8.46 14.66a5 5 0 0 1 7.08 0', 'M5.64 11.84a9 9 0 0 1 12.72 0', 'M2.81 9.01a13 13 0 0 1 18.38 0']


def wifi(level):
    return [('d' if level else 'm', circle(12, 18.2, 1.6))] + [('s' if level > i+1 else 'sf', wave) for i, wave in enumerate(WAVES)]


def cellular(level):
    return [('d' if level > i else 'm', rect(3.4+4.6*i, 20-height, 3.4, height, 1.2)) for i, height in enumerate((4.6, 8.2, 11.8, 16))]


WIRED = body(rect(3.8, 4.4, 16.4, 15.2, 3.6)) + [('s', 'M8.6 8.4v3.2M12 8.4v3.2M15.4 8.4v3.2M8.4 19.4v-2.8h7.2v2.8')]
# The same port with its lower right corner open, to make room for a mark.
WIRED_OPEN = [('f', 'M6 3.4h9.4a3 3 0 0 1 3 3V11l-6 5.6H6a3 3 0 0 1-3-3V6.4a3 3 0 0 1 3-3z'),
              ('s', 'M12 16.6H6a3 3 0 0 1-3-3V6.4a3 3 0 0 1 3-3h9.4a3 3 0 0 1 3 3v4.2M7.4 7.2v2.8M10.7 7.2v2.8M14 7.2v2.8')]
UP, DOWN = 'M8 19V5M4.4 8.6 8 5l3.6 3.6', 'M16 5v14M12.4 15.4 16 19l3.6-3.6'
KEY = body(circle(7.6, 12, 4)) + [('s', 'M11.6 12h8.8v3.4M16.6 12v2.6')]
HOTSPOT = [('d', circle(12, 12, 1.8)), ('s', 'M8.6 15.4a4.8 4.8 0 0 1 0-6.8M15.4 8.6a4.8 4.8 0 0 1 0 6.8M5.7 18.3a8.9 8.9 0 0 1 0-12.6M18.3 5.7a8.9 8.9 0 0 1 0 12.6')]
BLUETOOTH = [('s', 'M7 7.8l10 8.4-5 4.4V3.4l5 4.4L7 16.2')]
PLANE = body('M12 3.2c.9 0 1.6 1.1 1.6 2.4v4l6.8 4.2v2.1l-6.8-2.1v3.6l2.1 1.6v1.6L12 19.7l-3.7.9V19l2.1-1.6v-3.6l-6.8 2.1v-2.1l6.8-4.2v-4c0-1.3.7-2.4 1.6-2.4z')

# --- sound
SPEAKER = body('M3.8 9.3h2.1l3.7-3.2a.9.9 0 0 1 1.5.7v10.4a.9.9 0 0 1-1.5.7l-3.7-3.2H3.8a1.2 1.2 0 0 1-1.2-1.2v-3a1.2 1.2 0 0 1 1.2-1.2z')
SOUND = ['M13.9 9.9a3 3 0 0 1 0 4.2', 'M16.4 7.4a6.5 6.5 0 0 1 0 9.2', 'M18.9 4.9a10 10 0 0 1 0 14.2']
MUTE = [('s', 'M15 9.6l4.8 4.8M19.8 9.6 15 14.4')]
MICROPHONE = body(rect(8.8, 3, 6.4, 11, 3.2)) + [('s', 'M5.4 11.2a6.6 6.6 0 0 0 13.2 0M12 17.8v3')]


def volume(level):
    return SPEAKER+[('s' if level > i else 'sf', wave) for i, wave in enumerate(SOUND)]


def microphone(level):
    top = {1: 10.4, 2: 7.6}.get(level)
    if level == 3:
        return MICROPHONE+[('d', rect(8.8, 3, 6.4, 11, 3.2))]
    return MICROPHONE+([('d', f'M8.8 {top:g}h6.4v{10.8-top:g}a3.2 3.2 0 0 1-6.4 0z')] if top else [])


# --- light
def sun(x, y, radius, inner, outer, angles=range(0, 360, 45), paint='s'):
    from math import cos, radians, sin
    rays = ''.join(f'M{x+inner*cos(radians(a)):.2f} {y+inner*sin(radians(a)):.2f}L{x+outer*cos(radians(a)):.2f} {y+outer*sin(radians(a)):.2f}'
                   for a in angles)
    return [(paint, rays)]


DISC = body(circle(12, 12, 4))
ALL_RAYS = sun(12, 12, 4, 7, 8.8)
MOON = body('M19.8 14.6A8.4 8.4 0 1 1 9.4 4.2a6.8 6.8 0 0 0 10.4 10.4z')
KEYS_LIT = body(rect(3.2, 12, 17.6, 8, 2.8)) + [('s', 'M8 16h8M12 3.6v3.6M6.2 5.2l2 2.6M17.8 5.2l-2 2.6')]

# --- weather
CLOUD = body('M7.4 18.6a4 4 0 0 1-.5-7.97 5.4 5.4 0 0 1 10.5-1.2 4.6 4.6 0 0 1-.2 9.17z')
HIGH_CLOUD = body('M7.4 15.8a4 4 0 0 1-.5-7.97 5.4 5.4 0 0 1 10.5-1.2 4.6 4.6 0 0 1-.2 9.17z')
LOW_CLOUD = body('M6.6 20a3.6 3.6 0 0 1-.4-7.18 4.8 4.8 0 0 1 9.3-1 4.1 4.1 0 0 1-.2 8.18z')
SUN_BEHIND = [('s', 'M13 6.7a3.4 3.4 0 0 1 6 3.2M15.9 2.8v.5M20.4 4.1l-.4.4M21.6 8.2h-.4M11.4 4.1l.4.4')]
MOON_BEHIND = [('s', 'M14.2 7.4a4.2 4.2 0 0 1 3.2-4.6 3.5 3.5 0 0 0 4 4.8 4.2 4.2 0 0 1-2 2.8')]
SECOND_CLOUD = [('s', 'M11.6 7.3a4 4 0 0 1 7.4.9 3.4 3.4 0 0 1 1.2 5.8')]
RAIN = [('s', 'M8.2 18.8l-.8 2M12.4 18.8l-.8 2M16.6 18.8l-.8 2')]
SOME_RAIN = [('s', 'M9.8 18.8l-.8 2M15 18.8l-.8 2')]
SNOW = [('d', circle(7.8, 19.2, 1.05)), ('d', circle(12, 20.6, 1.05)), ('d', circle(16.2, 19.2, 1.05))]
SLEET = [('s', 'M8.4 18.8l-.8 2M16.2 18.8l-.8 2'), ('d', circle(12.1, 19.9, 1.05))]
HAIL = [('d', circle(8, 19.6, 1.3)), ('d', circle(12, 19.6, 1.3)), ('d', circle(16, 19.6, 1.3))]
LIGHTNING = [('s', 'M12.8 17.9l-1.9 1.9h2.6L11.8 21.4')]
WIND = [('s', 'M3.6 9.2h10a2.6 2.6 0 1 0-2.5-3.3M3.6 13h13.8a2.7 2.7 0 1 1-2.6 3.4M3.6 16.8h7')]
HORIZON = [('s', 'M3.4 19h17.2M7 19a5 5 0 0 1 10 0')]

# --- marks
BELL = body('M12 3.6a5.7 5.7 0 0 1 5.7 5.7v3.4l1.5 2.6a.9.9 0 0 1-.8 1.4H5.6a.9.9 0 0 1-.8-1.4l1.5-2.6V9.3A5.7 5.7 0 0 1 12 3.6z') \
    + [('s', 'M9.8 19.8a2.5 2.5 0 0 0 4.4 0')]
SHIELD = body('M12 3.2l6.7 2.4a.9.9 0 0 1 .6.85v5c0 4.3-2.9 7.7-7.3 9.35-4.4-1.65-7.3-5.05-7.3-9.35v-5a.9.9 0 0 1 .6-.85z')
BOX = rect(4.2, 4.2, 15.6, 15.6, 4.4)
RING = circle(12, 12, 8.4)


def star_points():
    from math import cos, radians, sin
    return [(12+r*cos(radians(a)), 12.8+r*sin(radians(a)))
            for i in range(10) for a, r in ((-90+36*i, 9.4 if i % 2 == 0 else 4.5),)]


STAR = rounded_polygon(star_points(), 1.1)
HALF_STAR = rounded_polygon([(12, 3.9)]+[(12, 17.2)]+[p for p in star_points()[6:]], .5)
PIN = body('M12 20.8c-4.4-4.3-6.7-7.9-6.7-10.8a6.7 6.7 0 0 1 13.4 0c0 2.9-2.3 6.5-6.7 10.8z') + [('s', circle(12, 10, 2.4))]
TOUCHPAD = body(rect(3.4, 4.8, 17.2, 14.4, 3.4)) + [('s', 'M3.4 14.4h17.2M12 14.4v4.8')]
CUP = body('M4.8 8.6h11.4v6.2a4.6 4.6 0 0 1-4.6 4.6H9.4a4.6 4.6 0 0 1-4.6-4.6z') + [('s', 'M16.2 10.2h1.2a2.7 2.7 0 0 1 0 5.4h-1.4')]
ALARM = body(circle(12, 13, 7.2)) + [('s', 'M12 9v4.2l2.6 1.6M3.6 6.6l3-2.6M20.4 6.6l-3-2.6')]
STOPWATCH = body(circle(12, 13.4, 7.2)) + [('s', 'M12 13.4V9.6M9.8 3.4h4.4M12 3.4v2.8')]
CAPS = body('M12 3.8l6.8 7.4h-3.6v4H8.8v-4H5.2z') + [('s', 'M8.8 19.4h6.4')]
NUMBER = body(BOX) + [('s', 'M10 9.6l2.4-1.8v8.4M10 16.2h4.6')]
PHONE = body(rect(7, 3, 10, 18, 2.8)) + [('s', 'M11 17.8h2')]
TABLET = body(rect(4.8, 3, 14.4, 18, 2.8)) + [('s', 'M10.6 17.8h2.8')]
LAPTOP = body(rect(5, 5, 14, 10.4, 2.6)) + [('s', 'M3 18.8h18')]
MONITOR = body(rect(3.4, 4.4, 17.2, 11.8, 3)) + [('s', 'M12 16.2v3.4M8.4 19.6h7.2')]
CAMERA = body(rect(3, 6.6, 12, 10.8, 3)) + [('s', 'M15 10.9l4.7-2.7a.8.8 0 0 1 1.2.7v6.2a.8.8 0 0 1-1.2.7L15 13.1')]
WRAP = [('s', 'M4 6.4h16M4 12h12.4a3 3 0 0 1 0 6H12.4M14.8 15.6 12.4 18l2.4 2.4M4 18h4.2')]
LANDSCAPE, PORTRAIT = rect(3, 6.2, 18, 11.6, 2.8), rect(6.2, 3, 11.6, 18, 2.8)

# GNOME plays these numbered frames when a switch is turned off; they all show the final drawing.
STEPS = ','.join(f'-{step}' for step in range(10, 100, 10))

# The phases of the moon, which Sevi draws alike too.
PHASES = ','.join(f'-{degrees:03}' for degrees in range(0, 360, 10))

# Each drawing with the names it takes. A name appears once in the whole table.
DRAWINGS = []


def draw(shapes, text):
    DRAWINGS.append((shapes, names(text)))


_LEVELS = {0: 'empty', 10: 'caution', 30: 'low', 60: 'good', 100: 'full'}
_OTHER_LEVELS = {0: 'xf{ce4,pm}-battery-critical', 10: 'xf{ce4,pm}-battery-caution', 30: 'xf{ce4,pm}-battery-low',
                 60: 'xf{ce4,pm}-battery-ok', 80: 'xf{ce4,pm}-battery-good', 100: 'xf{ce4,pm}-battery-full'}
for _level in range(0, 101, 10):
    for _charging in (False, True):
        _end = '-charging' if _charging else ''
        _names = ['' if _level == 100 and _charging else f'battery-level-{_level}{_end}-symbolic']
        if _level in _LEVELS:
            _names.append(f'battery-{_LEVELS[_level]}{_end}{{,-symbolic}}')
        if _level in _OTHER_LEVELS:
            _names.append(_OTHER_LEVELS[_level]+_end)
        if _level % 20 == 0:
            _names.append(f'battery-{_level:03}{_end} {{g,xf}}pm-{{battery,primary,ups}}-{_level:03}{_end}')
        if _level == 40:
            _names.append(f'battery-medium{_end}{{,-symbolic}}')
        if _level == 100 and not _charging:
            _names.append('battery_full')
        if _level == 0 and not _charging:
            _names.append('gpm-battery-empty xfpm-battery-empty')
        draw(battery(_level, _charging), ' '.join(_names))
draw(BATTERY_CHARGED, 'battery-full-charged{,-symbolic} battery-level-100-charged-symbolic battery{-,_}charged gpm-{battery,primary,ups}-charged '
                      'xfpm-{primary,ups}-charged')
draw(BATTERY_MISSING, 'battery-missing{,-symbolic} gpm-{battery,primary,ups}-missing xfpm-{battery,primary,ups}-missing xfce4-battery-missing')
draw(PLUG, 'ac-adapter gpm-ac-adapter xfpm-ac-adapter battery-ac-adapter-symbolic battery_plugged xfce4-battery-plugin')

for _level, (_word, _number) in enumerate((('none', '0'), ('weak', '25'), ('ok', '50'), ('good', '75'), ('excellent', '100'))):
    _plain = {'weak': 'low'}.get(_word, _word)
    draw(wifi(_level), f'network-wireless-signal-{_word}{{,-symbolic}} nm-signal-{_number}{{,-symbolic}}'
         + {'0': ' nm-signal-00', '25': ' network-wireless-signal-low'}.get(_number, ''))
    draw(wifi(_level)+lock_mark(), f'network-wireless-signal-{_word}-secure-symbolic nm-signal-{_number}-secure{{,-symbolic}} '
         f'network-wireless-secure-signal-{_plain}'+(' nm-signal-00-secure' if _number == '0' else ''))
    draw(cellular(_level), f'network-cellular-signal-{_word}{{,-symbolic}}'+(' network-cellular-signal-low{,-symbolic}' if _word == 'weak' else ''))
    draw(cellular(_level)+lock_mark(6.4, 6.4), f'network-cellular-signal-{_word}-secure-symbolic network-cellular-secure-signal-{_plain}{{,-symbolic}}'
         +(' network-cellular-secure-signal-weak' if _word == 'weak' else ''))
draw(wifi(4), 'network-wireless-symbolic network-wireless-connected{,-symbolic}')
draw(wifi(4)+lock_mark(), 'network-wireless-encrypted-symbolic')
draw(off(wifi(4)), 'network-wireless-{offline{,-symbolic},{disconnected,disabled}-symbolic}')
draw(quiet(wifi(4))+bang_mark(), 'network-wireless-error-symbolic')
draw(quiet(wifi(4))+query_mark(), 'network-wireless-no-route{,-symbolic}')
draw(quiet(wifi(4))+dots_mark(), 'network-wireless-acquiring{,-symbolic}')
draw(HOTSPOT, 'network-wireless-hotspot{,-symbolic}')
draw(cellular(4), 'network-cellular-connected-symbolic')
draw(quiet(cellular(4))+cross_mark(6.2, 6.4), 'network-cellular-{offline{,-symbolic},disconnected-symbolic}')
draw(quiet(cellular(4))+bang_mark(6.2, 6.6), 'network-cellular-error-symbolic')
draw(quiet(cellular(4))+query_mark(6.4, 6.6), 'network-cellular-no-route{,-symbolic}')
draw(quiet(cellular(4))+dots_mark(6.6, 6.4), 'network-cellular-acquiring{,-symbolic} network-cellular-signal-acquiring')
_THREE, _FOUR = 'M4 7h5.8L6.9 10.8a3.1 3.1 0 1 1-3 4.4', 'M8.4 17.4V6.8L3.6 14h7'
_G = 'M19.8 8.6a4.6 4.6 0 0 0-7.2 3.7c0 3.1 1.7 5 4.2 5s3.8-1.6 3.8-4.5h-3.6'
draw([('s', _THREE), ('s', _G)], 'network-cellular-{3g,umts}-symbolic')
draw([('s', _FOUR), ('s', _G)], 'network-cellular-4g-symbolic')
draw([('s', 'M6.8 6.4v11.2M17.2 6.4v11.2M6.8 12h10.4')], 'network-cellular-hspa-symbolic')
draw([('s', 'M16.4 6.4H8v11.2h8.4M8 12h6.6')], 'network-cellular-edge-symbolic')
draw([('s', 'M16 8a5.3 5.3 0 0 0-8.4 4.2c0 3.4 2 5.6 4.9 5.6s4.5-1.9 4.5-5.2h-4.2')], 'network-cellular-gprs-symbolic')
draw([('s', 'M4.8 8.6l2.8-2v11M12.6 10.8l6 6.6M18.6 10.8l-6 6.6')], 'network-cellular-cdma-1x-symbolic')

draw(WIRED, 'network-wired{,-symbolic} nm-device-wired{,-symbolic} wired nm-device-wired-autoip')
draw(WIRED_OPEN+lock_mark(), 'network-wired-secure{,-symbolic} nm-device-wired-secure')
draw(quiet(WIRED_OPEN)+cross_mark(), 'network-wired-{offline{,-symbolic},disconnected-symbolic} nm-no-connection nm-device-wired-secureoffline')
draw(WIRED_OPEN+bang_mark(), 'network-wired-error-symbolic')
draw(WIRED_OPEN+query_mark(), 'network-wired-no-route{,-symbolic}')
draw(quiet(WIRED_OPEN)+dots_mark(), 'network-wired-acquiring{,-symbolic}')
draw([('s', UP), ('s', DOWN)], 'network-transmit-receive{,-symbolic} knemo-{network,monitor,modem,wireless}-transmit-receive gnome-netstatus-txrx')
draw([('s', UP), ('sf', DOWN)], 'network-transmit{,-symbolic} knemo-{network,monitor,modem,wireless}-transmit gnome-netstatus-tx')
draw([('sf', UP), ('s', DOWN)], 'network-receive{,-symbolic} knemo-{network,monitor,modem,wireless}-receive gnome-netstatus-rx')
draw([('sf', UP), ('sf', DOWN)], 'network-idle{,-symbolic} knemo-{network,monitor,modem,wireless}-idle gnome-netstatus-idle')
draw(off([('s', UP), ('s', DOWN)]), 'network-{offline,disconnected}{,-symbolic} knemo-{network,monitor,modem,wireless}-offline gnome-netstatus-disconn no-signal')
draw(red([('s', UP), ('s', DOWN)]), 'network-error{,-symbolic} knemo-{network,monitor,modem,wireless}-error gnome-netstatus-error')
draw([('sf', UP), ('sf', DOWN)]+query_mark(12, 11), 'network-no-route-symbolic')
draw(dots_mark(12, 12)+[('sf', 'M5 7.4a8.4 8.4 0 0 1 14 0M19 16.6a8.4 8.4 0 0 1-14 0')], 'network-acquiring-symbolic')
draw(KEY, 'network-vpn{,-symbolic} network-vpn-lock-symbolic nm-vpn-{lock,active-lock}')
draw(off(KEY), 'network-vpn-{offline,disconnected}-symbolic')
draw(red(KEY), 'network-vpn-error-symbolic')
draw(quiet(KEY)+dots_mark(16.6, 19.4), 'network-vpn-acquiring{,-symbolic}')
draw(quiet(KEY)+query_mark(17, 5), 'network-vpn-no-route-symbolic')
draw(PLANE, 'airplane-mode-symbolic')
draw(off(PLANE), 'airplane-mode-disabled-symbolic')

draw(BLUETOOTH, 'bluetooth-active{,-symbolic} blueman{,-active} blueman-tray{,-active} blueberry-tray{,-symbolic,-active,-active-symbolic}')
draw(off(BLUETOOTH), 'bluetooth-disabled{,-symbolic,{'+STEPS+'}-symbolic} blueman-disabled blueman-tray-disabled blueberry-tray-disabled{,-symbolic}')
draw(BLUETOOTH+[('d', circle(4.2, 12, 1.2)), ('d', circle(19.8, 12, 1.2))], 'bluetooth-paired{,-symbolic}')

draw(volume(3), 'audio-volume-high{,-panel,-symbolic} volume-level-high{,-panel} xfce4-mixer-volume-{high,very-high}')
draw(volume(2), 'audio-volume-medium{,-panel,-symbolic} volume-level-medium{,-panel} xfce4-mixer-volume-medium')
draw(volume(1), 'audio-volume-low{,-panel,-symbolic} volume-level-low{,-panel} xfce4-mixer-volume-{low,low-medium,ultra-low}')
draw(volume(0), 'audio-volume-low-zero-panel volume-level-none{,-panel}')
draw(SPEAKER+[('s', SOUND[0]), ('s', SOUND[1]), ('n', SOUND[2])], 'audio-volume-overamplified-symbolic')
draw(SPEAKER+MUTE, 'audio-volume-muted{,-panel,-symbolic} audio-volume-off volume-level-muted{,-panel} xfce4-mixer-{muted,volume-muted} audio-output-none{,-panel}')
draw(off(volume(3)), 'audio-volume-muted-block{ed-panel,ing-panel,ing,ing-symbolic}')
draw(quiet(SPEAKER)+bang_mark(18, 12), 'volume-warning-symbolic')
draw(microphone(3), 'audio-input-microphone-high{,-panel,-symbolic} microphone-sensitivity-high{,-symbolic} mic-volume-high mic-on audio-recorder-on xfce4-mixer-record')
draw(microphone(2), 'audio-input-microphone-medium{,-symbolic} microphone-sensitivity-medium{,-symbolic} mic-volume-medium')
draw(microphone(1), 'audio-input-microphone-low{,-symbolic} microphone-sensitivity-low{,-symbolic} mic-volume-low')
draw(MICROPHONE, 'audio-input-microphone-low-zero-panel microphone-sensitivity-none-symbolic mic-ready')
draw(off(MICROPHONE), 'audio-input-microphone-muted{,-symbolic} audio-input-microphone-none-panel microphone-sensitivity-muted{,-symbolic,{'+STEPS+'}-symbolic} mic-volume-muted mic-off audio-recorder-off xfce4-mixer-no-record')

draw(DISC+ALL_RAYS, 'display-brightness{,-high}-symbolic notification-display-brightness')
draw(DISC+sun(12, 12, 4, 7, 8.8, range(0, 360, 90))+sun(12, 12, 4, 7, 8.8, range(45, 360, 90), 'sf'), 'display-brightness-medium-symbolic')
draw(DISC+sun(12, 12, 4, 7, 8.8, paint='sf'), 'display-brightness-low-symbolic')
draw(quiet(DISC)+sun(12, 12, 4, 7, 8.8, paint='sf'), 'display-brightness-off-symbolic')
draw(KEYS_LIT, 'keyboard-brightness-symbolic')
draw(MOON, 'night-light-symbolic {redshift,gammastep}-status-on')
draw(off(MOON), f'{{redshift,gammastep}}-status-off night-light-disabled{{,{STEPS}}}-symbolic')

draw(BELL, 'notification-symbolic notifications-symbolic normal-notif-symbolic')
draw(BELL+[('dn', circle(18.8, 5.2, 2.2))], 'notification-new{,'+STEPS+'}-symbolic notifications-new-symbolic')
draw(off(BELL), 'notification-disabled{,'+STEPS+'}-symbolic notifications-disabled-symbolic')
draw(off(BELL)+[('dn', circle(18.8, 5.2, 2.2))], 'notification-disabled-new-symbolic')
draw(quiet(BELL), 'low-notif-symbolic')
draw(red(BELL), 'critical-notif-symbolic')
draw(plain(ICONS['dialog-error']), 'dialog-error-symbolic process-error-symbolic')
draw(ICONS['documentinfo'], 'dialog-information-symbolic')
draw(ICONS['help-contextual'], 'dialog-question-symbolic')
draw(ICONS['dialog-warning'], 'gtk-dialog-warning-symbolic weather-severe-alert-symbolic weather-severe-alert')
draw(ICONS['object-locked'], 'dialog-password-symbolic changes-prevent{,-symbolic} channel-secure-symbolic gtk-dialog-authentication-panel krb-valid-ticket')
draw(ICONS['object-unlocked'], 'changes-allow{,-symbolic} channel-insecure-symbolic')
draw(SHIELD+[('s', 'M8.6 12.1l2.4 2.4 4.4-4.8')], 'security-high-symbolic')
draw(SHIELD+[('s', 'M12 7.8v4.6'), ('d', circle(12, 15.6, 1.1))], 'security-medium-symbolic')
draw(red(SHIELD+[('s', 'M9.4 9.4l5.2 5.2M14.6 9.4l-5.2 5.2')]), 'security-low-symbolic')

draw(ICONS['system-shutdown'], 'system-shutdown-symbolic')
draw(ICONS['search'], 'system-search-symbolic')
draw(ICONS['user'], 'avatar-default-symbolic account-logged-in{,-symbolic}')
draw(CHECK_CIRCLE, 'user-available-symbolic process-completed-symbolic software-installed-symbolic update-none mintupdate-up-to-date '
                   'pamac-tray-no-update yum-indicator-no-updates arch-uptodate-symbolic')
draw(CLOCK, 'user-{away,idle}-symbolic appointment-soon-symbolic appointment-symbolic task-due-symbolic')
draw(red(CLOCK), 'appointment-missed-symbolic task-past-due-symbolic')
draw(red(MINUS_CIRCLE), 'user-busy-symbolic')
draw([('sf', RING)], 'user-invisible-symbolic')
draw(quiet(body(RING))+[('s', 'M9 9l6 6M15 9l-6 6')], 'user-offline-symbolic')
draw(body(RING)+[('d', circle(8.2, 12, 1.15)), ('d', circle(12, 12, 1.15)), ('d', circle(15.8, 12, 1.15))], 'user-status-pending-symbolic')
draw(UP_CIRCLE, 'software-update-available-symbolic update-{low,medium} mintupdate-updates-available pamac-tray-update yum-indicator-updates '
                'arch-updates-symbolic')
draw(red(UP_CIRCLE), 'software-update-urgent-symbolic update-high')
draw(ICONS['dialog-error'], 'mintupdate-error yum-indicator-error arch-error-symbolic')
draw(ICONS['view-refresh'], 'sync-synchronizing-symbolic mintupdate-{checking,installing} yum-indicator-working')
draw([('sf', circle(12, 12, 8)), ('s', 'M12 4a8 8 0 0 1 8 8')], 'process-working-symbolic')
draw([('d', circle(5.8, 12, 1.7)), ('d', circle(12, 12, 1.7)), ('d', circle(18.2, 12, 1.7))], 'content-loading-symbolic')
draw(quiet(ICONS['view-preview']), 'image-loading-symbolic')
draw(ICONS['document-print'], 'printer-printing-symbolic')
draw(red(ICONS['document-print']), 'printer-{error,warning}-symbolic')
draw(red(MONITOR), 'computer-fail-symbolic')

draw(ICONS['media-playlist-repeat'], 'media-playlist-repeat{,-song}-symbolic')
draw(ICONS['media-repeat-single'], 'media-playlist-repeat-one-symbolic')
draw(quiet(ICONS['media-playlist-repeat']), 'media-playlist-no-repeat-symbolic')
draw(ICONS['media-playlist-shuffle'], 'media-playlist-shuffle-symbolic')
draw(quiet(ICONS['media-playlist-shuffle']), 'media-playlist-no-shuffle-symbolic')
draw([('s', 'M4 7.2h16M4 12h9.6M4 16.8h15.4M16.6 13.8l3 3-3 3')], 'media-playlist-consecutive-symbolic')
draw(ICONS['mail-attachment'], 'mail-attachment-symbolic')
draw(ICONS['mail-mark-important'], 'mail-important-symbolic')
draw(ICONS['mail-read'], 'mail-read-symbolic')
draw(ICONS['mail-unread'], 'mail-unread-symbolic')
draw(ICONS['mail-message'], 'mymail-symbolic indicator-messages')
draw(ICONS['mail-replied'], 'mail-replied-symbolic')
draw(ICONS['call-stop'], 'call-missed-symbolic')

draw(ALARM, 'alarm-symbolic')
draw(STOPWATCH, 'stopwatch-symbolic timer-symbolic')
draw(body(BOX)+[('s', 'M8 12.3l2.7 2.7 5.3-5.8')], 'checkbox-checked-symbolic')
draw(body(BOX)+[('s', 'M8.2 12h7.6')], 'checkbox-mixed-symbolic')
draw(body(BOX), 'checkbox-symbolic')
draw(body(RING)+[('d', circle(12, 12, 3.8))], 'radio-checked-symbolic')
draw(MINUS_CIRCLE, 'radio-mixed-symbolic')
draw(body(RING), 'radio-symbolic')
draw([('d', STAR), ('s', STAR)], 'starred-symbolic')
draw(body(STAR), 'non-starred-symbolic')
draw(body(STAR)+[('d', HALF_STAR)], 'semi-starred-symbolic')
draw(PIN, 'location-active-symbolic')
draw(quiet(PIN), 'location-inactive-symbolic')
draw(off(PIN), 'location-disabled-symbolic')
draw(TOUCHPAD, 'touchpad-enabled-symbolic')
draw(off(TOUCHPAD), 'touchpad-disabled-symbolic')
draw(CAPS, 'caps-lock-symbolic keyboard-caps-lock-filled-symbolic capslock-enabled-symbolic input-keyboard-capslock-symbolic')
draw(quiet(CAPS), 'capslock-disabled-symbolic')
draw(NUMBER, 'num-lock-symbolic numlock-enabled-symbolic input-keyboard-numlock-symbolic')
draw(quiet(NUMBER), 'numlock-disabled-symbolic')
draw(ICONS['configure-shortcuts'], 'indicator-keyboard input-keyboard')
draw(ICONS['object-rotate-right'], 'rotation-allowed-symbolic system-{reboot,restart}-symbolic')
draw(ICONS['object-locked'], 'rotation-locked-symbolic')
draw(body(LANDSCAPE)+[('s', 'M10 14.8h4')], 'orientation-landscape-symbolic')
draw(body(LANDSCAPE)+[('s', 'M10 9.2h4')], 'orientation-landscape-inverse-symbolic')
draw(body(PORTRAIT)+[('s', 'M10.6 17.8h2.8')], 'orientation-portrait-symbolic')
draw(body(PORTRAIT)+[('s', 'M10.6 6.2h2.8')], 'orientation-portrait-inverse-symbolic')
draw(ICONS['edit-paste'], 'klipper-symbolic')
draw(ICONS['view-hidden'], 'view-private{,-symbolic}')
draw(WRAP, 'view-wrapped-symbolic')
draw(CUP+[('s', 'M8.4 3.6v2.2M12.6 3.6v2.2')], 'caffeine-cup-full{,-symbolic} my-caffeine-on-symbolic')
draw(quiet(CUP), 'caffeine-cup-empty{,-symbolic} my-caffeine-off-symbolic')
draw(body('M13.6 3.2 6.2 13.4h4.7l-1.1 7.4 8-10.4h-5z'), 'thunderbolt-acquiring-symbolic')
draw(CAMERA, 'camera-{on,ready}')
draw(off(CAMERA), 'camera-off')
for _shapes, _device in ((PHONE, 'smartphone'), (TABLET, 'tablet'), (LAPTOP, 'laptop')):
    draw(_shapes, _device+'-{connected,trusted}')
    draw(off(_shapes), _device+'-disconnected')

draw(DISC+ALL_RAYS, 'weather-clear{,-symbolic} stock_weather-sunny')
draw(MOON, f'weather-clear-night{{,-symbolic,{PHASES}}} stock_weather-night-clear')
draw(LOW_CLOUD+SUN_BEHIND, 'weather-few-clouds{,-symbolic} stock_weather-few-clouds')
draw(LOW_CLOUD+MOON_BEHIND, f'weather-few-clouds-night{{,-symbolic,{PHASES}}} weather-clouds-night{{,-symbolic}} stock_weather-night-few-clouds')
draw(LOW_CLOUD+SECOND_CLOUD, 'weather-{clouds,overcast}{,-symbolic} weather-overcast-night-symbolic weather-many-clouds')
draw(CLOUD, 'weather-cloudy{,-symbolic} stock_weather-cloudy')
draw(HIGH_CLOUD+[('s', 'M5.4 19.4h8.8M17.4 19.4h1.2')], 'weather-fog{,-symbolic} weather-mist stock_weather-fog')
draw(HIGH_CLOUD+RAIN, 'weather-showers{,-symbolic} weather-showers-{day,night} stock_weather-showers')
draw(HIGH_CLOUD+SOME_RAIN, 'weather-showers-scattered{,-symbolic} weather-showers-scattered-{day,night}')
draw(HIGH_CLOUD+SNOW, 'weather-snow{,-symbolic} weather-snow-night-symbolic weather-snow-{day,night} weather-snow-scattered{,-day,-night} stock_weather-snow')
draw(HIGH_CLOUD+SLEET, 'weather-{snow-rain,freezing-rain}{,-symbolic}')
draw(HIGH_CLOUD+HAIL, 'weather-hail')
draw(HIGH_CLOUD+LIGHTNING, 'weather-storm{,-symbolic} weather-storm-{day,night} stock_weather-storm')
draw([('s', 'M4 5h16M6.4 8.8h11.8M8.6 12.6h8.6M10.6 16.4h5M12.6 20.2h1.2')], 'weather-storm-tornado-symbolic')
draw(WIND, 'weather-windy{,-symbolic}')
draw(off(CLOUD), 'weather-none-available{,-symbolic}')
draw(HORIZON+[('s', 'M12 10.4V4.2M9.2 7 12 4.2 14.8 7')], 'daytime-sunrise-symbolic')
draw(HORIZON+[('s', 'M12 4.2v6.2M9.2 7.6l2.8 2.8 2.8-2.8')], 'daytime-sunset-symbolic')


# GTK paints everything in the text colour except the class `error`, which takes the error colour of its theme.
PAINT.update({
    'ed': ('ColorScheme-NegativeText error', PAINT['dn'][1]),
    'ef': ('ColorScheme-NegativeText error', PAINT['nf'][1]),
})


def filled(shapes):
    """The drawing as fills only: every stroke becomes the area it covers."""
    solid = {'s': 'd', 'sd': 'd', 'sf': 'm', 'n': 'ed'}
    result = []
    for paint, path in shapes:
        if paint in solid:
            path = outline_path(path, SYMBOLIC_WIDTH, actions.DASH if paint == 'sd' else None)
        result.append((solid.get(paint, {'dn': 'ed', 'nf': 'ef'}.get(paint, paint)), path))
    return result


STATUS = {}
for _shapes, _names in DRAWINGS:
    for _name in _names:
        if _name in STATUS:
            raise KeyError('two drawings for '+_name)
        STATUS[_name] = filled(_shapes) if _name.endswith('-symbolic') else _shapes


def svg(name, mode):
    return actions.document(STATUS[name], mode, PAINT)


# The finished files, committed like those of the actions; `--export` rewrites them.
PREBUILT = actions.PREBUILT.parent/'status'
HOLDER = {'Light': 'Nirvana-Light', 'Dark': 'Nirvana-Interface'}


def export(destination=PREBUILT):
    """Write every icon of both variants to destination/<Light|Dark>/<name>.svg; return the count."""
    return actions.export_icons(destination, STATUS, svg)


def takes_status(section, entry):
    """Whether a theme directory holds the small one-colour icons that these drawings replace."""
    if entry.get('Context', '').lower() == 'applications':
        return False
    if section.endswith('/symbolic'):
        return True
    return entry.get('Type', 'Threshold') == 'Fixed' and int(entry.get('Size', '0')) <= 24


def replace_icons(themes, modes, names, drawing, takes, interface=None):
    """Put drawings over the Sevi files of the same names; return the count written.

    `drawing(name, mode)` gives the file and `takes(section, entry)` chooses the directories. Light carries
    its own Sevi files, and Dark takes them from Nirvana-Interface, which is dark artwork: each drawing goes
    to the theme that holds the file. The few names that only `interface` has are added to Light too, which
    would otherwise show the dark drawing, almost white, on a white window.
    """
    def places(theme):
        index = actions.read_index(theme/'index.theme')
        return {(section, name) for section in index.sections() if section != 'Icon Theme' and takes(section, index[section])
                for name in names if (theme/section/(name+'.svg')).is_file()}

    themes = Path(themes)
    interface = Path(interface or themes/HOLDER['Dark'])
    count = 0
    for mode in modes:
        if mode not in actions.INK:
            raise ValueError('Invalid icon mode: '+mode)
        theme = themes/HOLDER[mode]
        if not (theme/'index.theme').is_file():
            continue
        found = places(theme)
        if mode == 'Light' and (interface/'index.theme').is_file():
            own = {name for _, name in found}
            found |= {(section, name) for section, name in places(interface) if name not in own and (theme/section).is_dir()}
        for section, name in found:
            write_override(theme/section/(name+'.svg'), drawing(name, mode))
        count += len(found)
    return count


def committed(prebuilt, svg):
    """drawing(name, mode) for replace_icons: the committed file when there is one, else drawn."""
    def drawing(name, mode):
        path = Path(prebuilt)/mode/(name+'.svg')
        return path.read_bytes() if path.is_file() else svg(name, mode).encode()
    return drawing


def apply_status(themes, modes=('Light', 'Dark'), prebuilt=PREBUILT, interface=None):
    return replace_icons(themes, modes, STATUS, committed(prebuilt, svg), takes_status, interface)


def command_line(description, folder, export, apply):
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('--export', action='store_true', help='rewrite the committed SVGs in '+folder+' and stop')
    parser.add_argument('--themes', default=str(Path.home()/'.local/share/icons'), help='icon themes directory')
    parser.add_argument('--mode', choices=('Light', 'Dark'), action='append', help='variant (default: both)')
    arguments = parser.parse_args()
    if arguments.export:
        print(export(), 'icons exported to', folder)
        return
    chosen = tuple(arguments.mode or ('Light', 'Dark'))
    print(apply(arguments.themes, chosen), 'icons written')
    for name in actions.refresh_caches(arguments.themes, [HOLDER[mode].removeprefix('Nirvana-') for mode in chosen]):
        print('warning: gtk-update-icon-cache failed for', name)


if __name__ == '__main__':
    command_line('Install the rounded status icons into installed Nirvana themes.', 'interface-icons/status', export, apply_status)
