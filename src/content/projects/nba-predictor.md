---
draft: false
title: The Tip Off
oneLine: Predicts NBA winners, margins and calibrated win probabilities.
role: "Solo project for Michigan Edge, the University of Michigan sports analytics club: data, features, model and calibration, the Streamlit app and the weekly data job."
stack: [Python, scikit-learn, Streamlit, Plotly, Docker]
year: 2026
order: 3
series: prediction
demo:
  url: https://machinelearningnba-p3cxa6nsk6hgcuclcwssdx.streamlit.app
  kind: live
  coldStartSeconds: 67
repo: https://github.com/arinb44/MachineLearningNBA
metric:
  value: 67.5%
  label: winner accuracy
  baseline: 55.2% for always picking the home team
  context: "full 2025–26 regular season, 1,225 games the model never trained on"
predella:
  image: ../../assets/projects/nba-predictor/predella.png
  alt: "Placeholder: NBA Predictor predella scene"
layers:
  - name: varnish
    status: finished
    text: >-
      The live app opens on a half court: each section plays a position in a pick-and-roll, beside the model's picks
      for the next game day. Predictions shows a daily slate from the NBA schedule, one row per game with the tip-off
      time and TV network, a tug-of-war bar between the two win probabilities, and the pick written as a margin. You
      can step through game days or follow one team. Teams and Players chart power rankings, offense against defense
      and each rotation player's profile, and About explains the model and where the data comes from.
    images:
      - src: ../../assets/projects/nba-predictor/varnish.jpg
        alt: >-
          The Tip Off's daily slate for Sunday 29 November 2026, 10 games: Heat at Cavaliers at 3:30 PM on DAZN (41 to 59,
          Cavaliers by 2.2, close to a coin flip) and Lakers at Grizzlies at 4:00 PM (75 to 25, Lakers by 11.8, injury
          adjustment -0.3 points), each row with logos and a tug-of-war bar.
        caption: >-
          The live app's daily slate, captured on 29 November 2026. Until new-season results come in, it uses each team's
          form through April 2026.
  - name: paint
    status: finished
    text: >-
      Each prediction answers three questions: who wins, by how many points, and how sure the model is. On the full
      2025–26 regular season, scored only on games it never trained on, it picked 67.5% of winners against 55.2% for
      always picking the home team, and its margins were off by 11.91 points on average against 13.40 for a constant
      home-court edge. Any two teams can be compared, with an adjustment for players on the injury report.
    images:
      - src: ../../assets/projects/nba-predictor/paint-1.jpg
        alt: >-
          The Any matchup view for Warriors at Celtics, next meeting 10 February at TD Garden: a large "93%, Celtics win
          it" above a tug-of-war bar (GSW 7%, BOS 93%) and three figures: predicted margin 24.0 points, win probability
          93.1% and injury adjustment +8.8 points.
        caption: Any two teams, with the predicted margin, the win probability and the injury adjustment.
  - name: underpainting
    status: finished
    text: >-
      Game results and player stats come from the NBA API; rosters, the schedule and injuries come from ESPN, refreshed
      every Monday by a GitHub Actions job that commits them. Every feature is computed only from games played before
      the one being predicted: season-to-date margin, last-10 form, home and road splits, rest days and back-to-backs.
      A random forest predicts the margin, and a logistic calibrator fit on held-out predictions turns it into a win
      probability. Training is walk-forward, the app calls the same prediction code as the command line, and Docker
      trains and predicts in one command.
    images:
      - src: ../../assets/projects/nba-predictor/underpainting.png
        alt: >-
          Diagram in four steps: the NBA API and ESPN, to point-in-time features, to a random forest for the margin and a
          logistic calibrator for the probability, to the Streamlit app. Below: a weekly GitHub Actions data refresh and
          tests on the feature code.
        caption: How the data, features, model and app fit together.
  - name: underdrawing
    status: finished
    text: >-
      It began as a folder of scripts and spreadsheets: data gathering, an injury tracker, a betting calculator and an
      accuracy tracker. The confidence it reported came from a hand-tuned formula. The first real change after moving it into
      git, on 31 August 2026, fixed data leakage: features became point-in-time, validation became walk-forward, and
      calibrated probabilities replaced the formula. The demo, logos and weekly data job came after.
    images:
      - src: ../../assets/projects/nba-predictor/underdrawing-1.png
        alt: >-
          The original accuracy tracker's dashboard: cumulative accuracy settling at 70.0% over about 230 tracked
          predictions, confidence against margin error, a histogram of margin errors, and accuracy by confidence range.
        caption: The original tracker's dashboard, from the scripts the project grew out of.
---
