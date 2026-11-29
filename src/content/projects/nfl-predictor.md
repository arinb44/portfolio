---
draft: false
title: Fourth and Why
oneLine: Predicts each NFL team's win probability and explains which factors drove each pick.
role: "Solo project for Michigan Edge, the University of Michigan sports analytics club: data pipeline, features, model, dashboard and the weekly automation."
stack: [Python, pandas, scikit-learn, Streamlit]
year: 2026
order: 1
featured: true
series: prediction
demo:
  url: https://arinb44.github.io/NFLGamePredictorModel/
  kind: live
  coldStartSeconds: 30
repo: https://github.com/arinb44/NFLGamePredictorModel
metric:
  value: 65.5%
  label: winner accuracy
  baseline: 53.7% for always picking the home team
  context: "held-out 2019–2025 seasons, 1,954 games; Vegas favourites: 66.4%"
predella:
  image: ../../assets/projects/nfl-predictor/predella.png
  alt: "Placeholder: NFL Predictor predella scene"
layers:
  - name: varnish
    status: finished
    text: >-
      The live dashboard opens on a formation: every section is a player at the line of scrimmage, and the quarterback
      has this week's games. This Week lists every game with the model's win chance against the Vegas line and the
      game's biggest factor. The selected game shows both teams' win probabilities, the model's spread against Vegas
      and one sentence on what carries the pick. It runs Streamlit in the browser on GitHub Pages and updates itself
      three times a week.
    images:
      - src: ../../assets/projects/nfl-predictor/varnish.png
        alt: >-
          Fourth and Why's This Week view for week 12 of 2026: a list of games with the model's picks marked right or
          wrong, beside the Falcons at Vikings panel: Vikings 76.6% to Falcons 23.4% against Vegas 72.7%, model spread
          MIN -9.5 against Vegas MIN -7, and the summary "Defense and home field carry the Vikings."
        caption: The live dashboard's This Week view, captured on 29 November 2026.
  - name: paint
    status: finished
    text: >-
      Every pick breaks down exactly. The model adds up weighted home-minus-away differences, so the dashboard draws
      each pick as a play diagram: it starts at 50% for two evenly matched teams on neutral ground, and each factor
      runs one route toward the team it favours, biggest first, until the line reaches the model's probability.
      Related features are grouped (quarterback, defense, home field, fatigue) and the steps sum exactly, which a test
      checks. A what-if option shows how much a backup quarterback would change a game.
    images:
      - src: ../../assets/projects/nfl-predictor/paint-1.png
        alt: >-
          Play diagram for Falcons at Vikings, from 50% to 76.6% for Minnesota, with Vegas at 72.7%: defense +10.3,
          home field +6.5, scoring and record +4.6, quarterback +3.6, offense +3.3 for Atlanta, special teams +3.0,
          rest +2.7 for Atlanta, Elo +2.5, then smaller factors.
        caption: How the prediction is built for Falcons at Vikings, week 12 of 2026.
  - name: underpainting
    status: finished
    text: >-
      Each game is one row from the home team's side, and every feature is a home-minus-away difference built only from
      information available before kickoff; a test proves no feature sees the game it predicts. Models are judged
      walk-forward: train through one season, test on the next. Logistic regression beat random forest and gradient
      boosting on log loss and is the easiest to explain, so it is the final model. Vegas lines are a benchmark only,
      never an input. A scheduled job refreshes the data on Thursday, Sunday and Monday and commits each prediction
      before kickoff, so the record is timestamped.
    images:
      - src: ../../assets/projects/nfl-predictor/underpainting.png
        alt: >-
          Diagram in four steps: public data (nflverse play-by-play, schedules, rosters and injury reports since 2006;
          Open-Meteo weather) to home-minus-away features, to a walk-forward logistic regression, to picks with reasons
          on a Streamlit dashboard. Below: a scheduled job runs it three times a week, and a leakage test checks it.
        caption: How the data, features, model and dashboard fit together.
  - name: underdrawing
    status: finished
    text: >-
      It started on 21 September 2026 with a data loader and an exploration notebook. The notebook's first chart asked
      the simplest question: how often does the home team win? In most seasons since 2006 the answer was between 53%
      and 60%, and lower since 2019. The next commits added team stats, Elo and leakage tests, then the logistic
      regression, and then the dashboard and its factor explanations.
    images:
      - src: ../../assets/projects/nfl-predictor/underdrawing-1.png
        alt: >-
          Line chart of the home team's regular-season win rate by season, 2006 to 2026: mostly between 0.53 and 0.60,
          down to about 0.50 in 2020 and between 0.50 and 0.56 since.
        caption: The first chart in the first notebook, from September 2026 (the 2026 point covers its first games).
---
