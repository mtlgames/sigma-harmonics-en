"""Long Echo names in the Notebook (table 04390, one-line rows). The list has room for 16 tiles and wraps a longer
name over itself (58 names in v0.9.1). Plain text spaces each letter by 2 px; a name over LIMIT is packed into
9-column chunk glyphs with 1 px spacing instead, in the 9 px font or, if still too wide, its condensed letters
(font/px9c.txt). Fonts 04391 and 04392 hold the same characters for the two text directions, so both get the chunks.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import fit  # noqa: E402
import latin  # noqa: E402
import nftr  # noqa: E402

FONTS = (4391, 4392)
LIMIT = 126                    # past 16 tiles (128 px, text starts 1 px in) a white block shows, past ~132 it wraps
SLICE, ROWS = 9, 9             # chunk glyph = the fonts' 9x9 cell
CODE0, CODE1 = 0xF900, 0xFE00  # CJK compatibility range, free in both fonts


def is_name(r):
    """Echo names and board headings: one line, not the <Name> description."""
    return r['id'].startswith('04390') and fit.NL not in r['en'] and not r['jp'].startswith('《')


def _adv(ch, g):
    return 2 if ch == ' ' else len(g[ch][0]) + 1


def px(name, condensed):
    return sum(_adv(ch, latin.px9(condensed)) for ch in name) - 1


def errors(name):
    w = px(name, True)
    return [f'Echo name too wide even condensed: {w}px (max {LIMIT}px)'] if w > LIMIT else []


def chunked(name):
    return fit.width(name, ui=True) > LIMIT


def slices(name):
    """[(9 rows of up to 9 columns as '#.' strings)] of the name drawn on one strip."""
    condensed = px(name, False) > LIMIT
    g = latin.px9(condensed)
    rows = [''.join(('..' if ch == ' ' else g[ch][y] + '.') for ch in name)[:-1] for y in range(ROWS)]
    return [tuple(r[x:x + SLICE] for r in rows) for x in range(0, len(rows[0]), SLICE)]


class Plan:
    def __init__(self, names):
        used = sorted({s for n in names if chunked(n) for s in slices(n)})
        assert len(used) <= CODE1 - CODE0, len(used)
        self.code = {s: CODE0 + k for k, s in enumerate(used)}

    def encode(self, name):
        return ''.join(chr(self.code[s]) for s in slices(name))

    def font(self, x):
        p = latin.params(x)
        assert (p['w'], p['h'], p['bpp']) == (SLICE, ROWS, 1) and p['flags'] in (0, 2), p
        assert not set(self.code.values()) & nftr.codes(x), 'chunk codes overlap the font'
        new = {}
        for s, cp in self.code.items():
            n = len(s[0])
            rows = [[int(c == '#') for c in r.ljust(SLICE, '.')] for r in s]
            new[cp] = (latin.pack(latin.orient(rows, p['flags'], SLICE, ROWS), 1, p['size']), 0,
                       SLICE if p['flags'] else n, n - 1)  # the renderer adds 1 px to the advance
        return nftr.add_glyphs(x, new)
