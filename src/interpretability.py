"""Permutation importance (per feature and per sensor group) on validation data.

Correlated sensors share information: shuffling one temperature column barely
hurts if the other three still carry the same signal. Group importance
shuffles all columns of a modality together (same row permutation) to measure
what is lost when that whole modality is scrambled.
"""
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score
from sklearn.tree import export_text

import config

N_REPEATS = 10


def _macro_f1(y, p):
    return f1_score(y, p, labels=sorted(np.unique(y)), average="macro", zero_division=0)


def feature_importance(model, X_val, y_val, n_repeats=N_REPEATS):
    r = permutation_importance(model, X_val, y_val, scoring="f1_macro", n_repeats=n_repeats,
                               random_state=config.SEED, n_jobs=1)
    df = pd.DataFrame({"feature": X_val.columns, "importance_mean": r.importances_mean,
                       "importance_std": r.importances_std})
    df["group"] = df["feature"].map({c: g for g, cols in config.SENSOR_GROUPS.items() for c in cols})
    return df.sort_values("importance_mean", ascending=False).reset_index(drop=True)


def group_importance(model, X_val, y_val, n_repeats=N_REPEATS):
    rng = np.random.default_rng(config.SEED)
    base = _macro_f1(y_val, model.predict(X_val))
    rows = []
    for g in config.GROUP_ORDER:
        cols = config.SENSOR_GROUPS[g]
        drops = []
        for _ in range(n_repeats):
            Xp = X_val.copy()
            perm = rng.permutation(len(Xp))
            Xp[cols] = Xp[cols].to_numpy()[perm]
            drops.append(base - _macro_f1(y_val, model.predict(Xp)))
        rows.append({"group": g, "drop_in_macro_f1_mean": float(np.mean(drops)),
                     "drop_in_macro_f1_std": float(np.std(drops)), "baseline_val_macro_f1": base})
    return pd.DataFrame(rows).sort_values("drop_in_macro_f1_mean", ascending=False).reset_index(drop=True)


def tree_rules(tree, feature_names, max_depth=3):
    return export_text(tree, feature_names=list(feature_names), max_depth=max_depth, decimals=2)
