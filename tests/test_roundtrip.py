import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import cpk  # noqa: E402
import rom  # noqa: E402
import strtab  # noqa: E402
import text  # noqa: E402

needs_rom = pytest.mark.skipif(not text.ROM.exists(), reason='original ROM not in rom/')


@pytest.fixture(scope='module')
def orig():
    return text.load_rom()


@needs_rom
def test_identity_rebuild(orig):
    data, c = orig
    assert rom.put_cpk(data, c.build()) == data


@needs_rom
def test_strtab_roundtrip_and_script_matches_rom(orig):
    _, c = orig
    script = text.load_script()
    seen = set()
    for f, b in text.tables(c):
        s = strtab.decode(b)
        assert strtab.encode(s, strtab.tail_pad(b)) == b
        assert [r['jp'] for r in script[f['id']]] == s, f['name']
        seen.add(f['id'])
    assert seen == set(script)


@needs_rom
def test_head_is_the_start_of_the_file(orig):
    _, c = orig
    for f in [f for f in c.files if f['usize'] and f['size'] != f['usize']][::200]:
        assert c.head(f) == c.get(f)[:0x100], f['id']


@needs_rom
def test_menu_title_changes_only_the_banner_titles(orig):
    data, _ = orig
    b = int.from_bytes(data[0x68:0x6C], 'little')
    assert int.from_bytes(data[b + 2:b + 4], 'little') == rom.crc16(data[b + 0x20:b + 0x840])  # same CRC as the game's own
    new = rom.menu_title(data, 'Sigma Harmonics')
    assert new[b + 0x340:b + 0x440].decode('utf-16le').rstrip('\0') == 'Sigma Harmonics'
    assert new[:b + 2] == data[:b + 2] and new[b + 4:b + 0x240] == data[b + 4:b + 0x240] and new[b + 0x840:] == data[b + 0x840:]


def test_utf_build_roundtrip():
    cols = [('ID', 0x52, None), ('FileSize', 0x54, None), ('Name', 0x5A, None), ('K', 0x34, 7)]
    rows = [{'ID': 1, 'FileSize': 70000, 'Name': 'a', 'K': 7}, {'ID': 2, 'FileSize': 3, 'Name': 'あ', 'K': 7}]
    b = cpk.utf_build('T', cols, rows)
    assert cpk.utf_parse(b) == ('T', cols, rows)


@needs_rom
def test_screen_edit_roundtrip(orig):
    import scredit
    _, c = orig
    byid = {f['id']: f for f in c.files}
    for n in (63, 93, 2624, 1118):  # 8bpp, 4bpp with per-tile palettes, 72 tiles sharing a blank one, 64 wide
        g, p, s = (c.get(byid[n + k]) for k in range(3))
        im = scredit.player_view(g, p, s)
        assert scredit.encode(g, p, s, im.rotate(-90, expand=True)) == (g, s)  # untouched image: bytes unchanged
        fill = [214, 82, 165] if n == 93 else [255, 255, 255]  # 4bpp cells only have their palette's colours
        recipe = {'text': [{'text': 'Test', 'box': [0, 0, 192, 256], 'size': 40, 'fill': fill}]}
        ed, ng, ns = scredit.apply(g, p, s, recipe)
        assert ng != g
        back = scredit.player_view(ng, p, ns)  # every changed pixel lands; colours only shift by quantisation
        diff = sum(1 for a, b in zip(back.getdata(), ed.getdata()) if sum(abs(x - y) for x, y in zip(a, b)) > 96)
        assert diff < 0.01 * back.width * back.height, diff


@needs_rom
def test_sprite_edit_roundtrip(orig):
    import sprite
    _, c = orig
    byid = {f['id']: f for f in c.files}
    for n, rec in sprite.recipes().items():  # every recipe: only its cells change, and what was drawn lands
        e, g, p = (c.get(byid[int(n) + k]) for k in (-1, 0, 1))
        assert sprite.apply(e, g, p, {}) == g
        ng = sprite.apply(e, g, p, rec)
        tiles, bpp, _, _, _ = sprite.gfx.ncgr(ng)
        pal = sprite.palette(p)
        for k, cell in enumerate(sprite.ncer(e)):
            old = sprite.raw_cell(cell, sprite.gfx.ncgr(g)[0], pal, bpp)[0]
            new = sprite.raw_cell(cell, tiles, pal, bpp)[0]
            if str(k) in rec:
                want = sprite.edit(old.rotate(90, expand=True), rec[str(k)]).rotate(-90, expand=True)
                bad = sum(1 for a, b in zip(new.getdata(), want.getdata()) if (a[3] > 0) != (b[3] >= 128))
                assert bad < 0.02 * new.width * new.height, (n, k, bad)
            else:
                assert new.tobytes() == old.tobytes(), (n, k)  # no tile shared with an edited cell


def test_script_ids_stable():
    for p in sorted(text.SCRIPT.glob('*.json')):
        rows = json.loads(p.read_text(encoding='utf-8'))
        assert [r['id'] for r in rows] == [f'{p.stem}:{i:04d}' for i in range(len(rows))], p.name
