# Tide Table Art: Design Specification

**Date:** 2026-12-30
**Status:** finished; one of two competing scenes for Tide Table's home page loop.

## The idea
A stone tide gauge in a harbour. The water rises and falls against it, and a dark wet band stays on the stone between high and low water. That band is the project in one picture: Tide Table gives the range a price is likely to stay in. Cargo ships lie at anchor behind it, because the pipeline tracks ship traffic.

## Composition
- The gauge stands from 56% to 77% of the frame's width, centre 66% (68% at 1280 x 800, where the sides are cropped). It is about 70% of the frame's height at low water, seen from near the water, corner-on.
- Plain slate bars mark it on both faces, every third one long. There are no digits or letters anywhere.
- A quay runs in from the right edge with the same tide mark. A bulk carrier sits left of the gauge and a container ship right of it.
- The left 46% is only sea and sky, because the card covers it.

## Palette and light
- Low, warm sun from the upper left: one face of the gauge is lit and the other is in shadow. The sky's fill light on surfaces is cut to 45% to keep that contrast.
- Deep blue sky with one large lit cloud behind the gauge's head, warm air at the horizon, blue-green water, travertine stone, green weed near low water, a pale salt line just above high water.
- The clouds are drawn in the sky's shader, not modelled. Mesh clouds were tried twice and painted as spots.
- **Tint (two revisions on 2026-12-30, at the user's request):** the rendered frames are cooled a little before painting (`scripts/tide_grade.py`, strength 0.5). Warm colours lose 8% of their saturation and a little blue is added everywhere, with brightness kept. The painter's own ochre ramp is unchanged. The first version had no cooling. The second used strength 1, which the user found slightly too blue and not golden enough. The third is halfway between; 0.65 was also tried and looked too close to the second. Red minus blue on the poster frame (0-255, higher is more golden):

  | Area | First | Second | Third (current) |
  |---|---|---|---|
  | Lit stone | 131 | 102 | 117 |
  | Shaded stone | 36 | 24 | 30 |
  | Water | 32 | 14 | 22 |
  | Sky | -18 | -32 | -25 |
  | Whole picture | 51 | 32 | 41 |

- Air is a fade toward grey with distance, set in each material, so there is no volume noise.

## Motion and the loop
- 240 frames at 24 fps. Low water at frame 0, high water at frame 120: 4.2 m of tide, about 190 px or a fifth of the frame's height at the gauge.
- Six long swells (5.6 to 31 m) each make a whole number of cycles in 10 s. The cloud noise moves round a small circle in its third and fourth dimensions, and the ships roll a whole number of times. Frame 240 would equal frame 0; the script asserts this for the water.
- Foam sits on the steepest crests and washes round the foot of the gauge.

## Painter settings (`tide` in `output/project-visuals/tools/render.py`)
- `seamless=True`: the source loops exactly, so the smoothing must carry across the restart, as for Nightfall.
- `soften=2.8`: the render has almost no noise, so paint patches flipping on the waves' fine edges added flicker (1.07x the source with no blur, measured on the second tint; 0.91x at 2.8 on the current one). It also makes the patches broader.
- No `lift`, `glints` or logo boxes. `CHROMA` and `RAMP_SAT` are unchanged.
- Poster: frame 35, where most of the wet band shows.

## Measured results
| Check | Result | Limit |
|---|---|---|
| `loop.webm` | 1600 x 900, 24 fps, 240 frames, no audio, 0.48 MB | 4 MB |
| `loop.mp4` | 1600 x 900, 24 fps, 240 frames, no audio, 1.16 MB | 4 MB |
| `poster.webp` | 1600 x 900, 72 KB | 120 KB |
| Flicker ratio | 0.91 | 1.0 |
| Restart step (mean luma, 0-255) | WebM 1.29, MP4 1.11 | largest step in the loop: 1.82, 1.65 |
| General flashes per second | 1 (strict per-pixel count) | 1 |

Lowest text contrast over all 240 frames, WebM and MP4 (all 13 elements of `contrast.py` pass at each size; every element there needs 4.5 or 3):

| Size | Card count | Next lowest |
|---|---|---|
| 1280 x 800 | 5.95 | nav Projects 8.23 |
| 1440 x 900 | 5.78 | nav Projects 8.38 |
| 1920 x 1080 | 6.46 | nav Projects 8.78 |

The poster's lowest is 5.76. Two texts that `contrast.py` does not know were measured on the WebM in the same way: the gold result figure is at least 5.17 and the index along the bottom at least 5.96.

## Known weak points
- The restart step is above the median step (0.74), though inside the normal range. At the restart the water is at its lowest and the foam is fullest.
- The wet band on the sunlit face paints as warm ochre-green, so it reads less dark than on the shaded face.
- The left ship is partly under the card's gradient, and the quay hides part of the right one.
- The tide turns in 10 s, so the scene is a time-lapse tide with swells at normal speed.

## Rebuild
From the project root, with Blender 5.2, ffmpeg, node and Python (numpy, scipy, Pillow), and `art-src/creation-of-adam-3524.jpg` in place:
```
blender --background --factory-startup --python output/tide-table-art/scripts/tide_scene.py -- --out art-src/project-visuals/tide/frames --frames 1-240
python -I output/tide-table-art/scripts/tide_grade.py art-src/project-visuals/tide/frames art-src/project-visuals/tide/frames-graded
python -I output/project-visuals/tools/render.py art-src/project-visuals/tide/round tide
```
Existing frames are skipped, so delete the frames folder after changing the scene. Copy `tide-nograin.webm` and `.mp4` to `public/projects/stock-pipeline/loop.*`, and make the poster:
```
ffmpeg -i art-src/project-visuals/tide/round/poster-35.png -c:v libwebp -quality 80 public/projects/stock-pipeline/poster.webp
```
Checks: `scripts/tide_motion.py` (size, frames, restart, flashes) and `scripts/tide_boxes.cjs` (text boxes for `contrast.py --boxes`, and the `preview/` screenshots). Each has its command at the top.
