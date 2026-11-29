# Bring the Fourth and Why, Full Count and Tip-Off pages up to date with the redesigned apps: Implementation Summary

**Prepared by:** Sports Revamp Writer
**Date:** 2026-11-29
**Status:** Complete

## 1. Overview
The three sports projects were redesigned between 19 and 24 November 2026. Read-only clones showed that the redesigns changed the apps' look and navigation only: the models, data, results files and README numbers are the same. The three project pages now describe and show the redesigned apps. The hero text and five screenshots are new, and the capture script works against the new apps. The NBA project is renamed "The Tip Off" to match its app. Metrics, stack, architecture diagrams and Origins were re-checked and needed no change.

## 2. Requirements Checklist
| # | Requirement | Status | Note |
|---|---|---|---|
| 1 | Hero text describes each redesigned app | Done | NFL formation home and This Week; MLB batter's box and six sections; NBA half court, slate rows, About |
| 2 | NFL Key features: play diagram, not waterfall; "sums exactly" still true | Done | Same `src.explain.waterfall` data; tests `test_contributions_sum_to_model_probability`, `test_waterfall_ends_at_model_probability` |
| 3 | NBA Key features shows the redesigned Any matchup | Done | Warriors at Celtics, 93% |
| 4 | Recaptured images have matching alt and dated captions | Done | All captured 29 November 2026 |
| 5 | Five capture entries work against the new apps | Done | `nfl-hero`, `nfl-waterfall`, `mlb-hero`, `nba-hero`, `nba-matchup` |
| 6 | Metrics, stack, links, architecture, Origins re-checked | Done | No changes needed |
| 7 | NBA rename everywhere visible | Done | Page, About, `PRODUCT.md`, e2e test, diagram source comment. Not in `.impeccable/design.json` (out of scope) |
| 8 | `npm test` passes | Done | See section 5 |

## 3. Changes Made
- `scripts/capture.mjs`: NFL shots open This Week from the formation home (by the `.st-key-h_this_week` container, since the buttons have an empty `aria-label`); `nfl-waterfall` frames the play diagram; `mlb-hero` opens `/#predict` and frames from the matchup card; NBA shots open `/predictions`, and the Any matchup clip starts at its heading.
- `src/content/projects/nfl-predictor.md`: hero and Key features text, alt, captions.
- `src/content/projects/mlb-predictor.md`: hero text, alt, caption.
- `src/content/projects/nba-predictor.md`: title "The Tip Off", hero text, alt and caption for both recaptured images.
- `src/assets/projects/nfl-predictor/varnish.png`, `paint-1.png`; `mlb-predictor/varnish.jpg`; `nba-predictor/varnish.jpg`, `paint-1.jpg`: recaptured.
- `src/pages/about.astro`, `PRODUCT.md`, `tests/e2e/site.spec.ts`, `scripts/diagrams/nba-predictor.html` (comment): the NBA rename.
- `output/sports-revamp/`: agent definition, plan, progress, decisions, this summary.

## 4. How to Use / Run
- Recapture any of the images: `npm run capture -- nfl-hero nfl-waterfall mlb-hero nba-hero nba-matchup` (wake the Render MLB demo first; the NFL dashboard takes 10–30 s to load).
- Tests: `npm test`.

## 5. Testing
`npm test` after each milestone, and finally: `astro check` 0 errors / 0 warnings, 9 pages built, unit 12/12, Playwright 56/56 (axe WCAG 2.2 AA, no TODO/placeholder, titles don't break mid-word, links, prev/next). Each recaptured image was checked by eye, and each page was viewed in the browser (NBA also at 375 px). No new tests: the change is content only.

## 6. Commits
- `f33b865` Show the redesigned Fourth and Why dashboard on its project page
- `34c2ef2` Show the redesigned Full Count app on its project page
- `0e07d49` Rename Tip-Off to The Tip Off and show its redesigned app

All on `sports-revamp` (from `main` at `212c8fd`), pushed to `origin`.

## 7. Decision Log
New project; repository `arinb44/portfolio`; new branch from `main`; read the repos before planning; rename NBA to "The Tip Off"; prediction views lead each page (see `decisions.md`).

## 8. Known Issues & Next Steps
- The live site (Cloudflare Pages) changes only after `sports-revamp` is merged into `main`.
- `fix-stalled-intro` (the intro skip fix) was already merged on 19 November as PR #2 (`4106c3e`). Local `main` was out of date when this work started, which is why earlier notes called it unmerged.
- The screenshots show live data from 29 November; NBA predictions still use form through April 2026 until new-season results arrive.
- `.impeccable/design.json` still says "Tip-Off" in a sample nav snippet (a design record, left as is).
- The home page loops are painted artwork from `project-visuals` and were not reviewed against the new app colours.
- `public/cv.pdf` was out of scope; check whether it names the projects.
