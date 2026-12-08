# 03 — Results and verification (Claude)

## Tests performed
- `python -m pytest -q`: 29 tests passed (data checks, partition overlap and time order, no target or timestamp in the inputs, scaler fitted on training rows only, valid predictions, metric correctness on a hand-checked example, 31 combinations, saved figures and tables present, saved chronological metrics re-computed and matched to 6 decimals, README tables match the saved metrics).
- Quick mode (`--quick`) ran in about 15 s and left `results/` byte-identical (checksum compared before and after).
- Streamlit app loaded with no exceptions (Streamlit `AppTest`); the CLI demo ran.
- Fresh-clone check: done; see `05_fresh_clone_check.md` (all metrics identical).

## Main outcomes (full run)
- Primary model: Logistic Regression (validation macro F1 0.973).
- Test session macro F1: LR 0.551, DT 0.548, RF 0.508, GB 0.354, baseline 0.308.
- Random split macro F1: 0.982–0.990 for the four learners.
- Light alone met the 3-point criterion on validation (0.999) but scored 0.548 on test.
- Runtime: about 27 s for the full run on a 2-CPU cloud machine.

## Remaining issues
- Official UCI download untested from the workspace (network policy).
- Test session has no 1-person readings.
- The topic must match the approved proposal (student to confirm with the professor).
