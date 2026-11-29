# Plan: Sports Revamp

## Project Title
Bring the Fourth and Why, Full Count and Tip-Off pages up to date with the redesigned apps.

## Objective
All three sports projects were redesigned between 19 and 24 November 2026, after the portfolio pages were written (18 November). The repos show that only the apps' look and navigation changed. The models, data, results files and README numbers did not. This work updates the parts of the three pages that describe or show the old apps: the hero and Key features text, four screenshots, their alt text and captions, and the capture script that makes them. It also settles whether the NBA page takes the app's new name.

## What changed in each repo (read 2026-11-29, read-only clones)
| Project | Redesign | What it changed | What it did not change |
|---|---|---|---|
| NFL, Fourth and Why | `774b9fd`..`877a3a3`, 19–25 Nov | The app itself now carries the Fourth and Why name. It has a warm dark theme in gold. Navigation is a "formation" home screen where each section is a player at the line of scrimmage. This Week is now a ruled game list beside the selected game's panel. The factor breakdown is drawn as a **play diagram** (one route per factor, from 50%) with a one-sentence summary, where it used to be a waterfall chart. The Pages deploy retries, and the data loader falls back to its cached file. | Model, features, `reports/results.json`, the 65.5% / 53.7% / 66.4% figures, the schedule (three times a week), Vegas as benchmark only |
| MLB, Full Count | `bfc6f4a`..`3bed7ae`, 20–24 Nov | The app is renamed Full Count. The home page is a **batter's box**: a strike zone with six pitches, one per section (Predictions, Players, Teams, Model, Matchups, About the data), and a 3D swing when you pick one. Model, Matchups and About the data are new views. There is a new `/head-to-head` endpoint, used for display only and not as a model feature. The matchup card was restyled. | Model, features, README results (57.8% etc.), FastAPI + Docker + Render |
| NBA, Tip-Off | `88d4fc7`, 24 Nov | The app is renamed **The Tip Off**. Navigation is now a top bar. A new Home page draws a half court with each section as a position (pick-and-roll) and shows the next game day's picks. A new About page covers the model and the data. Predictions shows the slate as game rows with tug-of-war bars, a big win-probability headline and a tale of the tape. | Model, features, README results (67.5% / 55.2%, 11.91 vs 13.40), the weekly ESPN refresh |

## Requirements
1. Each page's hero (varnish) text describes the redesigned app accurately: its home screen, its sections and what a visitor can do.
2. NFL Key features (paint) text and image describe the play-diagram breakdown, not the old waterfall chart. The claim that the steps sum exactly to the model's probability must still be true in the code.
3. NBA Key features text and image show the redesigned Any matchup view.
4. Every recaptured image has alt text that describes what it shows and a caption with the new capture date.
5. The `nfl-hero`, `nfl-waterfall`, `mlb-hero`, `nba-hero` and `nba-matchup` entries in `scripts/capture.mjs` work against the redesigned apps.
6. Metrics, stack, repo and demo links, architecture text and diagrams, and Origins text stay as they are. Each is re-checked against the repo, and changed only if the check finds something wrong.
7. If the NBA title changes, every visible mention (page, About, PRODUCT.md, tests) changes with it.
8. `npm test` passes.

## Scope
- **In:** the three content files (every field except `order`, `featured`, `draft`, `series`, `predella`), their shown images, the five capture entries above, About and `PRODUCT.md` only if the NBA title changes, and the one e2e test that names the NBA title.
- **Out:** the intro, home page and loops (they are painted artwork, not app screenshots), styling, Nightfall, Falling Constellations, CV, `.impeccable/` (a design record), other `output/` folders, and the three repos themselves.

## Technical Approach
- **Captures:** update the selectors in `scripts/capture.mjs` to the new apps and run `npm run capture -- <name>` against the live demos (real-GPU Chromium, as now). Wake the Render (MLB) and Streamlit Cloud (NBA) demos first. Sizes and formats stay the same, so file names and the content files' image paths don't change. `nfl-waterfall` keeps its name and output file (`paint-1.png`), but its comment and steps change to the play diagram.
- **Text:** rewrite only the sentences that describe the old UI, using the commit messages, `app/theme.py`, `app/matchup_card.py`, `src/api/static/index.html`, `app/home.py` and `app/about.py` as sources. Every claim is checked against the code.
- **Checks:** read the NFL `route_svg` / `src.explain.waterfall` code to confirm the "sums exactly" claim and the what-if (backup quarterback) claim, and compare the stack lists with each repo's requirements.

## Files Affected
| File | Change |
|---|---|
| `src/content/projects/nfl-predictor.md` | Hero and Key features text, alt and captions |
| `src/assets/projects/nfl-predictor/varnish.png`, `paint-1.png` | Recaptured (This Week; play diagram) |
| `src/content/projects/mlb-predictor.md` | Hero text, alt and caption |
| `src/assets/projects/mlb-predictor/varnish.jpg` | Recaptured |
| `src/content/projects/nba-predictor.md` | Title (decision A), hero and Key features text, alt and captions |
| `src/assets/projects/nba-predictor/varnish.jpg`, `paint-1.jpg` | Recaptured (slate; Any matchup) |
| `scripts/capture.mjs` | The five entries for the new apps |
| `src/pages/about.astro`, `PRODUCT.md`, `tests/e2e/site.spec.ts`, `scripts/diagrams/nba-predictor.html` (comment) | Only if the NBA title changes |
| `output/sports-revamp/*` | Progress, decisions, summary |

## Dependencies
None new. Playwright is already installed.

## Testing Strategy
- `npm test` (astro check, build, unit, Playwright + axe) after each milestone. The existing checks already cover these pages: no TODO/placeholder, alt on every image, axe WCAG 2.2 AA, titles that don't break mid-word, links, and prev/next order.
- Look at every recaptured image, and at each page in the browser at desktop and 390 px widths.
- No new tests: the change is content only, and the existing per-page checks cover it.

## Milestones
1. **M1, Fourth and Why (NFL):** fix `nfl-hero` / `nfl-waterfall`, recapture both, rewrite the hero and Key features text, re-check the rest. `npm test`. Proposed commit: "Show the redesigned Fourth and Why dashboard on its project page".
2. **M2, Full Count (MLB):** fix `mlb-hero`, recapture, rewrite the hero text, re-check the rest. `npm test`. Proposed commit: "Show the redesigned Full Count app on its project page".
3. **M3, Tip-Off / The Tip Off (NBA):** apply decision A, fix `nba-hero` / `nba-matchup`, recapture both, rewrite the hero and Key features text, re-check the rest. `npm test`. Proposed commit: "Show the redesigned NBA app on its project page".
4. **M4, wrap-up:** `decisions.md`, `summary.md`, push, and an optional pull request into `main` (asked at the time).

Each milestone ends with a commit you approve and a push to `origin/sports-revamp` you approve.

## Decision Points
- **A. NBA title.** The app now calls itself "The Tip Off" (no hyphen). The page says "Tip-Off".
  - *A1, rename to "The Tip Off"* (recommended): the page matches the app and its README badge. It touches About, `PRODUCT.md` and one test.
  - *A2, keep "Tip-Off"*: smallest diff, but the page and the app disagree.
- **B. Which screen leads each page (hero image).**
  - *B1, the same views as now, in the new look* (recommended): NFL This Week, MLB matchup card, NBA daily slate. The hero shows a real prediction first, as the page design intends, and the new home screens are described in the text.
  - *B2, the new home screens*: NFL formation, MLB batter's box, NBA half court. They show off the redesign but don't show a prediction (except NBA's next-game-day picks).

## Risks & Limitations
- The demos are live: cold starts (MLB on Render up to about 60 s, NBA on Streamlit Cloud) and live data mean the screenshots show whatever games are on that day. The NBA data runs through April 2026 until new results come in.
- Streamlit and stlite markup can change and break selectors. Each capture is checked by eye.
- The home page loops (`public/projects/*/loop.*`) are painted artwork from `project-visuals`. If they show the old app colours, that's out of scope here and would need its own task.
- The deployed site (Cloudflare Pages) updates only when `main` changes, so these updates go live only after the branch is merged.

## Open Questions
- Decisions A and B above.

**Decisions:** A1 (rename to "The Tip Off"), B1 (prediction views lead).

**Status:** Approved on 2026-11-29
