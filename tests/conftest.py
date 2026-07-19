import pathlib
import sys

# Ensure the repo root is on sys.path so `wc2026` is importable without install.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
