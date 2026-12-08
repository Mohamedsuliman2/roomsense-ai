# 02 — Build and debugging (Claude, 7 Dec 2026, single session)

All work happened in one session in response to the specification prompt (see 01). The commit history shows the order.

## Data acquisition
- **Problem:** `archive.ics.uci.edu` returned HTTP 403 through the workspace proxy.
- **Action:** found public GitHub repositories containing `Occupancy_Estimation.csv` and downloaded five. Four were byte-identical (SHA-256 `c090ee5c…`, 931,630 bytes = the 909.8 KB listed by UCI); one differed in size and was not used.
- **Kept:** the committed copy, plus `download_data.py`, which downloads the official UCI zip and checks the checksum. *The official download path itself could not be tested in the workspace.* ✍️ Run `python data/download_data.py --force` on your own machine and record the result here.

## Split design (changed during development)
- **Finding:** inspecting the data showed people are only present on 22 Dec, 23 Dec and 10 Jan, and 1-person readings exist only in December. The spec's default 60/20/20 cut would leave validation with no 1- or 2-person readings.
- **Decision:** boundaries at the 23 Dec 14:10 occupancy transition (with a 10-minute gap) and at the January session break. The missing 1-person class in test is reported, not hidden. This decision was made before any test score was seen.

## Model results that contradicted expectations
- The first full run showed validation macro F1 ≈ 0.97–0.999 but test ≈ 0.55. Logistic Regression beat the tree models.
- **Investigation (no model or selection was changed afterwards):** 184 of 201 three-person test readings were predicted as empty. All of them are 10 Jan 15:25–17:00, when light read under 100 lux while CO2 rose and motion fired. In December only 2 of 1,589 occupied readings were that dark.
- **Added:** `lighting_shift()` in the error analysis, a three-panel actual-vs-predicted figure (occupancy, light, CO2), and a clearly labelled post-hoc test check of all 31 combinations (not used for selection).

## Figure fixes after visual inspection
- Sensor trade-off chart: overlapping combination labels → abbreviations, alternating offsets, legend moved.
- Actual-vs-predicted chart: legend covered the lines → moved.
- Decision-tree chart: the title wrongly said "training data" (the tree is refit on train+val) → corrected; recoloured to the project palette.
- Split timeline: points invisible across the empty two-week gap → rebuilt as two panels with shaded partitions.
- Random-vs-chronological chart: legend over the bars → moved below.

## Smaller fixes
- `cloudpickle` (a joblib dependency) was missing from `requirements.txt` → added.
- Streamlit warned that `use_container_width` is deprecated → replaced with `width="stretch"`.
