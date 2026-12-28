"""Show every dialogue row of the built ROM in the game's own speech bubble, without needing its scene.

python -X utf8 tools/debug/rows.py [--rom build/sigma_en.nds] [--out work/qa/events/rows] [--part K/N] [--only 04010:0003,..]

rows.lua keeps a state just before a line of the opening scene is fetched, then for each row loads it, puts the row (its
bytes read from this ROM) in that line's place and takes the picture. It proves each row draws in the real bubble without
a hang or a cut; it does not prove a row is reached in the story or suits its scene (tour.py does that for the events it
can play). Writes <table>_<row>.png per row, and log.txt with the TEXT lines textcover.py reads.
Re-run to resume: rows with a picture are skipped. A different ROM needs a new --out.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'tools'))


def rows(rom_path):
    """[(table, row, bytes with NUL)] of every translated dialogue row, as stored in the ROM."""
    import batches
    import cpk
    import rom
    import strtab
    import text
    c = cpk.Cpk(rom.get_cpk(Path(rom_path).read_bytes()))
    files = {f['id']: f for f in c.files}
    meta, out = batches.load_meta(), []
    for t, rs in text.load_script().items():
        if meta[t]['form'] != 'dlg':
            continue
        stored = strtab.decode(c.get(files[t]))
        for k, r in enumerate(rs):
            if batches.is_text(r['jp']):
                out.append((t, k, stored[k].encode('utf-8') + b'\0'))
    return out


def emu(rom, out, *args):
    return subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'tools/skill.py'), 'emu.py', rom, '--out', str(out),
                           '--shot-every', '0', '--script', str(HERE / 'rows.lua'), *args], cwd=ROOT).returncode


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--rom', default='build/sigma_en.nds')
    ap.add_argument('--out', default='work/qa/events/rows')
    ap.add_argument('--part', default='1/1')
    ap.add_argument('--only')
    ap.add_argument('--timeout', default='7000')
    a = ap.parse_args()
    base = (ROOT / a.out).resolve()
    ready = base / 'boot/ready.dst'
    if not ready.exists() and emu(a.rom, base / 'boot', '--route', str(HERE / 'newgame.txt'), '--frames', '9000', '--timeout', '900',
                                  '--debugger', '--var', 'BOOT=1'):
        return 1
    k, n = map(int, a.part.split('/'))
    todo = rows(ROOT / a.rom)
    if a.only:
        want = set(a.only.split(','))
        todo = [r for r in todo if f'{r[0]:05d}:{r[1]:04d}' in want]
    todo = todo[(k - 1) * len(todo) // n:k * len(todo) // n]
    left = [r for r in todo if not any(base.glob(f'part{k}_*/{r[0]:05d}_{r[1]:04d}.png'))]
    print(f'{len(todo)} rows, {len(left)} to show')
    if not left:
        return 0
    out = base / f'part{k}_{len(list(base.glob(f"part{k}_*")))}'  # a run per folder: each keeps its own log.txt
    out.mkdir(parents=True)
    (out / 'rows.txt').write_text(''.join(f'{t:05d} {i:04d} {b.hex()}\n' for t, i, b in left), encoding='ascii', newline='\n')
    with tempfile.TemporaryDirectory() as tmp:  # the state is read once per row: keep it off a slow project drive
        code = emu(a.rom, out, '--state-in', shutil.copy(ready, tmp), '--frames', '4000000', '--timeout', a.timeout,
                   '--var', f"ROWS='{(out / 'rows.txt').as_posix()}'")
    done = len(list(out.glob('0*_*.png')))
    print(f'{done}/{len(left)} rows shown')
    return code or done < len(left)


if __name__ == '__main__':
    sys.exit(main())
