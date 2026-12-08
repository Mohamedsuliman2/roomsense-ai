# Data

`raw/Occupancy_Estimation.csv` is the UCI Room Occupancy Estimation dataset (id 864), unmodified.

- Dataset page: https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation
- DOI: https://doi.org/10.24432/C5P605
- Download used by the script: https://archive.ics.uci.edu/static/public/864/room+occupancy+estimation.zip
- 10,129 rows × 19 columns, 931,630 bytes
- SHA-256: `c090ee5c94b61762bfec9d22767864490b51030f98cca030f02822468db25d9c`
- License: CC BY 4.0 (see `DATA_LICENSE.md`)

## How the committed copy was obtained

The development workspace could not reach archive.ics.uci.edu (blocked by its network policy). The file was taken from four independent public GitHub repositories that include `Occupancy_Estimation.csv`. All four copies were byte-identical (same SHA-256), and the size, 931,630 bytes (909.8 KiB), matches the 909.8 KB that UCI lists for the file. The row count and column names match the UCI page.

To confirm the copy against UCI yourself (needs internet):

```bash
python data/download_data.py --force
```

This downloads the official zip, extracts the CSV and checks the SHA-256. If it differs, it saves the download as `Occupancy_Estimation.csv.downloaded` and leaves the committed copy untouched. On success it writes `raw/SOURCE.json` with the source and checksum.

`python run_all.py` uses the committed copy after checking its checksum, so the main pipeline needs no internet.
