"""Motion checks on a loop: frame count, size, the restart step against the loop's own steps, and general flashes per second.

Run from the project root:  python -I output/tide-table-art/scripts/tide_motion.py <video> [<video> ...]
A flash is a pair of opposing changes in relative luminance of 10% or more, the darker below 0.80, over at least 25% of some
341 x 256 area at 1024 x 768 (WCAG 2.3.1). Changes are counted per pixel between turning points, so slow ones count too.
"""
import json, subprocess, sys
import numpy as np
from scipy.ndimage import uniform_filter

def flashes(L, fps=24):
    """Worst count of flashes in any second. L: frames x h x w at 1/4 of 1024 x 768, played twice so the restart counts."""
    ext, way = L[0].copy(), np.zeros(L[0].shape, np.int8); turns = []   # each pixel's last extreme, and its direction
    for f in L[1:]:
        up, down = f - ext >= .1, ext - f >= .1
        ok = np.minimum(f, ext) < .8; up &= ok & (way != 1); down &= ok & (way != -1)
        turns.append(up | down); way = np.where(up, 1, np.where(down, -1, way))
        ext = np.where(up | down | ((way == 1) & (f > ext)) | ((way == -1) & (f < ext)), f, ext)
    T = np.array(turns, np.float32); worst = 0
    for s in range(0, len(T) - fps + 1):                       # a pixel flashes once per two turns within the second
        n = T[s:s + fps].sum(0)
        while uniform_filter((n >= 2 * (worst + 1)).astype(np.float32), (64, 85), mode='constant').max() >= .25: worst += 1
    return worst

def frames(path, w, h, vf):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32) / 255

on, off = np.full((6, 192, 256), .6), np.full((6, 192, 256), .1)
assert flashes(np.concatenate([on, off] * 4)) == 2 and flashes(np.concatenate([on] * 8)) == 0, 'the flash counter is broken'
for path in sys.argv[1:]:
    info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-show_format', '-of', 'json', path], capture_output=True, check=True).stdout)
    v = info['streams'][0]
    a = frames(path, 1600, 900, 'null'); Y = a @ np.array([.2126, .7152, .0722], np.float32) * 255
    step = np.array([np.abs(Y[i] - Y[i - 1]).mean() for i in range(len(Y))])       # step[0] is last -> first
    s = frames(path, 256, 192, 'scale=1024:768:force_original_aspect_ratio=increase,crop=1024:768,scale=256:192:flags=area')
    lin = np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4) @ np.array([.2126, .7152, .0722], np.float32)
    print(json.dumps({'file': path, 'streams': [x['codec_type'] for x in info['streams']], 'size': f"{v['width']}x{v['height']}", 'fps': v['r_frame_rate'], 'frames': v['nb_read_frames'],
                      'MB': round(int(info['format']['size']) / 1e6, 2), 'restart_step': round(float(step[0]), 3), 'median_step': round(float(np.median(step[1:])), 3),
                      'largest_step': round(float(step[1:].max()), 3), 'flashes_per_second': flashes(np.concatenate([lin, lin]))}))
