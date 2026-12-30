"""Cool the rendered frames a little before they are painted. Brightness is kept, so the motion and flash figures hold.

The painter's tone ramp adds its own ochre, so the way to a less golden picture is a source with a little less orange and
a little more blue. Run from the project root (the frames in <in dir> are left as they are):
  python -I output/tide-table-art/scripts/tide_grade.py <in dir> <out dir> [<strength, default 0.5>]
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image

LUMA = np.array([.2126, .7152, .0722], np.float32)
WARM_CUT, COOL = .16, np.array([-.022, .0, .044], np.float32)      # share of warm colour removed; blue added, both at strength 1
COOL = COOL - COOL @ LUMA                                          # the added blue changes no brightness

def grade(a, k):
    L = (a @ LUMA)[..., None]; c = a - L
    warm = np.clip((c[..., :1] - c[..., 2:]) / .10, 0, 1)          # 1 where red leads blue: lit stone, foam, horizon
    c = c * (1 - k * WARM_CUT * warm)
    return np.clip(L + c + k * COOL * np.clip(L / .10, 0, 1), 0, 1)     # near-black stays neutral

if __name__ == '__main__':
    src, out, k = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else .5
    t = np.full((1, 1, 3), .5, np.float32); assert abs(float((grade(t, k) @ LUMA)[0, 0]) - .5) < 1e-4, 'the grade shifts brightness'
    out.mkdir(parents=True, exist_ok=True)
    def one(p): Image.fromarray((grade(np.asarray(Image.open(p).convert('RGB'), np.float32) / 255, k) * 255 + .5).astype(np.uint8)).save(out / p.name)
    with ThreadPoolExecutor(6) as ex: n = len(list(ex.map(one, sorted(src.glob('tide_*.png')))))
    print(n, 'frames graded')
