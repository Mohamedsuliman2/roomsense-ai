"""Train / validation / test partitions.

Why not a plain 60/20/20 cut by row order?
People are only in the room on 22 Dec, 23 Dec and 10 Jan. A row-order cut
puts 25 Dec - 10 Jan (almost all empty-room readings) in validation, so
validation would contain essentially one class and could not be used to
compare models. `naive_split_coverage` measures this and the result is saved.

Chosen chronological design (all boundaries respect time order):
  * train      = start of recording  -> 23 Dec 14:10 (an occupancy transition),
                 minus the last GAP_MINUTES before the boundary
  * validation = 23 Dec 14:10 -> end of the December recording (26 Dec)
  * test       = the separate 10-11 Jan 2018 session, about 15 days later
The gap keeps rolling features such as S5_CO2_Slope from carrying information
across the train/validation boundary. The test session is separated from the
rest by a 15-day gap already.

Comparison design: a stratified random 60/20/20 split with seed 42.
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

import config


def chronological_split(df: pd.DataFrame):
    ts = df["timestamp"]
    train_end = pd.Timestamp(config.TRAIN_END)
    gap_start = train_end - pd.Timedelta(minutes=config.GAP_MINUTES)
    test_start = pd.Timestamp(config.TEST_START)

    train = df.index[ts < gap_start].to_numpy()
    gap = df.index[(ts >= gap_start) & (ts < train_end)].to_numpy()
    val = df.index[(ts >= train_end) & (ts < test_start)].to_numpy()
    test = df.index[ts >= test_start].to_numpy()
    return {"train": train, "val": val, "test": test, "gap": gap}


def random_split(df: pd.DataFrame, seed=config.SEED):
    idx = df.index.to_numpy()
    y = df[config.TARGET].to_numpy()
    trval, test = train_test_split(idx, test_size=config.RANDOM_TEST_SIZE, stratify=y, random_state=seed)
    val_frac = config.RANDOM_VAL_SIZE / (1 - config.RANDOM_TEST_SIZE)
    train, val = train_test_split(trval, test_size=val_frac, stratify=y[trval], random_state=seed)
    return {"train": np.sort(train), "val": np.sort(val), "test": np.sort(test)}


def describe(df, split):
    rows = []
    for name in ("train", "val", "test"):
        part = df.loc[split[name]]
        counts = part[config.TARGET].value_counts().reindex(config.CLASSES, fill_value=0)
        rows.append({
            "partition": name,
            "rows": len(part),
            "share": round(len(part) / len(df), 3),
            "start": str(part["timestamp"].min()),
            "end": str(part["timestamp"].max()),
            **{f"class_{c}": int(counts[c]) for c in config.CLASSES},
        })
    return pd.DataFrame(rows)


def naive_split_coverage(df):
    """Class counts for a plain 60/20/20 cut by row order (not used for modeling)."""
    n = len(df)
    cuts = {"train": (0, int(0.6 * n)), "val": (int(0.6 * n), int(0.8 * n)), "test": (int(0.8 * n), n)}
    out = {}
    for name, (a, b) in cuts.items():
        c = df[config.TARGET].iloc[a:b].value_counts().reindex(config.CLASSES, fill_value=0)
        out[name] = {str(k): int(v) for k, v in c.items()}
    return out


def random_split_subset(df, idx, seed=config.SEED, test_size=config.RANDOM_TEST_SIZE):
    """Stratified random train/test split restricted to the rows in `idx` (used for the
    December-only sensitivity check, so no January readings are involved)."""
    idx = np.asarray(idx)
    y = df.loc[idx, config.TARGET].to_numpy()
    tr, te = train_test_split(idx, test_size=test_size, stratify=y, random_state=seed)
    return {"train": np.sort(tr), "test": np.sort(te)}
