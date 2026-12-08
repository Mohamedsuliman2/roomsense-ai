"""Checks that saved results exist and can be reproduced. Run `python run_all.py` first."""
import ast

import numpy as np
import pandas as pd
import pytest

import config
from src.evaluate_models import multiclass_metrics
from src.preprocessing import X_y
from src.train_models import build, refit

RESULTS = config.ROOT / "results"
FIGURES = [
    "fig01_occupancy_distribution", "fig02_temperature_by_occupancy", "fig03_co2_by_occupancy",
    "fig04_light_by_occupancy", "fig05_sensor_correlation", "fig06_occupancy_time_series", "fig07_sensor_profiles",
    "fig08_chronological_split", "fig09_model_comparison", "fig10_confusion_matrix",
    "fig11_sensor_group_importance", "fig12_sensor_tradeoff", "fig13_single_sensor_performance",
    "fig14_privacy_configurations", "fig15_random_vs_chronological", "fig16_actual_vs_predicted",
    "fig17_decision_tree", "fig18_feature_importance", "fig19_posthoc_combinations_test",
    "fig20_failure_comparison", "fig21_low_light_evidence",
]
TABLES = ["metrics_chronological.csv", "metrics_random.csv", "sensor_combinations.csv",
          "selected_sensor_results.csv", "privacy_comparison.csv", "feature_importance.csv", "predictions.csv",
          "data_summary.json", "run_metadata.json", "RESULTS_SUMMARY.md", "key_numbers.json", "tables.md",
          "failure_examples.csv", "low_light_condition_profile.csv", "random_vs_chronological.csv"]

needs_results = pytest.mark.skipif(not (RESULTS / "metrics_chronological.csv").exists(),
                                   reason="run `python run_all.py` first")


@needs_results
def test_all_outputs_saved():
    for t in TABLES:
        assert (RESULTS / t).exists(), t
    for f in FIGURES:
        assert (RESULTS / "figures" / f"{f}.png").exists(), f


@needs_results
def test_sensor_table_has_31_rows():
    assert len(pd.read_csv(RESULTS / "sensor_combinations.csv")) == 31


def test_same_fit_twice_gives_same_predictions(df, chrono):
    X, y = X_y(df)
    for name, params in [("Random Forest", {"n_estimators": 20}), ("Gradient Boosting", {"n_estimators": 20})]:
        a = build(name, params).fit(X.loc[chrono["train"]], y[chrono["train"]]).predict(X.loc[chrono["val"]])
        b = build(name, params).fit(X.loc[chrono["train"]], y[chrono["train"]]).predict(X.loc[chrono["val"]])
        assert np.array_equal(a, b)


@needs_results
def test_saved_chronological_metrics_reproduce(df, chrono):
    """Refit every model with its saved parameters and compare to the saved numbers (6 decimals)."""
    saved = pd.read_csv(RESULTS / "metrics_chronological.csv")
    X, y = X_y(df)
    trval = np.sort(np.concatenate([chrono["train"], chrono["val"]]))
    for row in saved.itertuples():
        model = refit(row.model, ast.literal_eval(row.params), X.loc[trval], y[trval])
        m = multiclass_metrics(y[chrono["test"]], model.predict(X.loc[chrono["test"]]))
        for k in ("accuracy", "macro_f1", "mae_people"):
            assert round(m[k], 6) == round(getattr(row, k), 6), (row.model, k)


@needs_results
def test_readme_contains_generated_tables():
    """README results section must be exactly the tables generated from the saved CSVs."""
    readme = (config.ROOT / "README.md").read_text(encoding="utf-8")
    tables = (RESULTS / "tables.md").read_text(encoding="utf-8")
    assert tables in readme, "README results tables are out of date; run `python run_all.py`"
