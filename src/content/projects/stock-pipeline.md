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
  url: https://tidetable.arinbarman.com/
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
      The site opens on a night map of the world's cargo: 45 ports and 28 straits, the likely sea routes of one commodity at a
      time, and the conflicts those routes pass. Below it are the ranges: 13 stocks in 4 industries, and how far each could
      move in 5, 20 and 60 trading days. A wider bar of light means less is known. Choosing a range shows how such ranges did
      in the past. The full dashboard, which also tests whether ships, page views or online sales move before share prices
      do, runs on my computer.
    images:
      - src: ../../assets/projects/stock-pipeline/varnish.jpg
        alt: >-
          Tide Table's opening page: the heading "How far prices could move, not which way" above a dark world map, with
          crude oil routes drawn as lines of light between ports and red rings around straits near conflicts.
        caption: The opening map, showing crude oil routes, with data up to 28 December 2026.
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
          Chart of how often each name's price landed inside its range in 2026, one light per name, in rows for 5, 20 and 60
          days. Most lights sit near the 80% goal line; at 60 days they spread out, and Whirlpool is lowest at 43%.
        caption: How often the ranges held in 2026, the year kept aside.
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
