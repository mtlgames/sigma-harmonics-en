import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import echofont  # noqa: E402
import latin  # noqa: E402
import nftr  # noqa: E402
import text  # noqa: E402


def names():
    return [r for r in text.load_script()[4390] if r['en'] and echofont.is_name(r)]


def test_every_name_draws_on_one_line():
    ns = names()
    long = [n for n in ns if echofont.chunked(n)]
    assert len(ns) > 300 and len(long) > 20
    assert [e for n in long for e in echofont.errors(n)] == []
    for n in long:
        s = echofont.slices(n)
        assert sum(len(c[0]) for c in s) <= echofont.LIMIT
        assert all(len(c) == 9 for c in s)
    assert not echofont.chunked({'id': '04390:0283', 'jp': '', 'en': "Nene's Body"})


def test_descriptions_fit_the_board_panel():
    ds = [r for r in text.load_script()[4390] if r['en'] and not echofont.is_name(r)]
    assert len(ds) > 300 and [(r['id'], e) for r in ds for e in echofont.errors(r)] == []


def test_long_glossary_terms_fit_their_button():
    long = [r for r in text.load_script()[4741] if echofont.chunked(r)]
    assert {r['en'] for r in long} >= {'Card Wielder of Space-Time', 'History-Guiding Swordmaster'}
    for r in long:
        assert echofont.errors(r) == [] and sum(len(c[0]) for c in echofont.slices(r)) <= echofont.TERM


@pytest.mark.skipif(not text.ROM.exists(), reason='original ROM not in rom/')
def test_chunks_in_both_fonts():
    _, c = text.load_rom()
    byid = {f['id']: f for f in c.files}
    row = {'id': '04390:0225', 'jp': '', 'en': 'Two Who Defeated a Great Ouma'}
    p = echofont.Plan([row])
    for fid in echofont.FONTS:
        tight = fid in echofont.TIGHT
        x = p.font(latin.add_ascii(c.get(byid[fid]), tight=tight), tight)
        adv = lambda s: sum(nftr.widths(x, nftr.lookup(x, ord(ch)))[2] + tight for ch in s)  # noqa: E731
        assert adv(p.encode(row)) == echofont.px(row['en'], True)
        if tight:
            s = 'Nene seems to have been killed, then'
            assert adv(chr(latin.fullwidth(ch)) for ch in s) == echofont.px(s, False) + 1  # the last letter's gap
