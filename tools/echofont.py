"""Echo text (table 04390) and Glossary terms (table 04741) that are too wide for their boxes.

Fonts 04391 and 04392 (same characters, two text directions) draw the Notebook's Echo names and the Super Reasoning
board's Echo descriptions. Their renderer adds 1 px per letter itself, so these fonts are built `tight` (latin.py):
with the usual extra pixel 58 names wrapped over themselves and 140 descriptions ran off the screen in v0.9.1.
What is still too wide in the 9 px font (names over the plate behind them, terms over their button) is packed into
9-column chunk glyphs drawn with the condensed letters (font/px9c.txt).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import fit  # noqa: E402
import latin  # noqa: E402
import nftr  # noqa: E402

TIGHT = (4391, 4392)
FONTS = TIGHT + (4740,)
LIMIT = 126                    # past 16 tiles (128 px, text starts 1 px in) a white block shows, past ~132 it wraps
PLATE = 118                    # the dark plate behind the name ends here
TERM = 112                     # glossary button
DESC, DESC_LINES = 172, 3      # description panel of the board: 176 px to the screen edge
SLICE, ROWS = 9, 9             # chunk glyph = the fonts' 9x9 cell
CODE0, CODE1 = 0xF900, 0xFE00  # CJK compatibility range, free in both fonts


def is_name(r):
    """Echo names and board headings: one line, not the <Name> description."""
    return r['id'].startswith('04390') and fit.NL not in r['en'] and not r['jp'].startswith('《')


def is_term(r):
    return r['id'].startswith('04741')


def room(r):
    return TERM if is_term(r) else PLATE


def _adv(ch, g):
    return 2 if ch == ' ' else len(g[ch][0]) + 1


def px(name, condensed):
    return sum(_adv(ch, latin.px9(condensed)) for ch in name) - 1


def errors(r):
    if not is_name(r) and not is_term(r):  # a description
        lines = r['en'].split(fit.NL)
        wide = [f'{px(ln, False)}px' for ln in lines if px(ln, False) > DESC]
        return ([f'{len(lines)} lines, max {DESC_LINES}'] if len(lines) > DESC_LINES else []) + (
            [f'line too wide {wide} (max {DESC}px)'] if wide else [])
    w, top = px(r['en'], True), TERM if is_term(r) else LIMIT
    return [f'too wide even condensed: {w}px (max {top}px)'] if w > top else []


def chunked(r):
    """Is this row drawn from chunk glyphs?"""
    spaces = r['en'].count(' ') if is_term(r) else 0  # plain spaces are 1 px wider in the Glossary
    return (is_name(r) or is_term(r)) and px(r['en'], False) + spaces > room(r)


def slices(r):
    """[(9 rows of up to 9 columns as '#.' strings)] of the name drawn on one strip."""
    name, g = r['en'], latin.px9(True)
    rows = [''.join(('..' if ch == ' ' else g[ch][y] + '.') for ch in name)[:-1] for y in range(ROWS)]
    return [tuple(r[x:x + SLICE] for r in rows) for x in range(0, len(rows[0]), SLICE)]


class Plan:
    def __init__(self, rows):
        used = sorted({s for r in rows if chunked(r) for s in slices(r)})
        assert len(used) <= CODE1 - CODE0, len(used)
        self.code = {s: CODE0 + k for k, s in enumerate(used)}

    def encode(self, r):
        return ''.join(chr(self.code[s]) for s in slices(r))

    def font(self, x, tight):
        p = latin.params(x)
        assert (p['w'], p['h'], p['bpp']) == (SLICE, ROWS, 1) and p['flags'] in (0, 2), p
        assert not set(self.code.values()) & nftr.codes(x), 'chunk codes overlap the font'
        new = {}
        for s, cp in self.code.items():
            n = len(s[0])
            rows = [[int(c == '#') for c in r.ljust(SLICE, '.')] for r in s]
            new[cp] = (latin.pack(latin.orient(rows, p['flags'], SLICE, ROWS), 1, p['size']), 0,
                       SLICE if p['flags'] else n, n - tight)
        return nftr.add_glyphs(x, new)
