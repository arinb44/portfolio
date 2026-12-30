---
draft: false
title: Tide Table
oneLine: Likely price ranges for 13 stocks, from 4.2 million data points and tested against luck.
role: "Solo project, built with AI coding tools: data pipeline, job queue, database, forecasting model, backtest and dashboard."
stack: [Python, PostgreSQL, pandas, NumPy, Streamlit, Docker]
year: 2026
order: 1
featured: true
series: prediction
demo:
  url: https://arinb44.github.io/tide-table/
  kind: live
repo: https://github.com/arinb44/tide-table
metric:
  value: 80–86%
  label: of 2026 prices landed in range
  baseline: an 80% target
  context: "scored once, on a year kept aside; direction was not predictable"
predella:
  image: ../../assets/projects/stock-pipeline/predella.png
  alt: "Placeholder: Tide Table predella scene"
layers:
  - name: varnish
    status: finished
    text: >-
      The dashboard opens on a price matrix: 13 stocks grouped into 4 industries, and where each could stand 5, 20 and 60
      trading days ahead. A stronger blue means a wider range, so less is known. Clicking a cell shows the last year's
      price, the ranges ahead and how such ranges did in the past. Other pages map cargo at 45 ports and 28 straits, and
      test whether ships, page views or online sales move before share prices do. The demo is a frozen snapshot of the ranges,
      their record and the map; the full dashboard runs on my computer.
    images:
      - src: ../../assets/projects/stock-pipeline/varnish.jpg
        alt: >-
          Tide Table's price matrix: stocks grouped by industry, each with its last price and a likely range 5, 20 and
          60 trading days ahead, shaded in stronger blue as the ranges get wider.
        caption: The price matrix, with prices up to 28 December 2026.
  - name: paint
    status: finished
    text: >-
      The model never beat the simplest guess, that a price stays where it is, clearly enough to be trusted: 0 of 51
      forecasts passed in the backtest, so the dashboard says so and centres each range on the last price. The ranges are
      the useful part. In 2026 they held 80%, 81% and 86% of outcomes at 5, 20 and 60 days, against a target of 80%, though
      the 60-day figure rests on only four separate periods per stock, and one stock stayed inside just 43% of the time.
    images:
      - src: ../../assets/projects/stock-pipeline/paint-1.png
        alt: >-
          Chart for Amazon from 2021 to 2025: a blue band shows the 20-day range given on each day, and an orange line the
          return that followed. The line stays inside the band most of the time and breaks out in sharp moves.
        caption: Amazon's 20-day ranges as they would have been given on each past day, and what then happened.
  - name: underpainting
    status: finished
    text: >-
      Ten free sources feed a job queue built in Postgres, where workers claim jobs, retry failures and stay under each
      source's rate limit. Every one of the 4.2 million stored values carries two dates: the day it describes and the day
      the public could first know it. The backtest goes by the second, so a forecast never sees a value before it was published. More
      than 300 automated tests cover the pipeline, and one changes all later data to check that earlier forecasts do not move.
    images:
      - src: ../../assets/projects/stock-pipeline/underpainting.png
        alt: >-
          Diagram in four steps: free sources on ships, page views, filings and prices, to a job queue in Postgres, to a
          walk-forward test against no change, to a Streamlit dashboard.
        caption: How the sources, queue, model and dashboard fit together.
  - name: underdrawing
    status: finished
    text: >-
      It began with a question: do ships move before share prices do? The first version ran 96 tests of ship traffic, page
      views and online sales against later returns. Three looked significant, but luck alone would give about five, and none
      survived the correction. Later, a first check of the forecasting model seemed to find skill in Walmart and Costco, until
      changing the random seed changed the answer. A stricter test replaced it, and the claims disappeared.
    images:
      - src: ../../assets/projects/stock-pipeline/underdrawing-1.png
        alt: >-
          Chart of rank correlations between Wikipedia page views and the return over the next 5 trading days, one row per
          company, each with its 95% range. All correlations lie close to zero.
        caption: The first question, tested. A line that crosses zero fits with no lead at all.
---
