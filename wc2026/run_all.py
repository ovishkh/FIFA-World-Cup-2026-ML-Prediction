"""
One-command pipeline: features -> training/backtest -> simulation + report.

Run from the **repository root**:

    python -m wc2026.run_all          # default 50 000 simulations
    python -m wc2026.run_all 100000   # custom count
"""

import subprocess
import sys

N = sys.argv[1] if len(sys.argv) > 1 else "50000"

# club_features must run before report/export so the simulator picks up the
# squad-quality adjustments (simulate.py reads outputs/club_adjustments.csv).
STEPS = [
    [sys.executable, "-m", "wc2026.elo_features"],
    [sys.executable, "-m", "wc2026.train"],
    [sys.executable, "-m", "wc2026.club_features"],
    [sys.executable, "-m", "wc2026.report", N],
    [sys.executable, "-m", "wc2026.export_bracket"],
]

for step in STEPS:
    print(f"\n>>> {' '.join(step)}")
    r = subprocess.run(step)
    if r.returncode != 0:
        sys.exit(f"Step failed: {' '.join(step)}")
print("\nDone. See outputs/ for results.")
