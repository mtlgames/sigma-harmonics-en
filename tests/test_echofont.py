import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import echofont  # noqa: E402
import latin  # noqa: E402
import nftr  # noqa: E402
import text  # noqa: E402


def names():
    return [r['en'] for r in text.load_script()[4390] if r['en'] and echofont.is_name(r)]


def test_every_name_draws_on_one_line():
    ns = names()
    long = [n for n in ns if echofont.chunked(n)]
    assert len(ns) > 300 and len(long) > 40
    assert [e for n in long for e in echofont.errors(n)] == []
    for n in long:
        s = echofont.slices(n)
        assert sum(len(c[0]) for c in s) <= echofont.LIMIT
        assert all(len(c) == 9 for c in s)
    assert not echofont.chunked("Nene's Body")


@pytest.mark.skipif(not text.ROM.exists(), reason='original ROM not in rom/')
def test_chunks_in_both_fonts():
    _, c = text.load_rom()
    byid = {f['id']: f for f in c.files}
    name = 'Two Who Defeated a Great Ouma'
    p = echofont.Plan([name])
    for fid in echofont.FONTS:
        x = p.font(latin.add_ascii(c.get(byid[fid])))
        widths = [nftr.widths(x, nftr.lookup(x, ord(ch))) for ch in p.encode(name)]
        assert sum(w[2] + 1 for w in widths) == echofont.px(name, echofont.px(name, False) > echofont.LIMIT)
