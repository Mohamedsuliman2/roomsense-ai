"""Metrics.

Classes missing from an evaluation partition
--------------------------------------------
The chronological test session has no 1-person observations, so two macro F1
versions are reported:

* macro_f1 ("observed-class macro F1"): average over the classes that occur
  in the partition being scored. Same for balanced accuracy and macro
  precision/recall. Wrong predictions of an absent class still count: they
  lower the recall of the true class.
* macro_f1_fixed4 ("fixed-four-class macro F1"): average over all four
  classes 0-3. A class with no true observations gets F1 = 0 here, so this
  version is pulled down by a class that cannot be evaluated in that session.

Neither number says anything about 1-person performance on the test session,
because there are no 1-person readings to evaluate. The per-class table lists
all four classes with their support.
"""
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_recall_fscore_support,
    precision_score,
    recall_score,
)

import config


def multiclass_metrics(y_true, y_pred) -> dict:
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    present = sorted(np.unique(y_true).tolist())
    p, r, f, _ = precision_recall_fscore_support(y_true, y_pred, labels=present, zero_division=0)
    err = np.abs(y_true - y_pred)

    true_occ = y_true > 0
    pred_occ = y_pred > 0
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "balanced_accuracy": float(np.mean(r)),
        "macro_precision": float(np.mean(p)),
        "macro_recall": float(np.mean(r)),
        "macro_f1": float(np.mean(f)),
        "macro_f1_fixed4": f1_score(y_true, y_pred, labels=config.CLASSES, average="macro", zero_division=0),
        "weighted_f1": f1_score(y_true, y_pred, labels=present, average="weighted", zero_division=0),
        "mae_people": float(err.mean()),
        "within_one_accuracy": float((err <= 1).mean()),
        "empty_vs_occupied_accuracy": accuracy_score(true_occ, pred_occ),
        "occupied_precision": precision_score(true_occ, pred_occ, zero_division=0),
        "occupied_recall": recall_score(true_occ, pred_occ, zero_division=0),
        "occupied_f1": f1_score(true_occ, pred_occ, zero_division=0),
        "false_empty_rate": float((~pred_occ[true_occ]).mean()) if true_occ.any() else np.nan,
        "false_occupied_rate": float(pred_occ[~true_occ].mean()) if (~true_occ).any() else np.nan,
        "three_pred_empty_rate": float((y_pred[y_true == 3] == 0).mean()) if (y_true == 3).any() else np.nan,
        "classes_present": ",".join(map(str, present)),
        "n_pred_absent_class": int((~np.isin(y_pred, present)).sum()),
        "n": int(len(y_true)),
        **{f"support_{c}": int((y_true == c).sum()) for c in config.CLASSES},
    }


def per_class_table(y_true, y_pred) -> pd.DataFrame:
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=config.CLASSES, zero_division=0)
    n_pred = [int((np.asarray(y_pred) == c).sum()) for c in config.CLASSES]
    df = pd.DataFrame({"class": config.CLASSES, "precision": p, "recall": r, "f1": f,
                       "support": s, "n_predicted": n_pred})
    # A class with zero support has no defined recall/F1; show that honestly.
    df.loc[df["support"] == 0, ["recall", "f1"]] = np.nan
    return df


def confusion(y_true, y_pred) -> np.ndarray:
    return confusion_matrix(y_true, y_pred, labels=config.CLASSES)


MAIN_COLUMNS = ["accuracy", "macro_f1", "macro_f1_fixed4", "balanced_accuracy", "mae_people", "within_one_accuracy"]
