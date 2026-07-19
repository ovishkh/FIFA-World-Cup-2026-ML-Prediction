# FIFA World Cup 2026 — ML Prediction Model

<div align="center">

[![CI](https://github.com/ovishkh/FIFA-World-Cup-2026-ML-Prediction/actions/workflows/ci.yml/badge.svg)](https://github.com/ovishkh/FIFA-World-Cup-2026-ML-Prediction/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Live Bracket](https://img.shields.io/badge/Live%20Bracket-GitHub%20Pages-brightgreen)](https://ovishkh.github.io/FIFA-World-Cup-2026-ML-Prediction)

A machine-learning pipeline that predicts every stage of the **2026 FIFA World Cup**
(group stage → knockouts → champion) from 150 years of international football data,
plus a squad-quality adjustment layer derived from the actual 2026 call-ups.

**[🔴 Live interactive bracket →](https://ovishkh.github.io/FIFA-World-Cup-2026-ML-Prediction)**

</div>

---

## What It Does

The model produces:

- **Calibrated match probabilities** for every possible fixture.
- **Expected group tables** (xPts, xGD) for all 12 groups.
- **A single most-likely knockout bracket** from Round of 32 to the Final.
- **Monte-Carlo title odds** across 50 000+ simulated tournaments.

The 2026 World Cup is the first with **48 teams, 12 groups, and a top-2 +
8-best-thirds** qualification format — this project handles all that complexity
out of the box.

---

## How It Works

1. **Leak-free Elo ratings** (`wc2026/elo_features.py`) — World-Football-style
   Elo with importance-weighted K-factor and goal-difference multiplier.
   Pre-match ratings only; zero information leaks into a match's own features.

2. **Two complementary models** (`wc2026/train.py`):
   - **XGBoost** 3-class outcome classifier → calibrated win/draw/loss probabilities.
   - **Symmetric Poisson goals model** → scorelines, so group tables and
     knockout tie-breaks fall out naturally.

3. **Squad-quality layer** (`wc2026/club_features.py`, `wc2026/club_strength.py`)
   — call-ups → club quality, elite share, and cohesion, z-scored into a modest
   Elo adjustment so Elo remains the backbone.

4. **Monte-Carlo simulation** (`wc2026/simulate.py`) — 50 000+ independent
   tournaments following the official 2026 group draw and knockout bracket.

### Backtest Accuracy (out-of-sample, walk-forward)

| Tournament | Elo baseline | Poisson | XGBoost |
|---|---|---|---|
| 2018 WC | 56.2 % | 54.7 % | 53.1 % |
| 2022 WC | 54.7 % | 56.2 % | 51.6 % |

~55 % match accuracy is near the realistic ceiling for football outcome
prediction (draws make it inherently noisy). The value is the *calibrated
probabilities* that drive the simulation.

---

## Repository Structure

```
.
├── wc2026/                  # Python package (model source)
│   ├── __init__.py
│   ├── config.py            # Group draw, knockout bracket, name normalisation
│   ├── elo_features.py      # Leak-free Elo + form feature engineering
│   ├── train.py             # XGBoost + Poisson models, walk-forward backtest
│   ├── simulate.py          # Monte-Carlo tournament engine
│   ├── report.py            # Group tables, most-likely bracket, title-odds chart
│   ├── club_strength.py     # Club name → 0–100 quality score
│   ├── squads_2026.py       # 2026 call-ups (team → player clubs)
│   ├── club_features.py     # Squad-quality → per-team Elo adjustment
│   ├── export_bracket.py    # Export full bracket + odds to JSON (for the visualiser)
│   ├── compare_squads.py    # Utility: title odds with vs. without squad layer
│   └── run_all.py           # One-command pipeline
├── docs/                    # Standalone web visualiser (GitHub Pages)
│   └── index.html           # Self-contained interactive bracket (no build step)
├── visualizer/              # React canvas source of the visualiser
│   └── wc2026-bracket.canvas.tsx
├── extracted/               # Input datasets (git-ignored — see Data Sources)
├── outputs/                 # Generated models, features, results (git-ignored)
├── tests/                   # Lightweight invariant tests
│   ├── conftest.py
│   ├── test_config.py
│   └── test_club_strength.py
├── .github/                 # CI, issue templates, PR template, code of conduct
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```

`extracted/` and `outputs/` are intentionally **not committed** — datasets are
third-party and outputs are fully reproducible from `run_all.py`.

---

## Data Sources

| Path | Required | Role | Source |
|---|---|---|---|
| `extracted/archive5/results.csv` | **Yes** | Training corpus — all internationals (1872–2026) | [Kaggle: International football results](https://www.kaggle.com/datasets/martj42/international-football-results-from-1872-to-2017) |
| `extracted/archive1/elo_ratings_wc2026.csv` | No (reference) | Pre-tournament Elo & team metadata for 48 qualifiers | eloratings.net via Kaggle (CC BY-SA 4.0) |
| `extracted/archive2/fifa_mens_rank.csv` | No (reference) | FIFA ranking cross-check | [Kaggle: FIFA rankings](https://www.kaggle.com/datasets/cashncarry/fifaworldranking) |
| `extracted/archive3`, `archive4` | No (context) | Historical World Cup match archives | Kaggle |

Only `archive5/results.csv` is required to run the full pipeline.

---

## Setup

Requires **Python 3.10+**.

```bash
git clone https://github.com/ovishkh/FIFA-World-Cup-2026-ML-Prediction.git
cd FIFA-World-Cup-2026-ML-Prediction

python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate

pip install -e ".[dev]"         # installs package + test deps
```

---

## Usage

### One command (from repo root)

```bash
python -m wc2026.run_all 50000    # 50 000 Monte-Carlo tournaments
```

This runs feature engineering → model training/backtest → squad layer →
report, and writes everything to `outputs/`.

### Step by step

```bash
python -m wc2026.elo_features       # → outputs/match_features.csv, team_state.json
python -m wc2026.train              # → outputs/clf_model.joblib, poisson_model.joblib
python -m wc2026.club_features      # → outputs/club_adjustments.csv
python -m wc2026.report 50000       # → group tables, bracket, title-odds chart
python -m wc2026.export_bracket     # → outputs/bracket_full.json (for the visualiser)
```

### Outputs

| File | Contents |
|---|---|
| `wc2026_probabilities.csv` | Per-team round-by-round probabilities |
| `wc2026_predicted_bracket.json` | Concrete predicted bracket + champion |
| `bracket_full.json` | Full bracket with per-match probabilities + title odds |
| `wc2026_title_odds.png` | Title-odds chart |
| `clf_model.joblib`, `poisson_model.joblib` | Trained models |

---

## Interactive Bracket Visualiser

The exported `bracket_full.json` feeds a self-contained interactive HTML bracket
(group standings, knockout propagation, prediction modes, and Monte-Carlo
champion odds).

**[→ Live on GitHub Pages](https://ovishkh.github.io/FIFA-World-Cup-2026-ML-Prediction)**

---

## Limitations

- Football outcomes are inherently noisy; treat **probabilities**, not the
  single most-likely bracket, as the real output.
- Squad-quality coefficients are a reasoned prior — there is no historical
  squad dataset to backtest them against.
- The squad layer relies on a hand-maintained club-strength table; unrecognised
  clubs fall back to a conservative default.
- The Elo variant used is not FIFA's official ranking formula.

---

## Future Improvements

- Backtest the squad-quality layer once historical call-up data is available.
- Add player-level availability (injuries/form) rather than club-level proxies.
- Calibrate knockout extra-time/shootout parameters against historical data.
- Add a live-update mode that re-runs after each group-stage matchday.

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](.github/CONTRIBUTING.md)
before opening a pull request. See [CODE\_OF\_CONDUCT.md](.github/CODE_OF_CONDUCT.md)
for community standards.

---

## License & Attribution

Code in this repository is released under the [MIT License](LICENSE).

Datasets remain under their original licences — notably the Elo dataset is
**CC BY-SA 4.0**, crediting *World Football Elo Ratings* (eloratings.net).
Please credit the upstream dataset authors when reusing the data.

---

<div align="center">
Made with ⚽ by <a href="https://github.com/ovishkh">Ovi Shekh</a>
</div>
