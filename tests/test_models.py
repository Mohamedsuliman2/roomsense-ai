import numpy as np

import config
from src.evaluate_models import multiclass_metrics
from src.preprocessing import X_y
from src.sensor_experiments import all_combinations
from src.train_models import MODEL_ORDER, build

REQUIRED = {"accuracy", "balanced_accuracy", "macro_precision", "macro_recall", "macro_f1", "weighted_f1",
            "mae_people", "within_one_accuracy", "empty_vs_occupied_accuracy", "occupied_precision",
            "occupied_recall", "occupied_f1", "false_empty_rate", "false_occupied_rate"}


def test_every_model_predicts_valid_labels(df, chrono):
    X, y = X_y(df)
    params = {"Random Forest": {"n_estimators": 10}, "Gradient Boosting": {"n_estimators": 10}}
    for name in MODEL_ORDER:
        m = build(name, params.get(name, {})).fit(X.loc[chrono["train"]], y[chrono["train"]])
        assert set(np.unique(m.predict(X.loc[chrono["val"]]))) <= set(config.CLASSES)


def test_metrics_complete_and_correct():
    y = np.array([0, 0, 1, 2, 3, 3])
    p = np.array([0, 1, 1, 2, 2, 0])
    m = multiclass_metrics(y, p)
    assert REQUIRED <= set(m)
    assert m["accuracy"] == 3 / 6
    assert np.isclose(m["mae_people"], (0 + 1 + 0 + 0 + 1 + 3) / 6)
    assert np.isclose(m["within_one_accuracy"], 5 / 6)
    assert np.isclose(m["false_empty_rate"], 1 / 4)     # one 3 predicted as 0
    assert np.isclose(m["false_occupied_rate"], 1 / 2)  # one 0 predicted as 1


def test_absent_class_handling():
    y = np.array([0, 0, 2, 3])
    p = np.array([0, 1, 2, 3])
    m = multiclass_metrics(y, p)
    assert m["classes_present"] == "0,2,3"
    assert m["n_pred_absent_class"] == 1


def test_31_combinations():
    combos = all_combinations()
    assert len(combos) == 31 and len(set(combos)) == 31
    assert sum(len(c) == 2 for c in combos) == 10
