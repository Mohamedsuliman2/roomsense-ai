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