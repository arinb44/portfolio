# Progress: Sports Revamp

- **Current phase:** Phase 5 (summary)
- **Status:** complete; merged and live

## Completed milestones
- 2026-11-29: Project root confirmed (`C:\Users\arins\Arin\School\Projects\Portfolio`). New project chosen over resuming `altarpiece-portfolio-site`, `creation-site`, `project-lineup` or `project-info`.
- 2026-11-29: Phase 1 interview confirmed; slug `sports-revamp`.
  - Goals: re-read the revamped NFL, MLB and NBA repos and demos, then update the three pages (text, metrics, stack, links, screenshots, diagrams) wherever they changed. Titles stay unless a project needs a new one.
  - Stack: Astro content, Playwright captures, HTML diagrams, writing. No new dependencies.
  - Focus: accuracy, then a small diff. Off-limits: intro, home loops, styling, Nightfall, Falling Constellations, CV, other `output/` folders.
- 2026-11-29: Repository `https://github.com/arinb44/portfolio` (`origin`), push only with approval. Branch: new `sports-revamp` from `main` (not created yet).

- 2026-11-29: Phase 2 `programAgent.md` approved.

- 2026-11-29: User approved read-only blobless clones of the three repos (scratchpad `repos/`). Findings: all three are UI redesigns (NFL 19–25 Nov, MLB 20–24 Nov, NBA 24 Nov). Models, results and README numbers are unchanged. The NBA app is renamed "The Tip Off".
- 2026-11-29: `plan.md` written (M1 NFL, M2 MLB, M3 NBA, M4 wrap-up).
- 2026-11-29: `plan.md` approved with A1 (rename NBA to "The Tip Off") and B1 (prediction views lead). Branch `sports-revamp` created from `main` (212c8fd).
- 2026-11-29: M1 Fourth and Why built (not yet committed):
  - `scripts/capture.mjs`: `nfl-hero` and `nfl-waterfall` now open This Week from the formation home (the formation buttons have an empty `aria-label`, so they're found by their `.st-key-h_this_week` container). `nfl-waterfall` frames the play diagram.
  - Recaptured `varnish.png` (This Week, week 12, Falcons at Vikings) and `paint-1.png` (play diagram).
  - Hero and Key features text, alt and captions rewritten. Checked unchanged against the repo: metric, stack, architecture, Origins, the "sums exactly" test (`tests/test_explain.py`) and the `--qb` what-if.
  - `npm test`: check 0/0, 9 pages, unit 12/12, Playwright 56/56. Page viewed in the browser.

- 2026-11-29: M1 committed as `f33b865` "Show the redesigned Fourth and Why dashboard on its project page" (no AI markers) and pushed to the new `origin/sports-revamp` (approved).
- 2026-11-29: M2 Full Count built (not yet committed):
  - `mlb-hero` opens `/#predict` (skipping the batter's-box home), clicks `#predict-btn` and frames from the matchup card down; the redesigned card is taller.
  - Recaptured `varnish.jpg` (Red Sox at Yankees, 29 Nov).
  - Hero text rewritten (batter's-box home, six sections, Matchups' head-to-head shown as context only); alt and caption updated. Checked unchanged: metric, stack, SHAP images, architecture, Origins.
  - `npm test`: check 0/0, 9 pages, unit 12/12, Playwright 56/56. Page viewed in the browser.

- 2026-11-29: M2 committed as `34c2ef2` "Show the redesigned Full Count app on its project page" (no AI markers) and pushed (approved).
- 2026-11-29: M3 The Tip Off built (not yet committed):
  - Renamed "Tip-Off" to "The Tip Off" in the page title and alt, About, `PRODUCT.md`, `tests/e2e/site.spec.ts` and the diagram's source comment (the diagram image doesn't show the name). `.impeccable/design.json` still says "Tip-Off" (design record, out of scope).
  - `nba-hero` / `nba-matchup` open `/predictions` (Home is now the half court); the Any matchup clip starts at its heading.
  - Recaptured `varnish.jpg` (slate, 29 Nov, 10 games) and `paint-1.jpg` (Warriors at Celtics, 93%).
  - Hero text rewritten (half-court home with next game day's picks, slate rows with tug-of-war bars, About page); Key features alt updated. Checked unchanged: metric, stack, architecture, Origins.
  - `npm test`: check 0/0, 9 pages, unit 12/12, Playwright 56/56. Page viewed at desktop and 375 px.

- 2026-11-29: M3 committed as `0e07d49` "Rename Tip-Off to The Tip Off and show its redesigned app" (no AI markers) and pushed (approved).
- 2026-11-29: Phase 5: `summary.md` written; `decisions.md` complete.

- 2026-11-29: Docs committed as `b717f85` "Add the sports revamp plan and summary" and pushed (approved).
- 2026-11-29: User approved opening a pull request `sports-revamp` -> `main`. `gh` 2.105.0 is installed but not signed in (`gh auth login` needed), so the PR was not opened. Drafted title: "Update the sports project pages for the redesigned apps".

- 2026-11-29: After the user signed in to `gh`, opened PR #3 (https://github.com/arinb44/portfolio/pull/3) "Update the sports project pages for the redesigned apps", `sports-revamp` -> `main`; no AI markers. Checks: Cloudflare Pages preview passed; mergeable.

- 2026-11-29: Auto-fix turned on for PR #3 (approved). `efa8bad` "Record the sports revamp pull request" pushed (approved).
- 2026-11-29: At the user's request, PR #3 merged into `main` as `62ebc76` (merge commit, after the Cloudflare Pages check passed; branch kept). Local `main` fast-forwarded. Live check on https://arin-barman.pages.dev/: all 8 pages 200; NBA title "The Tip Off", About link renamed, NFL caption "captured on 29 November 2026".

## Next step
Nothing pending. Follow-ups are in `summary.md` section 8.

## Open questions
None.

**Last updated:** 2026-11-29
