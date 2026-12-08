"""Sensor-minimisation and privacy-oriented experiments.

All 31 non-empty combinations of the five modalities are trained with the
same model and settings (the primary model chosen on validation data) and
scored on the validation partition. The best combination for each modality
count is chosen on validation only. Only after every choice is fixed are the
chosen configurations refitted on train + validation and scored once on test.
"""
import itertools
import time

import pandas as pd

import config
from src.evaluate_models import multiclass_metrics
from src.preprocessing import X_y, features_for
from src.train_models import build, refit


def all_combinations():
    combos = []
    for k in range(1, len(config.GROUP_ORDER) + 1):
        combos.extend(itertools.combinations(config.GROUP_ORDER, k))
    return combos


def label(groups):
    return " + ".join(groups)


def run_combinations(df, split, model_name, params):
    rows = []
    tr, va = df.loc[split["train"]], df.loc[split["val"]]
    for groups in all_combinations():
        feats = features_for(groups)
        Xtr, ytr = X_y(tr, feats)
        Xva, yva = X_y(va, feats)
        model = build(model_name, params)
        t0 = time.perf_counter()
        model.fit(Xtr, ytr)
        secs = time.perf_counter() - t0
        m = multiclass_metrics(yva, model.predict(Xva))
        rows.append({
            "modalities": label(groups),
            "n_modalities": len(groups),
            "n_features": len(feats),
            "val_accuracy": m["accuracy"],
            "val_macro_f1": m["macro_f1"],
            "val_mae_people": m["mae_people"],
            "train_seconds": secs,
            **{f"uses_{g}": g in groups for g in config.GROUP_ORDER},
        })
    res = pd.DataFrame(rows)
    full = res.loc[res["n_modalities"] == 5, "val_macro_f1"].iloc[0]
    res["diff_from_full_pp"] = (res["val_macro_f1"] - full) * 100
    res["meets_3pp_criterion"] = res["val_macro_f1"] >= full - config.REDUCTION_TOLERANCE
    return res, full


def select_per_count(res):
    """Best validation macro F1 per modality count; ties -> fewer features, then listing order."""
    r = res.reset_index().assign(score=lambda d: d["val_macro_f1"].round(6))
    r = r.sort_values(["n_modalities", "score", "n_features", "index"], ascending=[True, False, True, True], kind="stable")
    return r.groupby("n_modalities", sort=True).head(1).drop(columns=["score", "index"]).reset_index(drop=True)


def smallest_meeting_criterion(res):
    ok = res[res["meets_3pp_criterion"] & (res["n_modalities"] < 5)]
    if ok.empty:
        return None
    k = ok["n_modalities"].min()
    return select_per_count(res[res["n_modalities"] == k]).iloc[0]


def ablation(res):
    """Remove one modality from the full set (reuses the 4-modality rows)."""
    full = res[res["n_modalities"] == 5].iloc[0]
    out = []
    for g in config.GROUP_ORDER:
        row = res[(res["n_modalities"] == 4) & (~res[f"uses_{g}"])].iloc[0]
        out.append({"removed": g, "remaining": row["modalities"], "val_macro_f1": row["val_macro_f1"],
                    "change_pp": (row["val_macro_f1"] - full["val_macro_f1"]) * 100})
    return pd.DataFrame(out)


def posthoc_test_all(df, split, model_name, params, trval_idx):
    """POST-HOC DIAGNOSTIC ONLY: test macro F1 of all 31 combinations.

    Run after every selection was fixed, to see whether any modality mix would
    have survived the change in the test session. Nothing here feeds back into
    a selection, and the best row here must not be reported as a chosen model.
    """
    rows = []
    trval, te = df.loc[trval_idx], df.loc[split["test"]]
    for groups in all_combinations():
        feats = features_for(groups)
        model = refit(model_name, params, *X_y(trval, feats))
        Xte, yte = X_y(te, feats)
        m = multiclass_metrics(yte, model.predict(Xte))
        rows.append({"modalities": label(groups), "n_modalities": len(groups),
                     "uses_Light": "Light" in groups, "posthoc_test_macro_f1": m["macro_f1"],
                     "posthoc_test_accuracy": m["accuracy"], "posthoc_test_false_empty_rate": m["false_empty_rate"]})
    return pd.DataFrame(rows)


def test_configs(df, split, model_name, params, configs: dict, trval_idx):
    """Refit each named configuration on train+val and score once on test."""
    rows, models = [], {}
    trval, te = df.loc[trval_idx], df.loc[split["test"]]
    for name, groups in configs.items():
        feats = features_for(groups)
        model = refit(model_name, params, *X_y(trval, feats))
        Xte, yte = X_y(te, feats)
        m = multiclass_metrics(yte, model.predict(Xte))
        rows.append({"configuration": name, "modalities": label([g for g in config.GROUP_ORDER if g in groups]),
                     "n_modalities": len(groups), "n_features": len(feats),
                     **{f"test_{k}": v for k, v in m.items() if k in
                        ("accuracy", "macro_f1", "balanced_accuracy", "mae_people", "within_one_accuracy",
                         "empty_vs_occupied_accuracy", "false_empty_rate", "false_occupied_rate")}})
        models[name] = (model, feats)
    return pd.DataFrame(rows), models
