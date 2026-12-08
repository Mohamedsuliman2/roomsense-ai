"""Load the raw CSV and check that it is the dataset we expect."""
import pandas as pd

import config


class DataValidationError(ValueError):
    pass


def load_raw(path=config.DATA_FILE) -> pd.DataFrame:
    df = pd.read_csv(path)
    validate(df)
    return df


def validate(df: pd.DataFrame) -> None:
    expected = config.TIME_COLUMNS + config.FEATURES + [config.TARGET]
    missing = [c for c in expected if c not in df.columns]
    if missing:
        raise DataValidationError(f"Missing columns: {missing}")
    extra = [c for c in df.columns if c not in expected]
    if extra:
        raise DataValidationError(f"Unexpected columns: {extra}")

    for c in config.FEATURES + [config.TARGET]:
        if not pd.api.types.is_numeric_dtype(df[c]):
            raise DataValidationError(f"Column {c} is not numeric")

    labels = set(df[config.TARGET].unique())
    if not labels <= set(config.CLASSES):
        raise DataValidationError(f"Unexpected target labels: {sorted(labels - set(config.CLASSES))}")

    for c in ("S6_PIR", "S7_PIR"):
        if not set(df[c].unique()) <= {0, 1}:
            raise DataValidationError(f"{c} should be binary")
