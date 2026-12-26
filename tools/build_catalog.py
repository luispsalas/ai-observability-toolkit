"""Generate data/catalog.md, the readable version of the metrics.

Reads data/metrics.csv and data/areas.csv. Run it after editing either file;
check_data.py rule r36 fails until the page matches.

Usage: python3 tools/build_catalog.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_data import catalog_page, read  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main():
    _, metrics = read(ROOT / "data/metrics.csv")
    _, areas = read(ROOT / "data/areas.csv")
    (ROOT / "data/catalog.md").write_text(catalog_page(metrics, areas), encoding="utf-8")
    print(f"catalog: {len(metrics)} metrics in {len(areas)} areas")


if __name__ == "__main__":
    main()
