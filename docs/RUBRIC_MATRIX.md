# Rubric compliance matrix (self-audit, no grade claimed)

Status: ✅ done and verified · ⚠️ done, with a caveat · ❌ incomplete (student action needed)

| Category | Requirement | Evidence in repository | Verification performed | Status | Remaining issue |
|---|---|---|---|---|---|
| Repeatability 30% | Runs from a fresh clone without edits | `run_all.py`, README §Reproduce | fresh clone, new venv, outputs deleted first | ✅ | macOS/Windows not tested |
| | Same numbers to rounding | `results/`, `key_numbers.json` | 71/71 files identical | ✅ | — |
| | Pinned dependencies + Python version | `requirements.txt` (23 pins), `.python-version` | clean install | ✅ | — |
| | Fixed seeds | `config.SEED = 42`, `random_state`, `n_jobs=1` | repeated runs identical; tests | ✅ | — |
| | Relative paths | `config.ROOT` (pathlib) | grep for absolute paths: none | ✅ | — |
| | Single entry point | `python run_all.py` | executed | ✅ | — |
| | Data in repo or download script | `data/raw/` + `data/download_data.py` | checksum verified each run | ⚠️ | official UCI download untested here |
| | Quick mode | `--quick` → `results_quick/` | 18.7 s; full results untouched | ✅ | — |
| | No secrets | — | grep: none | ✅ | — |
| Technical quality 30% | Data understanding | figs 1–7, `data_summary.json`, `sensor_statistics.csv` | regenerated | ✅ | — |
| | Preprocessing | `src/preprocessing.py`, decision log | tests | ✅ | — |
| | Leakage prevention | chronological split + gap, pipeline scaling, no timestamps in X | `test_splits.py`, `test_preprocessing.py` | ✅ | — |
| | Valid experimental design / model selection | validation-only selection; test scored once | code review + tests | ⚠️ | test set also used in a labelled post-hoc check |
| | Appropriate metrics | observed + fixed-four-class macro F1, MAE, within-one, per-class support | `test_consistency.py` | ✅ | no one-person test data (dataset limit) |
| | Sensor ablation | 31 combinations, ablation, privacy configs | `test_models.py` | ✅ | — |
| Results & analysis 20% | Reaches the proposed goal / answers the questions | README §3, §7–9 | numbers traced to CSVs | ⚠️ | Topic must match the proposal approved on Oct 22 (confirm with the professor) |
| | Honest discussion of failures | low-light analysis, sensitivity check, limitations | figs 15, 16, 20, 21 | ✅ | — |
| | Clear visualisations | 21 figures, PNG + SVG, consistent colours | visual inspection | ✅ | — |
| Documentation 20% | README complete | title, team, problem, dataset, method, tables, reproduction | README tables auto-generated + tested | ⚠️ | team members, course and ✍️ sections missing |
| | Report ≤ 4 pages, own words | `report.md` template + `docs/REPORT_REFERENCE.md` | — | ❌ | student must write it |
| | AI-agent log | `ai_log/` incl. exact prompts | — | ⚠️ | student manual-review section empty |
| | Slides in `slides/` | .pptx + .pdf, notes on all 15 slides | rendered and inspected | ⚠️ | course/professor + GitHub URL to add; notes to personalise |
| Repository | Public GitHub repo | — | — | ❌ | student must create and push it |
| | Commit history from every member over time | 20 agent commits, all on 7 Dec | — | ⚠️ | all commits are from one day and authored "Claude"; the student's (and teammates') own commits are needed |
| | Deadline | — | — | ⚠️ | stated due date 1 Dec 2026 has passed |
