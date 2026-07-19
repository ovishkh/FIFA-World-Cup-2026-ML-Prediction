# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Initial public release of the FIFA World Cup 2026 prediction model.
- Leak-free Elo feature engineering (`wc2026.elo_features`).
- XGBoost outcome classifier + Poisson goals model (`wc2026.train`).
- Squad-quality adjustment layer (`wc2026.club_features`, `wc2026.club_strength`).
- Full 2026 squad call-ups for all 48 teams (`wc2026.squads_2026`).
- Monte-Carlo tournament simulation engine (`wc2026.simulate`).
- Human-readable report + title-odds chart (`wc2026.report`).
- JSON bracket export for the interactive visualiser (`wc2026.export_bracket`).
- One-command pipeline runner (`wc2026.run_all`).
- Self-contained interactive bracket visualiser (`docs/index.html`) hosted on GitHub Pages.
- Full `.github/` community-health files: CODE\_OF\_CONDUCT, CONTRIBUTING, issue templates, PR template, CI workflow.
- MIT licence.
- `pyproject.toml` (PEP 517 — installable via `pip install -e .`).

---

## [1.0.0] — 2025-12-05

Initial project structure and model code.
