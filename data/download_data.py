"""Download and verify the UCI Room Occupancy Estimation dataset.

Usage (from the repository root):
    python data/download_data.py          # use the local copy if it verifies
    python data/download_data.py --force  # re-download from UCI and verify

A verified copy of the CSV is committed in data/raw/ (CC BY 4.0 allows
redistribution with attribution), so the main pipeline does not need the
internet. This script exists so anyone can confirm that copy matches UCI.
"""
import argparse
import hashlib
import io
import json
import sys
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config  # noqa: E402

CSV_NAME = config.DATA_FILE.name
SOURCE_RECORD = config.RAW_DIR / "SOURCE.json"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def local_copy_ok() -> bool:
    return config.DATA_FILE.exists() and sha256_of(config.DATA_FILE) == config.DATA_SHA256


def download(url: str = config.DATA_URL, timeout: int = 60) -> bytes:
    print(f"Downloading {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "roomsense-ai/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except (urllib.error.URLError, TimeoutError) as e:
        raise SystemExit(
            f"\nDownload failed: {e}\n"
            f"Check your internet connection, or download the dataset by hand from\n"
            f"  {config.DATA_PAGE}\n"
            f"and place {CSV_NAME} in {config.RAW_DIR.relative_to(ROOT)}/"
        )


def extract_csv(payload: bytes) -> bytes:
    """The UCI download is a zip; accept a plain CSV too."""
    if payload[:2] != b"PK":
        return payload
    with zipfile.ZipFile(io.BytesIO(payload)) as zf:
        names = [n for n in zf.namelist() if n.endswith(CSV_NAME)]
        if not names:
            raise SystemExit(f"{CSV_NAME} not found in archive. Contents: {zf.namelist()}")
        return zf.read(names[0])


def ensure_dataset(force: bool = False) -> Path:
    """Return the path of a verified dataset, downloading only when needed."""
    config.RAW_DIR.mkdir(parents=True, exist_ok=True)
    if not force and local_copy_ok():
        print(f"Verified local dataset: {config.DATA_FILE.relative_to(ROOT)} (SHA-256 OK)")
        return config.DATA_FILE

    data = extract_csv(download())
    digest = hashlib.sha256(data).hexdigest()
    if digest != config.DATA_SHA256:
        tmp = config.RAW_DIR / (CSV_NAME + ".downloaded")
        tmp.write_bytes(data)
        raise SystemExit(
            f"\nChecksum mismatch.\n  expected {config.DATA_SHA256}\n  got      {digest}\n"
            f"The download was saved to {tmp.relative_to(ROOT)} for inspection. "
            f"The committed copy was left untouched."
        )
    config.DATA_FILE.write_bytes(data)
    SOURCE_RECORD.write_text(json.dumps({
        "source_url": config.DATA_URL,
        "dataset_page": config.DATA_PAGE,
        "doi": config.DATA_DOI,
        "sha256": digest,
        "bytes": len(data),
        "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }, indent=2))
    print(f"Downloaded and verified {CSV_NAME} (SHA-256 {digest[:12]}...)")
    return config.DATA_FILE


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true", help="re-download from UCI even if a verified copy exists")
    ensure_dataset(force=ap.parse_args().force)
