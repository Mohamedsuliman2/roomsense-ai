"""Error analysis on the chronological test predictions of the primary model.

Each check is a measurement on the data. Interpretation is left to the report.
"""
import numpy as np
import pandas as pd

import config

TRANSITION_WINDOW = 10   # readings (~5 minutes) either side of a label change
AFTER_LEAVE_MINUTES = 60


def analyse(test_df: pd.DataFrame, pred: np.ndarray) -> dict:
    d = test_df[["timestamp", "Date", config.TARGET, "S5_CO2", "S5_CO2_Slope", "S6_PIR", "S7_PIR",
                 *config.SENSOR_GROUPS["Light"], "S1_Sound"]].copy().reset_index(drop=True)
    d["pred"] = pred
    d["error"] = d["pred"] != d[config.TARGET]
    y = d[config.TARGET]

    # Distance (in readings) to the nearest change of the true label.
    change = np.flatnonzero(y.diff().fillna(0).to_numpy() != 0)
    pos = np.arange(len(d))
    if len(change):
        dist = np.min(np.abs(pos[:, None] - change[None, :]), axis=1)
    else:
        dist = np.full(len(d), np.inf)
    d["near_transition"] = dist <= TRANSITION_WINDOW

    # Empty-room readings within an hour after the last person left.
    occupied_ts = d.loc[y > 0, "timestamp"]
    last_occ = occupied_ts.max() if len(occupied_ts) else pd.NaT
    after_leave = (y == 0) & (d["timestamp"] > last_occ) & (d["timestamp"] <= last_occ + pd.Timedelta(minutes=AFTER_LEAVE_MINUTES))
    later_empty = (y == 0) & (d["timestamp"] > last_occ + pd.Timedelta(minutes=AFTER_LEAVE_MINUTES))

    occ = y > 0
    no_motion = (d["S6_PIR"] == 0) & (d["S7_PIR"] == 0)

    def rate(mask):
        return None if mask.sum() == 0 else round(float(d.loc[mask, "error"].mean()), 4)

    pair_counts = (d[d["error"]].groupby([config.TARGET, "pred"]).size()
                   .sort_values(ascending=False).head(5))
    out = {
        "n_test": int(len(d)),
        "n_errors": int(d["error"].sum()),
        "error_rate_by_true_class": {str(c): rate(y == c) for c in config.CLASSES},
        "most_common_confusions": [{"actual": int(a), "predicted": int(p), "count": int(n)}
                                   for (a, p), n in pair_counts.items()],
        "errors_off_by_more_than_one": int((np.abs(d["pred"] - y) > 1).sum()),
        "empty_predicted_occupied": int(((y == 0) & (d["pred"] > 0)).sum()),
        "occupied_predicted_empty": int(((y > 0) & (d["pred"] == 0)).sum()),
        "transition_window_readings": TRANSITION_WINDOW,
        "error_rate_near_transition": rate(d["near_transition"]),
        "error_rate_away_from_transition": rate(~d["near_transition"]),
        "share_of_errors_near_transition": round(float(d.loc[d["error"], "near_transition"].mean()), 4) if d["error"].any() else None,
        "co2_mean_first_hour_after_leaving": round(float(d.loc[after_leave, "S5_CO2"].mean()), 1) if after_leave.any() else None,
        "co2_mean_later_empty": round(float(d.loc[later_empty, "S5_CO2"].mean()), 1) if later_empty.any() else None,
        "false_occupied_rate_first_hour_after_leaving": round(float((d.loc[after_leave, "pred"] > 0).mean()), 4) if after_leave.any() else None,
        "false_occupied_rate_later_empty": round(float((d.loc[later_empty, "pred"] > 0).mean()), 4) if later_empty.any() else None,
        "share_occupied_with_no_motion": round(float(no_motion[occ].mean()), 4) if occ.any() else None,
        "error_rate_occupied_no_motion": rate(occ & no_motion),
        "error_rate_occupied_with_motion": rate(occ & ~no_motion),
        "accuracy_by_date": {k: round(float(1 - v), 4) for k, v in d.groupby("Date")["error"].mean().items()},
    }
    examples = d[d["error"]].copy()
    examples["abs_error"] = (examples["pred"] - examples[config.TARGET]).abs()
    # Representative failures: the first error of each (actual, predicted) pair, in time order.
    reps = examples.groupby([config.TARGET, "pred"], sort=True).head(1).sort_values("timestamp")
    return out, d, reps


DARK_LUX = 100
# Light summary used everywhere: the MAXIMUM of the four light channels (S1-S4_Light).
# A reading is "low-light" when that maximum is below DARK_LUX, i.e. every channel
# reads under 100 lux. This describes measured light levels only; the dataset does
# not record whether lamps were switched on or off.


def light_max(df):
    return df[config.SENSOR_GROUPS["Light"]].max(axis=1)


def lighting_shift(df, split, test_pred):
    """How often is the room occupied while all lights read low, before vs. in the test session?

    Found while inspecting test errors. It explains the errors; it was not
    used to change any model or selection.
    """
    light = light_max(df)
    dark = light < DARK_LUX
    occ = df[config.TARGET] > 0
    trval = np.concatenate([split["train"], split["val"]])
    te = split["test"]
    te_err = pd.Series(np.asarray(test_pred) != df.loc[te, config.TARGET].to_numpy(), index=te)

    def n(mask, idx):
        return int(mask.loc[idx].sum())

    dark_occ_te = te[(dark & occ).loc[te].to_numpy()]
    lit_occ_te = te[(~dark & occ).loc[te].to_numpy()]
    return {
        "dark_threshold_lux": DARK_LUX,
        "trainval_occupied": n(occ, trval),
        "trainval_occupied_and_dark": n(occ & dark, trval),
        "test_occupied": n(occ, te),
        "test_occupied_and_dark": n(occ & dark, te),
        "test_error_rate_occupied_dark": round(float(te_err.loc[dark_occ_te].mean()), 4) if len(dark_occ_te) else None,
        "test_error_rate_occupied_lit": round(float(te_err.loc[lit_occ_te].mean()), 4) if len(lit_occ_te) else None,
        "test_dark_occupied_predicted_empty": int((np.asarray(test_pred)[np.isin(te, dark_occ_te)] == 0).sum()),
        "test_dark_occupied_time_range": [str(df.loc[dark_occ_te, "timestamp"].min()),
                                          str(df.loc[dark_occ_te, "timestamp"].max())] if len(dark_occ_te) else None,
        "test_dark_occupied_co2_start_end": [int(df.loc[dark_occ_te[0], "S5_CO2"]),
                                             int(df.loc[dark_occ_te[-1], "S5_CO2"])] if len(dark_occ_te) else None,
        "test_dark_occupied_share_with_motion": round(float(((df.loc[dark_occ_te, "S6_PIR"] + df.loc[dark_occ_te, "S7_PIR"]) > 0).mean()), 4) if len(dark_occ_te) else None,
        "test_dark_occupied_true_classes": {str(k): int(v) for k, v in df.loc[dark_occ_te, config.TARGET].value_counts().sort_index().items()},
        "light_summary": "max of S1-S4_Light",
    }


def condition_profile(df, split, test_pred):
    """Mean sensor readings for occupied test readings, low-light vs well-lit, plus training reference."""
    light = light_max(df)
    occ = df[config.TARGET] > 0
    te = split["test"]
    trval = np.concatenate([split["train"], split["val"]])
    pred = pd.Series(np.asarray(test_pred), index=te)
    groups = {
        "Test, occupied, low light": te[((light < DARK_LUX) & occ).loc[te].to_numpy()],
        "Test, occupied, well lit": te[((light >= DARK_LUX) & occ).loc[te].to_numpy()],
        "Train+val, occupied": trval[occ.loc[trval].to_numpy()],
        "Train+val, empty": trval[(~occ).loc[trval].to_numpy()],
    }
    rows = []
    for name, idx in groups.items():
        part = df.loc[idx]
        rows.append({
            "group": name, "rows": len(part),
            "light_max_lux_mean": light.loc[idx].mean(),
            "co2_ppm_mean": part["S5_CO2"].mean(),
            "temp_c_mean": part[config.SENSOR_GROUPS["Temperature"]].mean(axis=1).mean(),
            "sound_v_mean": part[config.SENSOR_GROUPS["Sound"]].mean(axis=1).mean(),
            "share_with_motion": ((part["S6_PIR"] + part["S7_PIR"]) > 0).mean(),
            "share_predicted_empty": (pred.loc[idx] == 0).mean() if name.startswith("Test") else np.nan,
        })
    return pd.DataFrame(rows).round(4)


def failure_examples(df, split, test_pred):
    """Rule: A = first test reading with 3 people, light max >= 100 lux, predicted 3.
    B = first test reading with 3 people, light max < 100 lux, predicted 0."""
    te = split["test"]
    d = df.loc[te].copy()
    d["pred"] = np.asarray(test_pred)
    d["light_max"] = light_max(d)
    a = d[(d[config.TARGET] == 3) & (d["light_max"] >= DARK_LUX) & (d["pred"] == 3)].head(1)
    b = d[(d[config.TARGET] == 3) & (d["light_max"] < DARK_LUX) & (d["pred"] == 0)].head(1)
    cols = ["timestamp", config.TARGET, "pred", "light_max"] + config.FEATURES
    out = pd.concat([a.assign(example="A: well lit"), b.assign(example="B: low light")])
    return out[["example"] + cols].reset_index(drop=True)


def accuracy_by_date(df_part, pred):
    d = df_part[["Date", config.TARGET]].copy()
    d["correct"] = np.asarray(pred) == d[config.TARGET].to_numpy()
    return d.groupby("Date").agg(rows=("correct", "size"), accuracy=("correct", "mean")).round(4)
