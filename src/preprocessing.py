"""Turn the raw table into a clean, time-ordered table.

Decisions are returned as a list of plain-English strings so they can be
saved to results/data_summary.json and quoted in the README.
"""
import pandas as pd

import config


def preprocess(raw: pd.DataFrame):
    df = raw.copy()
    log = []

    df["timestamp"] = pd.to_datetime(df["Date"] + " " + df["Time"], format="%Y/%m/%d %H:%M:%S")
    log.append("Parsed Date + Time into one timestamp (format YYYY/MM/DD HH:MM:SS).")

    if not df["timestamp"].is_monotonic_increasing:
        log.append("Rows were not in time order; sorted by timestamp.")
    df = df.sort_values("timestamp", kind="stable").reset_index(drop=True)
    log.append("Sorted rows chronologically (stable sort).")

    n_missing = int(df[config.FEATURES + [config.TARGET]].isna().sum().sum())
    log.append(f"Missing values in sensor/target columns: {n_missing}. No imputation needed.")
    if n_missing:
        raise ValueError("Unexpected missing values; add a train-fitted imputer before continuing.")

    exact_dups = int(df.duplicated(subset=["timestamp"] + config.FEATURES + [config.TARGET]).sum())
    if exact_dups:
        df = df.drop_duplicates(subset=["timestamp"] + config.FEATURES + [config.TARGET]).reset_index(drop=True)
    log.append(f"Exact duplicate records (same timestamp and values): {exact_dups} removed.")

    repeated = int(df.duplicated(subset=config.FEATURES).sum())
    log.append(
        f"Rows whose 16 sensor values repeat an earlier row at a different time: {repeated}. "
        "Kept: these are real readings of a stable room (mostly empty at night), not copy errors."
    )

    gaps = df["timestamp"].diff().dt.total_seconds().div(60)
    df["session"] = (gaps > config.SESSION_GAP_MINUTES).cumsum().astype(int)
    log.append(
        f"Labelled recording sessions: a gap over {config.SESSION_GAP_MINUTES} min starts a new session "
        f"({df['session'].nunique()} sessions found)."
    )
    log.append("Date, Time, timestamp and session are kept for splitting and plots only; they are never model inputs.")
    return df, log


def X_y(df: pd.DataFrame, features=None):
    """Model inputs are sensor columns only."""
    features = features or config.FEATURES
    return df[features], df[config.TARGET].to_numpy()


def features_for(groups):
    return [c for g in config.GROUP_ORDER if g in groups for c in config.SENSOR_GROUPS[g]]
