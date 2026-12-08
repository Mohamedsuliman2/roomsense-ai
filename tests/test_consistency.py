"""Headline numbers must agree across key_numbers.json, the CSVs, the README and the slides."""
import json
import re
import zipfile

import numpy as np
import pandas as pd
import pytest

import config
from src.error_analysis import DARK_LUX, light_max
from src.evaluate_models import multiclass_metrics
from src.splitting import random_split_subset

RESULTS = config.ROOT / "results"
KEY = RESULTS / "key_numbers.json"
SLIDES = config.ROOT / "slides" / "RoomSense_AI_Final_Presentation.pptx"
needs = pytest.mark.skipif(not KEY.exists(), reason="run `python run_all.py` first")


def key():
    return json.loads(KEY.read_text())


def slide_text():
    with zipfile.ZipFile(SLIDES) as z:
        xml = " ".join(z.read(n).decode("utf-8") for n in z.namelist()
                       if re.match(r"ppt/(slides|notesSlides)/\w+\d+\.xml$", n))
    return re.sub(r"<[^>]+>", " ", xml)


def test_fixed4_macro_f1_penalises_absent_class():
    y = np.array([0, 0, 2, 3])
    p = np.array([0, 0, 2, 3])
    m = multiclass_metrics(y, p)
    assert m["macro_f1"] == 1.0                    # perfect on the classes that exist
    assert np.isclose(m["macro_f1_fixed4"], 0.75)  # class 1 has no data -> counted as 0
    assert m["support_1"] == 0


def test_december_random_split_has_no_january_rows(df, chrono):
    trval = np.concatenate([chrono["train"], chrono["val"]])
    s = random_split_subset(df, trval)
    both = np.concatenate([s["train"], s["test"]])
    assert (df.loc[both, "timestamp"] < pd.Timestamp(config.TEST_START)).all()
    assert not set(s["train"]) & set(s["test"])


def test_light_summary_is_max_of_four_channels(df):
    row = df.iloc[0]
    assert light_max(df).iloc[0] == max(row[c] for c in config.SENSOR_GROUPS["Light"])


@needs
def test_key_numbers_match_csvs(df):
    k = key()
    chrono = pd.read_csv(RESULTS / "metrics_chronological.csv").set_index("model")
    rand = pd.read_csv(RESULTS / "metrics_random.csv").set_index("model")
    for m, v in k["models"].items():
        assert np.isclose(v["test_macro_f1_observed"], chrono.loc[m, "macro_f1"])
        assert np.isclose(v["test_macro_f1_fixed4"], chrono.loc[m, "macro_f1_fixed4"])
        assert np.isclose(v["random_macro_f1"], rand.loc[m, "macro_f1"])
    d = k["dataset"]
    assert d["rows"] == len(df) == 10129
    assert d["class_counts"] == {"0": 8228, "1": 459, "2": 748, "3": 694}
    assert d["n_occupied_dates"] == 3


@needs
def test_three_person_failure_count_from_predictions(df, chrono):
    pred = pd.read_csv(RESULTS / "predictions.csv")
    three = pred[pred[config.TARGET] == 3]
    k = key()["three_person_test"]
    assert len(three) == k["total"]
    assert int((three["pred_logistic_regression"] == 0).sum()) == k["predicted_empty"]


@needs
def test_failure_examples_follow_rule(df):
    ex = pd.read_csv(RESULTS / "failure_examples.csv")
    a, b = ex.iloc[0], ex.iloc[1]
    assert a[config.TARGET] == 3 and a["pred"] == 3 and a["light_max"] >= DARK_LUX
    assert b[config.TARGET] == 3 and b["pred"] == 0 and b["light_max"] < DARK_LUX


@needs
def test_readme_and_slides_quote_the_same_numbers():
    k = key()
    lr = k["models"][k["primary_model"]]
    needed = [f"{lr['random_macro_f1']:.3f}", f"{lr['test_macro_f1_observed']:.3f}",
              f"{lr['test_macro_f1_fixed4']:.3f}", f"{k['sensor']['light_only_val']:.3f}",
              f"{k['sensor']['light_only_test']:.3f}", f"{k['sensor']['full_val']:.3f}",
              f"{k['three_person_test']['predicted_empty']} of {k['three_person_test']['total']}", "10,129"]
    readme = (config.ROOT / "README.md").read_text(encoding="utf-8")
    slides = slide_text()
    for n in needed:
        assert n in readme, f"README missing {n}"
        assert n in slides, f"slides missing {n}"
    for wrong in ("four days", "lights off", "all four classes equally"):
        assert wrong not in readme.lower() and wrong not in slides.lower()
