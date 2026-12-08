import numpy as np

import config
from src.preprocessing import X_y, features_for
from src.train_models import build


def test_target_not_in_predictors(df):
    X, _ = X_y(df)
    assert config.TARGET not in X.columns


def test_no_time_columns_in_predictors(df):
    X, _ = X_y(df)
    for c in ("Date", "Time", "timestamp", "session"):
        assert c not in X.columns


def test_repeated_readings_kept(raw, df):
    assert len(df) == len(raw)


def test_features_for_groups():
    assert features_for(["CO2", "Motion"]) == ["S5_CO2", "S5_CO2_Slope", "S6_PIR", "S7_PIR"]


def test_scaler_fitted_on_training_rows_only(df, chrono):
    X, y = X_y(df)
    model = build("Logistic Regression", {"C": 1.0}).fit(X.loc[chrono["train"]], y[chrono["train"]])
    scaler = model.named_steps["standardscaler"]
    assert np.allclose(scaler.mean_, X.loc[chrono["train"]].mean().to_numpy())
    assert not np.allclose(scaler.mean_, X.mean().to_numpy())
