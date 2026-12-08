"""Small helpers: JSON writing, markdown tables, environment metadata."""
import json
import platform
import sys
from importlib import metadata

import numpy as np
import pandas as pd

PACKAGES = ["numpy", "pandas", "scikit-learn", "scipy", "matplotlib", "seaborn", "joblib", "pytest"]


def _default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, (pd.Timestamp,)):
        return str(o)
    raise TypeError(type(o))


def write_json(obj, path):
    path.write_text(json.dumps(obj, indent=2, default=_default))


def md_table(df: pd.DataFrame, digits=3) -> str:
    def fmt(v):
        if isinstance(v, (float, np.floating)):
            return "—" if np.isnan(v) else f"{v:.{digits}f}"
        return str(v)
    head = "| " + " | ".join(map(str, df.columns)) + " |"
    sep = "|" + "|".join("---" for _ in df.columns) + "|"
    rows = ["| " + " | ".join(fmt(v) for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join([head, sep, *rows])


def environment():
    versions = {}
    for p in PACKAGES:
        try:
            versions[p] = metadata.version(p)
        except metadata.PackageNotFoundError:
            versions[p] = None
    return {"python": sys.version.split()[0], "platform": platform.platform(), "packages": versions}


def check_python():
    if sys.version_info[:2] != (3, 11):
        print(f"WARNING: tested with Python 3.11; you are running {sys.version.split()[0]}. "
              "Results should match to rounding, but use 3.11 for an exact check.")
