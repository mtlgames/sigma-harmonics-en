"""One-command check (pre-commit and CI run this): every test file and the text lint, side by side. Exit 1 if any fails."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = [sys.executable, '-X', 'utf8']


def main():
    steps = [[*PY, '-m', 'pytest', '-q', '-p', 'no:cacheprovider', str(t)] for t in sorted((ROOT / 'tests').glob('test_*.py'))]
    assert steps, 'no tests found'
    steps.append([*PY, str(ROOT / 'tools' / 'lint.py')])
    runs = [(c[-1], subprocess.Popen(c, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     encoding='utf-8', errors='replace')) for c in steps]
    failed = []
    for name, p in runs:
        out = p.communicate()[0]
        print(f'== {Path(name).name}\n{out.strip()}', flush=True)
        if p.returncode:
            failed.append(Path(name).name)
    print(f'check: FAILED {", ".join(failed)}' if failed else 'check: ok')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
