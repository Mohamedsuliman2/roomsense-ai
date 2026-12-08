import numpy as np

import config


def test_chronological_order(df):
    assert df["timestamp"].is_monotonic_increasing


def test_partitions_disjoint(chrono):
    tr, va, te, gap = (set(chrono[k]) for k in ("train", "val", "test", "gap"))
    assert not tr & va and not tr & te and not va & te
    assert not gap & (tr | va | te)


def test_partitions_respect_time(df, chrono):
    ts = df["timestamp"]
    assert ts[chrono["train"]].max() < ts[chrono["val"]].min()
    assert ts[chrono["val"]].max() < ts[chrono["test"]].min()


def test_gap_size(df, chrono):
    ts = df["timestamp"]
    gap = (ts[chrono["val"]].min() - ts[chrono["train"]].max()).total_seconds() / 60
    assert gap >= config.GAP_MINUTES


def test_train_and_val_cover_all_classes(df, chrono):
    for part in ("train", "val"):
        assert set(df.loc[chrono[part], config.TARGET]) == set(config.CLASSES)


def test_split_sizes_are_fixed(chrono):
    assert (len(chrono["train"]), len(chrono["val"]), len(chrono["test"])) == (3086, 4980, 2045)


def test_random_split_is_deterministic_and_disjoint(df, rand):
    from src.splitting import random_split
    again = random_split(df)
    for k in ("train", "val", "test"):
        assert np.array_equal(rand[k], again[k])
    assert not set(rand["train"]) & set(rand["test"])
    assert len(rand["train"]) + len(rand["val"]) + len(rand["test"]) == len(df)
