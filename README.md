# RoomSense AI
### Camera-Free Room Occupancy Estimation Through Environmental Sensor Optimization

**Student:** Mohamed Suliman
**Assignment:** Project 2

**Report:** [RoomSense research report (PDF)](RoomSense_AI_Report.pdf).

Repository URL shown in the commands is the intended publication address; public access has not yet been verified.

## Reproduce in four commands

Requires **Python 3.11** (tested with 3.11.18). No GPU or API keys. Internet is needed for initial dependency installation; the dataset is included.

```bash
# macOS / Linux
git clone https://github.com/Mohamedsuliman2/roomsense-ai.git && cd roomsense-ai
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_all.py          # full run (measured: 33 s)
```
```powershell
# Windows (PowerShell)
git clone https://github.com/Mohamedsuliman2/roomsense-ai.git; cd roomsense-ai
py -3.11 -m venv .venv; .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run_all.py
```
Then `python -m pytest -q` runs the automated tests. Results appear in `results/` (tables, `key_numbers.json`, `RESULTS_SUMMARY.md`) and `results/figures/`. Details in [§12](#12-how-to-run).

---

## 1. Project description

RoomSense AI predicts how many people (0, 1, 2 or 3) are in a room from environmental sensor readings (temperature, light, sound level, CO₂ and motion) without a camera. It then asks how few sensor types are needed, and tests whether the predictions still hold on a recording session made two weeks after the training data.

Knowing how many people are inside a room can be useful for several reasons. For example, universities could use this information to determine whether study rooms are available, and buildings could use it to better manage their lighting, heating, and air conditioning. While cameras could be used to count people, they also raise privacy concerns.

## 2. Research questions

1. **Primary:** Can machine learning estimate room occupancy without cameras, and how few types of environmental sensors are necessary?
2. **Secondary:** How reliable are occupancy predictions when environmental conditions change between training and later testing?

## 3. Main findings

- **Familiar conditions:** Logistic Regression, chosen on validation data, scored macro F1 **0.973** on held-out December data. It beat the Decision Tree, Random Forest and Gradient Boosting models.
- **Fewer sensors:** light alone scored **0.999** on validation, within 0.03 of all five modalities. On the January test session, light alone scored **0.548** and all five scored **0.551**. Fewer sensors kept nearly the same performance, but neither configuration generalised well to the later session.
- **Realistic testing:** the same model scores **0.982** on a random split but **0.551** on the January session (observed-class macro F1; **0.414** if all four classes are averaged). Changed conditions in January are a plausible contributor, alongside temporal dependence and different class coverage (see §8).
- **The failure:** **184 of 201** (91.5%) three-person readings in the January session were predicted as an **empty room**. All 184 fall in a low-light period (every light channel under 100 lux) on 10 Jan, 15:25–17:00, while CO₂ rose from 370 to 760 ppm. In the December data, only 2 of 1,589 occupied readings were that dark. The model appears to have learned that "light on" means "people present".

The difference between the light-only model and the complete model was only 0.003 on the chronological test set. At the same time, neither model performed particularly well on the later observations. Although fewer measurements produced similar results, it would be incorrect to conclude that light alone is sufficient for a reliable occupancy monitoring system.

## 4. Dataset

| | |
|---|---|
| Name | Room Occupancy Estimation, UCI Machine Learning Repository (id 864) |
| Source | https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation · DOI https://doi.org/10.24432/C5P605 |
| Creators | Adarsh Pal Singh and Sachin Chaudhari (IIIT Hyderabad) |
| License | Creative Commons Attribution 4.0 International (CC BY 4.0); redistributed unchanged in `data/raw/` with attribution |
| Size | 10,129 rows × 19 columns (Date, Time, 16 sensor columns, target); 931,630 bytes; SHA-256 `c090ee5c…5d9c` |
| Period | 22 Dec 2017 10:49 – 11 Jan 2018 09:00 · 7 calendar dates · 3 recording sessions · median interval 31 s |
| People present on | **3 dates**: 22 Dec, 23 Dec 2017 and 10 Jan 2018 |
| Target | `Room_Occupancy_Count`: 0 / 1 / 2 / 3 people = 8,228 / 459 / 748 / 694 rows (81.2% / 4.5% / 7.4% / 6.9%) |
| Data quality | no missing values; no exact duplicate rows; 1,301 rows repeat earlier sensor values at a different time (kept: a stable, mostly empty room) |

Because 81.2% of readings are empty, a model that always says "empty" already looks accurate. That is why **macro F1** (every class counts equally) is the main metric.

Five sensor **modalities**. A modality is a group of columns, not one physical sensor:

| Modality | Columns | Units |
|---|---|---|
| Temperature | S1_Temp … S4_Temp | °C |
| Light | S1_Light … S4_Light | lux |
| Sound | S1_Sound … S4_Sound | volts (amplifier output level, not audio) |
| CO₂ | S5_CO2, S5_CO2_Slope | ppm, slope of CO₂ |
| Motion | S6_PIR, S7_PIR | binary (passive infrared) |

**Citation:** Singh, A. & Chaudhari, S. (2018). *Room Occupancy Estimation* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5P605. Provenance of the committed file and the UCI check: [`data/README.md`](data/README.md).

## 5. Methodology

**Preprocessing.** Date and Time are parsed into a timestamp and the rows sorted by time. Timestamps are used only for splitting and plots, never as model inputs. The only inputs are the 16 sensor columns. Scaling (Logistic Regression only) sits inside a scikit-learn pipeline, so it is fitted on training rows only.

**Chronological evaluation (primary).** A plain 60/20/20 cut by row order would leave validation with 2,007 empty readings, 19 three-person readings and no one- or two-person readings. So the boundaries sit at an occupancy change and at the session break:

| Partition | Period | Rows | 0 | 1 | 2 | 3 people |
|---|---|---|---|---|---|---|
| Train | 22 Dec 10:49:41 – 23 Dec 13:59:58 | 3,086 | 2,007 | 321 | 395 | 363 |
| *(gap, dropped)* | 10 minutes before 23 Dec 14:10 | 18 | | | | |
| Validation | 23 Dec 14:10:11 – 26 Dec 09:10:01 | 4,980 | 4,470 | 138 | 242 | 130 |
| Test | 10 Jan 15:25:48 – 11 Jan 09:00:09 | 2,045 | 1,751 | **0** | 93 | 201 |

Every training timestamp precedes every validation timestamp, which precedes every test timestamp. No row appears in two partitions (both checked by tests). Model settings were chosen on validation. The chosen models were then refit on train + validation and scored on the test session.

**The test session has no one-person readings.** Two macro F1 versions are reported:
- **Observed-class macro F1:** the average over the classes present in the partition (0, 2, 3 for the test session).
- **Fixed-four-class macro F1:** the average over classes 0–3. The absent class counts as F1 = 0, which penalises a class that cannot be evaluated.

Neither number measures one-person performance on the test session.

**Random evaluation (comparison).** Stratified 60/20/20 random split, seed 42, same model settings.

**Models.** Majority-class baseline, Logistic Regression, Decision Tree, Random Forest and Gradient Boosting (scikit-learn), each tuned over a small grid on validation macro F1 (`results/model_search.csv`).

**Sensor minimisation.** All 31 non-empty combinations of the five modalities were trained with the validation-selected model (Logistic Regression, C = 1) and scored on validation. The best combination for each count was chosen on validation; only those were scored on test. Criterion: within an **absolute** 0.03 macro F1 of the five-modality model.

**Metrics.** Accuracy, balanced accuracy, macro precision/recall/F1 (observed and fixed four-class), weighted F1, mean absolute error in people, within-one-person accuracy, per-class support, confusion matrix, and empty-vs-occupied rates.

## 6. Model comparison results

All numbers are generated by `run_all.py` from the CSVs in `results/` (single source: `results/key_numbers.json`).

<!-- BEGIN GENERATED RESULTS (run_all.py) -->

**Table 1. Chronological evaluation (primary).** Trained on train, scored on validation; then refit on train + validation and scored once on the January test session.

| Model | Val. accuracy | Val. macro F1 | Test accuracy | Test macro F1 (observed: 0, 2, 3) | Test macro F1 (fixed 4 classes) | Test balanced acc. | Test MAE (people) | Test within-one acc. |
|---|---|---|---|---|---|---|---|---|
| Baseline | 0.898 | 0.237 | 0.856 | 0.308 | 0.231 | 0.333 | 0.386 | 0.856 |
| Logistic Regression | 0.996 | 0.973 | 0.883 | 0.551 | 0.414 | 0.502 | 0.297 | 0.910 |
| Decision Tree | 0.993 | 0.945 | 0.883 | 0.548 | 0.411 | 0.496 | 0.297 | 0.910 |
| Random Forest | 0.971 | 0.883 | 0.878 | 0.508 | 0.381 | 0.462 | 0.302 | 0.910 |
| Gradient Boosting | 0.976 | 0.829 | 0.864 | 0.354 | 0.265 | 0.358 | 0.317 | 0.909 |

**Table 2. Stratified random split (comparison, seed 42, 60/20/20).**

| Model | Accuracy | Macro F1 (observed: 0-3) | Macro F1 (fixed 4) | Balanced acc. | MAE (people) |
|---|---|---|---|---|---|
| Baseline | 0.812 | 0.224 | 0.224 | 0.250 | 0.398 |
| Logistic Regression | 0.995 | 0.982 | 0.982 | 0.980 | 0.007 |
| Decision Tree | 0.996 | 0.984 | 0.984 | 0.981 | 0.005 |
| Random Forest | 0.997 | 0.990 | 0.990 | 0.989 | 0.004 |
| Gradient Boosting | 0.996 | 0.986 | 0.986 | 0.985 | 0.005 |

**Table 3. Sensitivity check: observed-class macro F1 under different evaluation designs.**

| Model | Random split, all data | Random split, December only | December chronological (validation) | January chronological test |
|---|---|---|---|---|
| Baseline | 0.224 | 0.223 | 0.237 | 0.308 |
| Logistic Regression | 0.982 | 0.983 | 0.973 | 0.551 |
| Decision Tree | 0.984 | 0.975 | 0.945 | 0.548 |
| Random Forest | 0.990 | 0.995 | 0.883 | 0.508 |
| Gradient Boosting | 0.986 | 0.984 | 0.829 | 0.354 |

**Table 4. Sensor minimisation (Logistic Regression).**

| Modalities | Best combination (chosen on validation) | Columns | Val. macro F1 | Diff. vs all five (points) | Within 0.03? | Test macro F1 (observed) |
|---|---|---|---|---|---|---|
| 1 | Light | 4 | 0.999 | 2.639 | True | 0.548 |
| 2 | Light + CO2 | 6 | 0.999 | 2.639 | True | 0.548 |
| 3 | Light + CO2 + Motion | 8 | 0.999 | 2.639 | True | 0.548 |
| 4 | Temperature + Light + Sound + Motion | 14 | 0.999 | 2.584 | True | 0.538 |
| 5 | Temperature + Light + Sound + CO2 + Motion | 16 | 0.973 | 0.000 | True | 0.551 |

**Table 5. Privacy-oriented configurations.**

| Configuration | Val. macro F1 | Test macro F1 (observed) | Test accuracy | Test false-empty rate |
|---|---|---|---|---|
| A: All five modalities | 0.973 | 0.551 | 0.883 | 0.626 |
| B: No motion | 0.962 | 0.569 | 0.886 | 0.626 |
| C: No motion, no sound | 0.955 | 0.584 | 0.888 | 0.626 |

<!-- END GENERATED RESULTS -->

![Model comparison](results/figures/fig09_model_comparison.png)

## 7. Sensor-minimisation results

16 of 31 combinations met the 0.03 criterion on validation. The smallest is **light alone** (4 light columns): 0.999 on validation vs 0.973 for all five. Removing light from the full set dropped validation macro F1 to 0.503. On the January test session every selected configuration scored about 0.54–0.55. Fewer sensors cost almost nothing, but none of them handled the January session well.

![Sensor trade-off](results/figures/fig12_sensor_tradeoff.png)

Grouped permutation importance (drop in validation macro F1 when a modality is shuffled): light 0.703, CO₂ 0.225, temperature 0.108, sound 0.009, motion −0.007. Correlated sensors share information, so importance is not proof of cause.

Privacy-oriented configurations (test, observed-class macro F1): all five 0.551 · no motion 0.569 · no motion and no sound 0.584. Removing sensors reduces the kinds of data collected. This project does **not** establish privacy or anonymity guarantees, energy savings or cost savings.

**Post-hoc check (exploratory, not used for any selection):** after all choices were fixed, all 31 combinations were also scored on the test session (`results/posthoc_sensor_combinations_test.csv`). The best of them, Sound + Motion at 0.629, is not a validated result. Looking at the test set this way means it is no longer a completely untouched evaluation set for future model changes.

## 8. Random vs chronological evaluation

The random split is not "wrong" in general, but it is optimistic for this dataset, for several overlapping reasons:
1. **Temporal dependence:** readings 30 s apart are nearly identical, so random test rows have near-twins in training. Within December alone, a random split gives Logistic Regression 0.983, against 0.973 for the December chronological check. For Random Forest it is 0.995 vs 0.883 (Table 3).
2. **Different training data:** the random training set contains 1,640 January readings, including 151 of the 186 low-light occupied readings, so the random model has already seen the condition that breaks the chronological model.
3. **Different class coverage:** the random test covers classes 0–3; the January test covers 0, 2 and 3.
4. **Changed conditions:** the January session differs from December (lighting while occupied).

Training-set sizes are comparable (8,103 random vs 8,066 chronological), but the two evaluations are not perfectly controlled, so the gap should not be attributed to leakage alone.

![Random vs chronological](results/figures/fig15_random_vs_chronological.png)

## 9. Error analysis: the low-light failure

**What was predicted vs what happened (Logistic Regression, January test).** All 1,751 empty readings were classified correctly (false-occupied rate 0.0%). 62.6% of occupied readings were predicted as empty (false-empty rate). 184 of 201 three-person readings (91.5%) were predicted as 0, and 53 of 93 two-person readings were predicted as 3. Mean absolute error: 0.297 people. Within-one-person accuracy: 0.910.

**Measured conditions.** "Low light" means the **brightest** of the four light channels reads under 100 lux. All 184 three-person→empty errors are low-light readings between 10 Jan 15:25:48 and 17:00:15. During that period CO₂ rose from 370 to 760 ppm and 76.6% of readings had motion. Mean values (`results/low_light_condition_profile.csv`):

| Group | Rows | Light, max (lux) | CO₂ (ppm) | Motion share | Predicted empty |
|---|---|---|---|---|---|
| Test, occupied, low light | 184 | 35.2 | 532 | 0.77 | 100% |
| Test, occupied, well lit | 110 | 230.0 | 820 | 0.85 | 0% |
| December train+val, occupied | 1,589 | 194.7 | 718 | 0.59 | — |
| December train+val, empty | 6,477 | 16.3 | 408 | 0.00 | — |

**Interpretation (plausible, not proven).** In December, occupied readings were almost always bright (only 2 of 1,589 were under 100 lux), so light separated "empty" from "occupied" almost perfectly. In January the room was occupied at low light, and the model followed light instead of the rising CO₂ and the motion readings. This is a **spurious correlation** exposed by a **distribution shift**. The dataset does not record why the light was low (lamps off, daylight, sensor placement), so the cause of the low light is unknown. Establishing it would need more occupied low-light recordings, notes on lamp use, and models retrained with such data.

![Failure comparison](results/figures/fig20_failure_comparison.png)
![Low-light evidence](results/figures/fig21_low_light_evidence.png)
![Actual vs predicted](results/figures/fig16_actual_vs_predicted.png)

Identifying empty rooms correctly does **not** make the model reliable for room availability: a system that calls occupied rooms empty would send people to rooms that are in use.

## 10. Limitations

The dataset was collected inside only one room, and the maximum occupancy was three people. People were also present on only three of the seven recording dates. These restrictions make it hard to know if the same models would apply in a larger classroom or different building. The January test contains no one-person observations. Test-set inspection after model selection limits future independent evaluation; energy savings, privacy guarantees and deployment performance were not measured.

## 11. Repository structure

```
run_all.py               single entry point (--quick for a reduced run)
config.py                paths, seed 42, sensor groups, split boundaries
data/                    download_data.py, raw/Occupancy_Estimation.csv, README, DATA_LICENSE
src/
  data_loader.py         load + validate columns and labels
  preprocessing.py       timestamps, sorting, sessions, model inputs
  splitting.py           chronological, random and December-only random splits
  exploratory_analysis.py summary numbers, figures 1-7
  train_models.py        models, validation grid search, refitting
  evaluate_models.py     all metrics, observed vs fixed-four-class macro F1
  sensor_experiments.py  31 combinations, selection, ablation, privacy configs, post-hoc check
  interpretability.py    permutation importance (columns and groups), tree rules
  error_analysis.py      error checks, low-light diagnosis, failure examples
  result_figures.py      figures 8-21
  visualizations.py      shared chart style
  utilities.py           JSON, markdown and metadata helpers
results/                 CSV/JSON results, key_numbers.json, tables.md, RESULTS_SUMMARY.md, figures/
models/                  saved models (joblib, scikit-learn 1.9.1)
tests/                   pytest suite
demo/                    Streamlit dashboard + command-line demo
slides/                  presentation (.pptx + .pdf) and its generator
docs/                    report reference, study guides, cheat sheet, verification report, rubric matrix, student actions
ai_log/                  prompts and a record of the AI agent's work
RoomSense_AI_Report.pdf  four-page research report
report.md                link to the report
```

## 12. How to run

| Command | What it does | Measured time* |
|---|---|---|
| `python run_all.py` | full pipeline → `results/`, `models/`; also refreshes the tables in this README | 33 s |
| `python run_all.py --quick` | smaller grids → `results_quick/`, `models_quick/`; never touches the full results; numbers are **not** the reported ones | 19 s |
| `python -m pytest -q` | 36 automated tests (data, splits, leakage checks, metrics, reproducibility, consistency) | 4 s |
| `python data/download_data.py --force` | re-downloads the CSV from UCI and checks the SHA-256 (needs internet) | — |
| `pip install -r requirements-demo.txt` then `streamlit run demo/app.py` | optional dashboard (historical data only) | — |
| `python demo/cli_demo.py` | dashboard fallback in the terminal | — |

*Measured on a 2-CPU Linux machine; see `docs/VERIFICATION_REPORT.md`.

All randomness uses seed 42 and tree models use `n_jobs=1`. Every path is relative to the repository root. Runtimes and binary files (models, PNGs) can differ between machines; the metrics and `predictions.csv` should match to rounding.

## 13. References

1. Singh, A. & Chaudhari, S. (2018). Room Occupancy Estimation [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5P605
2. Singh, A. P., Jain, V., Chaudhari, S., Kraemer, F. A., Werner, S., & Garg, V. (2018). Machine Learning-Based Occupancy Estimation Using Multivariate Sensor Nodes. 2018 IEEE Globecom Workshops.
3. Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825-2830.

## 14. AI-agent acknowledgment

The code, tests, figures, dashboard, slide draft and documentation drafts were produced with Claude (Anthropic) acting as a coding agent, from specifications written with ChatGPT. Exact prompts and a record of what was generated, verified and corrected are in [`ai_log/`](ai_log/). The student provided revision requests and a report draft. Personal testing and manual review are recorded separately in the AI-agent log and are not claimed unless completed.

Code: MIT License (`LICENSE`). Data: CC BY 4.0 (`data/DATA_LICENSE.md`).
