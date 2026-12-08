# 06 — Revision and QA session (Claude, 7 Dec 2026, about 21:02–21:40 ET)

## Student-provided instructions
- **Prompt:** the full revision request, saved verbatim as `prompts/03_revision_request_session2.md` (written by the student with ChatGPT).
- **Inputs provided:** `roomsense-ai.zip` and the slide deck from session 1. Mid-session, three screenshots of ChatGPT design concepts for slides 1, 8 and 12 (an opening room with "?", a two-number bar comparison, bright vs. dim rooms).
- **Student-provided writing in this session:** none. All narrative sections remain for the student.

## Audit — actual issues found (before any change)
| Priority | Issue | Where |
|---|---|---|
| High | Slide 14 and three docs said people were present on "four days"; the data shows **3 dates** (22 Dec, 23 Dec, 10 Jan). Slide 4 (3 days) was right. | slides, README, STUDY_GUIDE, REPORT_OUTLINE |
| High | Slide 8 said macro F1 "weights all four classes equally", but the test session has only classes 0, 2, 3; the code averaged observed classes. No fixed-four-class version was reported. | slides, metrics |
| High | Random vs chronological gap described as mainly leakage. The random training set actually contains 1,640 January readings, including 151 of the 186 low-light occupied readings, and the test classes differ. There was no controlled comparison. | README, slides, docs |
| High | "Lights off" / "switched lamps on" stated as fact; the dataset only records light levels. The light summary (max of 4 channels) was not defined in the docs. | slides 12, notes, README |
| Medium | Slide 10 said removing four sensor types "cost nothing". | slides |
| Medium | Slide numbers were typed by hand into the slide script; README tables were copied by hand. | build_slides.js, README |
| Medium | Unused dependencies in `requirements.txt`: python-pptx, lxml, xlsxwriter (the slides are built with Node). | requirements.txt |
| Medium | Dashboard was a plain default layout: no hidden-answer mode, no failure panel, no light-only model, no "historical data" label. | demo/app.py |
| Medium | Figure colours were inconsistent with the requested scheme (random = blue, chronological test = amber). | fig09, fig15 |
| Low | No dedicated failure-comparison or low-light evidence figure; no dashboard screenshot in the slides. | figures, slides |
| Checked, OK | Partition order and overlap, gap (18 rows), scaler fitted on train only, no timestamp/target in X, absolute 0.03 criterion, 31 unique combinations, seeds, relative paths, class counts 8,228/459/748/694, 184/201 failure count. | code + tests |

## AI-generated work (files modified or added)
- `src/evaluate_models.py`: fixed-four-class macro F1, per-class support, three-person→empty rate; docstring explaining absent-class handling.
- `src/error_analysis.py`: `light_max()` definition, `condition_profile()`, `failure_examples()` (rule-based), fix for the missing light columns.
- `src/splitting.py`: `random_split_subset()` for the December-only sensitivity check.
- `src/result_figures.py`: fig09/fig15 colours and labels, fig15 adds the December-only bar, fig16 shades the low-light period, new fig20 (failure comparison, conceptual rooms + real readings) and fig21 (December vs January occupied readings).
- `run_all.py`: validation accuracy, sensitivity analysis, `key_numbers.json` (single source of truth), `tables.md` + automatic README table update, light-only demo model.
- `requirements.txt`: reduced to the 23 packages actually needed (all pinned); `.streamlit/config.toml` dark theme.
- `demo/app.py`, `demo/demo_data.py`, `demo/cli_demo.py`: dashboard redesign.
- `slides/build_slides.js`: rewritten to read every number from `key_numbers.json`; 15 slides following the student's outline and concepts; PDF export.
- Tests: `tests/test_consistency.py` (new) plus updates to `test_reproducibility.py`. 36 tests in total.
- Docs: README restructured; `docs/REPORT_REFERENCE.md` (replaces REPORT_OUTLINE), `report.md` template, `docs/STUDY_GUIDE.md` (defense guide, 40 questions), `docs/PRESENTATION_GUIDE.md`, `docs/CHEAT_SHEET.md`, `docs/VERIFICATION_REPORT.md`, `docs/RUBRIC_MATRIX.md`.

## Errors encountered and debugging
1. `KeyError: ['S2_Light', 'S3_Light', 'S4_Light'] not in index`: the error-analysis frame kept only S1_Light → added all four light columns.
2. Headless Chrome screenshots of Streamlit were blank (the page's websocket never connected) → used Playwright driving the system Chrome, which produced real screenshots.
3. Dashboard light reading truncated ("10 / 11 / 5…") → replaced the metrics with custom cards; the "1 people" label fixed to "1 person".
4. fig21 legend covered data points → moved below the plot.
5. Slide 13 full screenshot unreadable at slide size → cropped the real screenshot (no editing).
6. `/usr/bin/time` missing in the clean check → timed with `date`.

## Results after revision (did numbers change?)
No experimental result changed: same split, models, settings and predictions. New numbers were **added**: fixed-four-class macro F1 (LR 0.414), validation accuracy, December-only random split (LR 0.983), low-light profile, failure examples.

## Verification actually performed
- `python -m pytest -q` → `36 passed in 4.13s` (development copy) and `36 passed in 4.20s` (fresh clone).
- Fresh clone, generated results/models deleted, new Python 3.11.18 venv from `requirements.txt`: full run 33.3 s, quick run 18.7 s. 71 of 71 result files identical to the committed copies (CSV/JSON compared without timing fields; PNG/SVG/MD byte-for-byte). README unchanged after the run.
- Dashboard: launched with `streamlit run`, screenshots captured; `AppTest` runs of all four categories with reveal: 0 exceptions. CLI demo: exit code 0.
- Slides: `validate.py` passed; all 15 slides rendered to images and inspected; regenerated slide text identical to the committed deck.

## Remaining issues
- Official UCI download still untested from the workspace (network policy blocks archive.ics.uci.edu).
- Repository not yet public (no GitHub access from here; the student must push it).
- Course name, professor, team members, the GitHub URL, and all ✍️ narrative sections are still missing.
- The test set was inspected in a post-hoc check (documented).

## Student manual review
See `04_student_manual_review.md`, to be completed by the student only.
