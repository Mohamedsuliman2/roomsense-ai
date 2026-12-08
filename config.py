"""Central configuration for RoomSense AI.

Every path is relative to the repository root, so the project runs the same
way on any machine. Every random process uses SEED.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEED = 42

# ---------------------------------------------------------------- data
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
DATA_FILE = RAW_DIR / "Occupancy_Estimation.csv"
DATA_URL = "https://archive.ics.uci.edu/static/public/864/room+occupancy+estimation.zip"
DATA_PAGE = "https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation"
DATA_DOI = "https://doi.org/10.24432/C5P605"
# SHA-256 of the CSV committed in data/raw (931,630 bytes, 10,129 rows).
DATA_SHA256 = "c090ee5c94b61762bfec9d22767864490b51030f98cca030f02822468db25d9c"
DATA_CITATION = (
    "Singh, A. & Chaudhari, S. (2018). Room Occupancy Estimation [Dataset]. "
    "UCI Machine Learning Repository. https://doi.org/10.24432/C5P605"
)

TARGET = "Room_Occupancy_Count"
CLASSES = [0, 1, 2, 3]
TIME_COLUMNS = ["Date", "Time"]

# Five sensor modalities. Each modality is a group of measurement columns,
# not a single physical sensor.
SENSOR_GROUPS = {
    "Temperature": ["S1_Temp", "S2_Temp", "S3_Temp", "S4_Temp"],
    "Light": ["S1_Light", "S2_Light", "S3_Light", "S4_Light"],
    "Sound": ["S1_Sound", "S2_Sound", "S3_Sound", "S4_Sound"],
    "CO2": ["S5_CO2", "S5_CO2_Slope"],
    "Motion": ["S6_PIR", "S7_PIR"],
}
GROUP_ORDER = list(SENSOR_GROUPS)
FEATURES = [c for g in GROUP_ORDER for c in SENSOR_GROUPS[g]]

UNITS = {
    "Temperature": "°C",
    "Light": "lux",
    "Sound": "V (amplifier output)",
    "CO2": "ppm",
    "Motion": "binary (0/1)",
}

# ---------------------------------------------------------------- splitting
# Chronological design (see src/splitting.py for the reasoning).
# Train ends at the 14:10 occupancy transition on 23 Dec 2017.
# Validation runs from there to the end of the December recording.
# Test is the separate 10-11 Jan 2018 recording session.
TRAIN_END = "2017-12-23 14:10:00"       # train: timestamp <  TRAIN_END
TEST_START = "2018-01-01 00:00:00"      # test:  timestamp >= TEST_START
GAP_MINUTES = 10                        # rows dropped before TRAIN_END
SESSION_GAP_MINUTES = 60                # a gap longer than this starts a new session
RANDOM_TEST_SIZE = 0.20
RANDOM_VAL_SIZE = 0.20

# ---------------------------------------------------------------- experiments
PRIMARY_METRIC = "macro_f1"
REDUCTION_TOLERANCE = 0.03              # "within 3 percentage points" of full model

PRIVACY_CONFIGS = {
    "A: All five modalities": ["Temperature", "Light", "Sound", "CO2", "Motion"],
    "B: No motion": ["Temperature", "Light", "Sound", "CO2"],
    "C: No motion, no sound": ["Temperature", "Light", "CO2"],
}

# ---------------------------------------------------------------- outputs
def output_dirs(quick: bool):
    """Full runs write to results/ and models/. Quick runs never touch them."""
    results = ROOT / ("results_quick" if quick else "results")
    models = ROOT / ("models_quick" if quick else "models")
    figures = results / "figures"
    for d in (results, models, figures):
        d.mkdir(parents=True, exist_ok=True)
    return results, figures, models


# ---------------------------------------------------------------- style
COLORS = {
    "navy": "#0F172A",
    "teal": "#14B8A6",
    "blue": "#38BDF8",
    "amber": "#F59E0B",
    "white": "#FFFFFF",
    "gray": "#E2E8F0",
    "slate": "#64748B",
    "red": "#EF4444",
}
CLASS_COLORS = ["#94A3B8", "#38BDF8", "#14B8A6", "#F59E0B"]   # 0,1,2,3 people
GROUP_COLORS = {
    "Temperature": "#F59E0B",
    "Light": "#38BDF8",
    "Sound": "#A78BFA",
    "CO2": "#14B8A6",
    "Motion": "#F472B6",
}
DPI = 300
