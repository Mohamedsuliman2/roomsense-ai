import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.data_loader import load_raw  # noqa: E402
from src.preprocessing import preprocess  # noqa: E402
from src.splitting import chronological_split, random_split  # noqa: E402


@pytest.fixture(scope="session")
def raw():
    return load_raw()


@pytest.fixture(scope="session")
def df(raw):
    return preprocess(raw)[0]


@pytest.fixture(scope="session")
def chrono(df):
    return chronological_split(df)


@pytest.fixture(scope="session")
def rand(df):
    return random_split(df)
