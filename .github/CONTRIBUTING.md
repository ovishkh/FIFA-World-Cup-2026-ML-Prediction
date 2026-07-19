# Contributing to FIFA World Cup 2026 ML Prediction

Thank you for considering a contribution! This document describes how to set up
the project, run the tests, and submit changes.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [Running the Tests](#running-the-tests)
5. [Project Structure](#project-structure)
6. [Submitting a Pull Request](#submitting-a-pull-request)
7. [Reporting Bugs](#reporting-bugs)
8. [Suggesting Features](#suggesting-features)

---

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md).
By participating you agree to abide by its terms.

---

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/FIFA-World-Cup-2026-ML-Prediction.git
   cd FIFA-World-Cup-2026-ML-Prediction
   ```
3. Create a feature branch:
   ```bash
   git checkout -b feat/my-improvement
   ```

---

## Development Setup

Requires **Python 3.10+**.

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate

# Install the package in editable mode + dev extras
pip install -e ".[dev]"
```

> **Datasets are not included** in this repository.
> Download them from the sources listed in the README and place them under
> `extracted/` before running the full pipeline.

---

## Running the Tests

```bash
pytest
```

Tests live in `tests/` and cover structural invariants (bracket, draw config)
and the club-strength lookup. They do **not** require the datasets.

To run with coverage:
```bash
pytest --cov=wc2026 --cov-report=term-missing
```

---

## Project Structure

```
.
├── wc2026/                # Python package (model source)
│   ├── config.py          # Draw, bracket, name normalisation
│   ├── elo_features.py    # Leak-free Elo feature engineering
│   ├── train.py           # XGBoost + Poisson models + backtest
│   ├── simulate.py        # Monte-Carlo tournament engine
│   ├── report.py          # Group tables, bracket, chart
│   ├── club_strength.py   # Club name → quality score
│   ├── squads_2026.py     # 2026 call-ups
│   ├── club_features.py   # Squad-quality → Elo adjustment
│   ├── export_bracket.py  # JSON export for visualiser
│   └── run_all.py         # One-command pipeline
├── docs/                  # GitHub Pages visualiser
├── tests/                 # pytest test suite
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Submitting a Pull Request

1. Make your changes on a feature branch.
2. Add or update tests where relevant.
3. Make sure `pytest` passes with no failures.
4. Push your branch and open a PR against `main`.
5. Fill in the PR template — a reviewer will be assigned automatically.

Please keep PRs focused: one logical change per PR is easiest to review.

---

## Reporting Bugs

Use the [Bug Report](.github/ISSUE_TEMPLATE/bug_report.md) issue template.
Include your Python version, OS, a minimal reproduction, and the full
traceback.

---

## Suggesting Features

Use the [Feature Request](.github/ISSUE_TEMPLATE/feature_request.md) template.
Describe the problem you're solving and your proposed approach.
