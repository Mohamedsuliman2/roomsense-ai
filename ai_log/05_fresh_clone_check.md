# 05 — Fresh-clone reproducibility check (Claude, 7 Dec 2026)

**What was done (actually performed):**
1. `git clone` of the repository into a new, separate directory.
2. A brand-new virtual environment with Python 3.11.18; `pip install -r requirements.txt`.
3. `python run_all.py` (26 s) then `python -m pytest -q` (29 passed).
4. Compared the regenerated `results/` with the committed copy.

**Outcome:** every metrics CSV, `predictions.csv`, JSON summary and PNG figure was identical. Differences were limited to:
- `run_metadata.json` → `runtime_seconds` (25.6 vs 25.7)
- `sensor_combinations.csv` → the `train_seconds` timing column only (all metric columns identical)
- SVG files → random internal clip-path IDs. **Fix:** set `svg.hashsalt` in `src/visualizations.py`; two consecutive runs afterwards produced byte-identical SVGs.

**Limits of this check:** the fresh clone ran on the same Linux cloud machine type, not on Windows or macOS. Different CPUs/BLAS libraries could change Logistic Regression results in far decimal places; the test compares at 6 decimals and the README at 3.
