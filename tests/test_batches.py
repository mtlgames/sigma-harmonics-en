import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import batches  # noqa: E402
import text  # noqa: E402


@pytest.fixture
def repo(tmp_path, monkeypatch):
    monkeypatch.setattr(text, 'SCRIPT', tmp_path)
    monkeypatch.setattr(batches, 'TL', tmp_path / 'tl')
    monkeypatch.setattr(batches, 'load_meta', lambda: {4100: {'form': 'dlg', 'font': 4387, 'cell': 16}})
    monkeypatch.setattr(batches, 'glossary', lambda: [])
    rows = [{'id': '04100:0000', 'jp': 'ネオン', 'en': 'Neon'}, {'id': '04100:0001', 'jp': '$c02死$c00', 'en': '$c02Death$c00'}]
    (tmp_path / '04100.json').write_text(json.dumps(rows), encoding='utf-8')
    return tmp_path


def en(repo):
    return [r['en'] for r in json.loads((repo / '04100.json').read_text(encoding='utf-8'))]


def test_fix_checks_then_writes(repo):
    f = repo / 'fix.tsv'
    f.write_text('04100:0000\tHey, Neon\n', encoding='utf-8')
    batches.fix(f, dry=True)
    assert en(repo) == ['Neon', '$c02Death$c00']
    batches.fix(f)
    assert en(repo) == ['Hey, Neon', '$c02Death$c00']
    f.write_text('04100:0000\tNo\n04100:0001\tlost its colour code\n', encoding='utf-8')
    with pytest.raises(SystemExit):
        batches.fix(f)
    assert en(repo)[0] == 'Hey, Neon'  # one bad row: nothing written
    assert not (repo / 'tl/.apply.lock').exists()


def test_chapters_name_every_table(repo):
    syn = repo / 'synopsis.md'
    syn.write_text('## Part one\ntables: 4000-4200\n', encoding='utf-8')
    assert batches.chapters(syn, repo / 'out') == 0
    assert (repo / 'out/01_part_one.txt').read_text(encoding='utf-8').endswith('## END - 2 entries\n')
    syn.write_text('## Part one\ntables: 1-2\n', encoding='utf-8')
    assert batches.chapters(syn, repo / 'out') == 1  # table 4100 is in no part
