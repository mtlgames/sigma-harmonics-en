"""The player's guide (docs/guide) quotes the game: **bold** = words on the screen, so each must be in the script or a redrawn picture."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = sorted((ROOT / 'docs' / 'guide').rglob('*.md'))
ART = {'Menu', 'Battle Music', 'Job Change'}  # English in the original game's own pictures, so in no file of ours


def norm(s):
    s = re.sub(r'\$c\d\d', '', s.replace('\\n', ' ').replace('\n', ' '))
    return ' '.join(re.sub(r'[\[\]<>]', '', s).split()).rstrip('.').lower()


def strings(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('en', 'text') and isinstance(v, str):
                yield v
            else:
                yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def game_text():
    files = [*(ROOT / 'script').glob('*.json'), *(ROOT / 'font').glob('*.json')]
    text = [s for f in files for s in strings(json.loads(f.read_text(encoding='utf-8')))]
    return {norm(s) for t in text for s in (t, *re.findall(r'[\[<]([^\]>]+)[\]>]', t))}  # whole lines, and [marked] <terms>


def test_names_are_current():
    have = game_text() | {norm(s) for s in ART}
    have |= {re.sub(r'^\(\d+\) ', '', s) for s in have}  # the Shard hints start with their number
    bad = [f'{p.name}: {b}' for p in PAGES for b in re.findall(r'\*\*(.+?)\*\*', p.read_text(encoding='utf-8'), re.S)
           if norm(b) not in have]
    assert PAGES and not bad, bad


def test_links():
    slug = lambda h: re.sub(r'[^\w\- ]', '', h.lower()).strip().replace(' ', '-')
    bad = []
    for p in PAGES:
        for link in re.findall(r'\]\(([^)]+)\)', p.read_text(encoding='utf-8')):
            if '://' in link:
                continue
            path, _, anchor = link.partition('#')
            f = (p.parent / path).resolve() if path else p
            if not f.exists() or anchor and anchor not in {slug(h) for h in re.findall(r'^#+ (.+)$', f.read_text(encoding='utf-8'), re.M)}:
                bad.append(f'{p.name}: {link}')
    assert not bad, bad
