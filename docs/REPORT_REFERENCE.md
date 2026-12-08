# Report reference packet — verified facts for each section of `report.md`

The report must be **your own writing**, maximum **four pages**. This packet lists the evidence for each section. Every number comes from `results/key_numbers.json` and the CSVs in `results/` (full run, seed 42). If you re-run and a number differs, the files win.

Suggested length: about 450–550 words per page plus one figure per page, at 11 pt.

---

## Page 1 — Introduction and dataset

**Evidence to use**
- Research questions: (1) Can ML estimate room occupancy without cameras, and how few sensor types are needed? (2) How reliable are predictions when conditions change between training and later testing?
- Dataset: UCI Room Occupancy Estimation (id 864), Singh & Chaudhari (2018), CC BY 4.0, DOI 10.24432/C5P605.
- 10,129 readings, median 31 s apart, 22 Dec 2017 – 11 Jan 2018, 7 calendar dates, 3 recording sessions, one room.
- People present on **3 dates** (22 Dec, 23 Dec, 10 Jan).
- 16 sensor columns in 5 modalities: temperature (4), light (4), sound level (4), CO₂ + CO₂ slope (2), PIR motion (2).
- Classes: 0 people 8,228 (81.2%), 1 person 459 (4.5%), 2 people 748 (7.4%), 3 people 694 (6.9%).
- Hypotheses (from the original plan): H1 tree models beat Logistic Regression; H2 light and CO₂ are informative; H3 2–3 modalities come close to all five; H4 a random split looks better than a chronological one.
- Potential uses (not measured): study-room availability, smart classrooms, building heating/cooling/lighting.

**Figure:** `results/figures/fig01_occupancy_distribution.png`

**Questions to answer in your own words:** Why did you choose this topic? What did you expect the model to learn?

## Page 2 — Methodology

**Evidence to use**
- Preprocessing: timestamp parsed and sorted; no missing values; no exact duplicates; 1,301 repeated sensor readings kept; timestamps never used as inputs; scaling inside a pipeline fitted on training rows only.
- Why not 60/20/20 by row order: validation would hold 2,007 empty + 19 three-person readings only.
- Split: train 22 Dec 10:49:41 – 23 Dec 13:59:58 (3,086 rows; 2,007/321/395/363), 10-minute gap (18 rows dropped), validation 23 Dec 14:10:11 – 26 Dec 09:10:01 (4,980; 4,470/138/242/130), test 10 Jan 15:25:48 – 11 Jan 09:00:09 (2,045; 1,751/**0**/93/201).
- Random comparison: stratified 60/20/20, seed 42. Sensitivity: random 80/20 inside December only.
- Models: majority baseline, Logistic Regression, Decision Tree, Random Forest, Gradient Boosting; small grids chosen on validation macro F1; refit on train + validation; test scored once (plus a labelled post-hoc check, see page 3).
- Sensor experiment: 31 combinations with Logistic Regression (C = 1); best per count chosen on validation; criterion = within an absolute 0.03 macro F1 of all five.
- Metrics: observed-class macro F1 (classes present: 0, 2, 3 in test) and fixed-four-class macro F1 (absent class counted as 0); accuracy, balanced accuracy, MAE in people, within-one accuracy, false-empty and false-occupied rates.

**Figure:** `results/figures/fig08_chronological_split.png`

## Page 3 — Results

| Model | Val. macro F1 | Test macro F1 (observed) | Test macro F1 (fixed 4) | Test accuracy | Random-split macro F1 |
|---|---|---|---|---|---|
| Baseline | 0.237 | 0.308 | 0.231 | 0.856 | 0.224 |
| Logistic Regression | 0.973 | 0.551 | 0.414 | 0.883 | 0.982 |
| Decision Tree | 0.945 | 0.548 | 0.411 | 0.883 | 0.984 |
| Random Forest | 0.883 | 0.508 | 0.381 | 0.878 | 0.990 |
| Gradient Boosting | 0.829 | 0.354 | 0.265 | 0.864 | 0.986 |

- Sensor minimisation (validation → test, observed macro F1): Light 0.999 → 0.548 · Light + CO₂ 0.999 → 0.548 · Light + CO₂ + Motion 0.999 → 0.548 · Temperature + Light + Sound + Motion 0.999 → 0.538 · all five 0.973 → 0.551. 16 of 31 met the criterion. Without light: validation 0.503.
- Group importance: light 0.703, CO₂ 0.225, temperature 0.108, sound 0.009, motion −0.007.
- Privacy configurations (test): 0.551 / 0.569 / 0.584.
- Sensitivity (Logistic Regression): random all data 0.982 · random December only 0.983 · December chronological (validation) 0.973 · January test 0.551. Random Forest: 0.990 / 0.995 / 0.883 / 0.508.
- The random training set contains 1,640 January readings, including 151 of the 186 low-light occupied readings.
- Confusion (LR, test): empty 1,751/1,751 correct; 2 people: 40 correct, 53 → 3; 3 people: 15 correct, 2 → 2, **184 → 0**.
- Post-hoc (exploratory, not selected): best test score among all 31 = Sound + Motion 0.629.

**Figures:** `fig12_sensor_tradeoff.png` (main), `fig15_random_vs_chronological.png`, `fig10_confusion_matrix.png` or `fig20_failure_comparison.png`

## Page 4 — Discussion and reflection

**Hypothesis check (verify you agree):**
- H1 **not supported**: Logistic Regression was best on validation (0.973) and on test (0.551).
- H2 supported on validation: light and CO₂ top the importance list. But light's usefulness depended on a December pattern.
- H3 met on validation (light alone ≥ all five − 0.03), but not a trustworthy general conclusion: all selected configurations fell to about 0.54–0.55 on test.
- H4 supported, with nuance: random 0.982 vs January 0.551 for LR. Within December the random-split advantage is small for LR (0.983 vs 0.973) and larger for Random Forest (0.995 vs 0.883). Much of the full gap reflects changed conditions plus January data inside the random training set.

**Low-light failure facts:** 184/201 three-person readings (91.5%) predicted empty; all in 10 Jan 15:25:48–17:00:15; brightest light channel under 100 lux (mean 35 lux); CO₂ 370 → 760 ppm; motion in 76.6%. December occupied readings that dark: 2 of 1,589. Empty rooms: 0% false-occupied, but 62.6% of occupied readings were called empty, so the model is not usable for room availability as is.

**Observed vs interpreted:** the numbers above are observed. "The model relied on light" is a plausible interpretation supported by the importance results and the December/January contrast. *Why* the light was low is not recorded in the dataset.

**Limitations:** one room; 0–3 people; people present on only 3 dates; no one-person test readings; light tied to occupancy in December; fixed sensors; test set inspected post hoc; no energy, privacy or deployment measurement.

**Possible improvements:** record occupied low-light periods and more rooms; add trend features (e.g. CO₂ change over 10 minutes); evaluate by session (leave-one-session-out); report uncertainty (bootstrap intervals).

### Reflection questions — answer honestly in your own words
1. Why did you choose this topic?
2. What did you expect the model to learn?
3. Which result surprised you most?
4. What did you learn about random vs chronological testing?
5. Why was light so informative in December?
6. Why do you think the model failed in the later session?
7. What would you change about the dataset?
8. Which parts of the implementation did the AI generate? (see `ai_log/`)
9. Which outputs did you personally inspect?
10. What did you personally test or correct?
11. What did you learn about relying on AI-generated code?
