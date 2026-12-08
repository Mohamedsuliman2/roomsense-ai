"""Shared helpers for the optional demos. Uses only real held-out test-session readings."""
import json
import sys
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config  # noqa: E402
from src.data_loader import load_raw  # noqa: E402
from src.error_analysis import DARK_LUX, light_max  # noqa: E402
from src.preprocessing import preprocess  # noqa: E402
from src.splitting import chronological_split  # noqa: E402

FULL = "Full sensor system"


def load():
    cfg_path = ROOT / "models" / "demo_configurations.joblib"
    if not cfg_path.exists():
        raise SystemExit("Models not found. Run `python run_all.py` first.")
    configs = joblib.load(cfg_path)
    df, _ = preprocess(load_raw())
    test = df.loc[chronological_split(df)["test"]].reset_index(drop=True)
    model, feats = configs[FULL]
    test["pred_full"] = model.predict(test[feats])
    test["light_max"] = light_max(test)
    key = json.loads((ROOT / "results" / "key_numbers.json").read_text())
    return configs, test, key


def categories(test):
    """Readings grouped for the demo. The test session has no 1-person readings, so none are offered."""
    y, p = test[config.TARGET], test["pred_full"]
    return {
        "Empty room": test.index[(y == 0) & (p == 0)],
        "Correct occupied-room prediction": test.index[(y > 0) & (p == y)],
        "Low-light prediction failure": test.index[(y > 0) & (p == 0) & (test["light_max"] < DARK_LUX)],
        "All test-session readings": test.index,
    }


def presentation_examples(test):
    """Rule: the first reading (in time order) of each category above."""
    return {name: int(idx[0]) for name, idx in categories(test).items() if len(idx) and name != "All test-session readings"}


def predict_row(configs, name, row: pd.Series):
    model, feats = configs[name]
    x = row[feats].to_frame().T.astype(float)
    pred = int(model.predict(x)[0])
    proba = dict(zip(model.classes_.tolist(), model.predict_proba(x)[0].round(3).tolist()))
    return pred, proba
