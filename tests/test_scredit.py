import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import scredit  # noqa: E402


def test_inpaint_removes_only_the_bright_text():
    im = Image.new('RGBA', (32, 32))
    for y in range(32):
        for x in range(32):
            im.putpixel((x, y), (0, 0, y * 2, 255))  # a dark gradient ...
    was = im.copy()
    for x in range(10, 20):
        im.putpixel((x, 15), (255, 255, 255, 255))  # ... with a white stroke on it
    scredit.inpaint(im, (5, 5, 25, 25), 128)
    assert all(abs(im.getpixel((x, 15))[2] - 30) <= 3 and im.getpixel((x, 15))[0] == 0 for x in range(10, 20))
    assert all(im.getpixel((x, y)) == was.getpixel((x, y)) for x in range(32) for y in (*range(14), *range(17, 32)))
