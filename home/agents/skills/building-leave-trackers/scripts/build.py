# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl", "beartype"]
# ///
"""Build the leave tracker workbook from a JSON config.

Usage:
    uv run build.py CONFIG.json OUT.xlsx

Example:
    uv run build.py ../assets/config.example.json tracker.xlsx
"""

import sys
from pathlib import Path

from beartype import beartype
from holidays_sheet import build_holidays_sheet
from openpyxl import Workbook
from tracker_sheet import build_tracker_sheet

from config import load_config


@beartype
def main(*, config_path: Path, out_path: Path) -> int:
    """Write the workbook and report any leave days that are not on the grid.

    Args:
        config_path: JSON config (see `assets/config.example.json`).
        out_path: Where to write the .xlsx.

    Returns:
        The process exit code.
    """
    config = load_config(path=config_path)

    wb = Workbook()
    skipped = build_tracker_sheet(wb=wb, config=config)
    build_holidays_sheet(wb=wb, config=config)
    wb.properties.title = config.title
    wb.save(filename=out_path)

    # Days outside the window are dropped from the grid; say so rather than lose them quietly.
    for name, day in skipped:
        print(f"not on the grid (before start or after end): {name} {day.isoformat()}")
    print(
        f"built {out_path}: {len(config.names)} people, {config.start} to {config.end}"
    )
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: uv run build.py CONFIG.json OUT.xlsx")
    sys.exit(main(config_path=Path(sys.argv[1]), out_path=Path(sys.argv[2])))
