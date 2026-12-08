"""Model definitions, a small validation-based hyperparameter search, and refitting.

Selection rule (deterministic): highest validation macro F1, compared after
rounding to 6 decimals. Ties go to the candidate listed first. Grids are
ordered from simpler to more complex, so ties favour simpler settings.
"""
import itertools
import time

from sklearn.base import clone
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

import config
from src.evaluate_models import multiclass_metrics

MODEL_ORDER = ["Baseline", "Logistic Regression", "Decision Tree", "Random Forest", "Gradient Boosting"]


def build(name: str, params: dict):
    s = config.SEED
    if name == "Baseline":
        return DummyClassifier(strategy="most_frequent")
    if name == "Logistic Regression":
        # Scaling lives inside the pipeline, so it is fitted on training rows only.
        return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, random_state=s, **params))
    if name == "Decision Tree":
        return DecisionTreeClassifier(random_state=s, **params)
    if name == "Random Forest":
        return RandomForestClassifier(random_state=s, n_jobs=1, **params)
    if name == "Gradient Boosting":
        return GradientBoostingClassifier(random_state=s, **params)
    raise KeyError(name)


def grids(quick: bool):
    if quick:
        g = {
            "Baseline": {},
            "Logistic Regression": {"C": [1.0]},
            "Decision Tree": {"max_depth": [5], "min_samples_leaf": [10]},
            "Random Forest": {"n_estimators": [30], "max_depth": [10], "min_samples_leaf": [1]},
            "Gradient Boosting": {"n_estimators": [30], "learning_rate": [0.1], "max_depth": [3]},
        }
    else:
        g = {
            "Baseline": {},
            "Logistic Regression": {"C": [0.01, 0.1, 1.0, 10.0]},
            "Decision Tree": {"max_depth": [3, 5, 8, 12], "min_samples_leaf": [10, 1]},
            "Random Forest": {"n_estimators": [100], "max_depth": [10, None], "min_samples_leaf": [5, 1]},
            "Gradient Boosting": {"n_estimators": [100], "learning_rate": [0.05, 0.1], "max_depth": [2, 3]},
        }
    return g


def expand(grid: dict):
    if not grid:
        return [{}]
    keys = list(grid)
    return [dict(zip(keys, vals)) for vals in itertools.product(*(grid[k] for k in keys))]


def fit_score(name, params, X_tr, y_tr, X_ev, y_ev):
    model = build(name, params)
    t0 = time.perf_counter()
    model.fit(X_tr, y_tr)
    seconds = time.perf_counter() - t0
    pred = model.predict(X_ev)
    return model, pred, multiclass_metrics(y_ev, pred), seconds


def search(X_tr, y_tr, X_val, y_val, quick=False):
    """Return (search_log rows, {model: best params}). Uses train and validation only."""
    log, best = [], {}
    for name in MODEL_ORDER:
        best_score, best_params = None, None
        for params in expand(grids(quick)[name]):
            _, _, m, secs = fit_score(name, params, X_tr, y_tr, X_val, y_val)
            score = round(m[config.PRIMARY_METRIC], 6)
            log.append({"model": name, "params": str(params), "val_macro_f1": m["macro_f1"],
                        "val_accuracy": m["accuracy"], "fit_seconds": secs})
            if best_score is None or score > best_score:
                best_score, best_params = score, params
        best[name] = best_params
    return log, best


def pick_primary(val_scores: dict) -> str:
    """Best learner (baseline excluded) by validation macro F1; ties -> earlier in MODEL_ORDER."""
    cands = [m for m in MODEL_ORDER if m != "Baseline"]
    return max(cands, key=lambda m: (round(val_scores[m], 6), -cands.index(m)))


def refit(name, params, X, y):
    return clone(build(name, params)).fit(X, y)
