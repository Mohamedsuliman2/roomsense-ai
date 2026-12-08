import pandas as pd
import pytest

import config
from data.download_data import sha256_of
from src.data_loader import DataValidationError, validate


def test_checksum_matches_committed_copy():
    assert sha256_of(config.DATA_FILE) == config.DATA_SHA256


def test_shape_and_columns(raw):
    assert raw.shape == (10129, 19)
    assert list(raw.columns) == config.TIME_COLUMNS + config.FEATURES + [config.TARGET]


def test_target_labels(raw):
    assert set(raw[config.TARGET].unique()) == set(config.CLASSES)


def test_no_missing_values(raw):
    assert raw.isna().sum().sum() == 0


def test_validation_rejects_bad_label(raw):
    bad = raw.copy()
    bad.loc[0, config.TARGET] = 7
    with pytest.raises(DataValidationError):
        validate(bad)


def test_validation_rejects_missing_column(raw):
    with pytest.raises(DataValidationError):
        validate(raw.drop(columns=["S5_CO2"]))


def test_sensor_groups_cover_all_features():
    cols = [c for g in config.SENSOR_GROUPS.values() for c in g]
    assert len(cols) == 16 and len(set(cols)) == 16
    assert config.SENSOR_GROUPS["CO2"] == ["S5_CO2", "S5_CO2_Slope"]
    assert config.SENSOR_GROUPS["Motion"] == ["S6_PIR", "S7_PIR"]


def test_timestamps_parse(df):
    assert pd.api.types.is_datetime64_any_dtype(df["timestamp"])
