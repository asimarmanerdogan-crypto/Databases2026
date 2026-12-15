"""Install the dashboard views and export all sessions and panels."""

import argparse
import csv
import sqlite3
from contextlib import closing
from pathlib import Path

VIEWS = Path(__file__).resolve().parents[1] / "database" / "dashboard.sql"
EXPORTS = {
    "panel_timeseries": (
        "SELECT session_date, panel_id, elapsed_seconds, voltage_mv, current_ma, "
        "temperature_c, type2_status FROM type2_evaluation"
        " ORDER BY session_date, panel_id, elapsed_seconds"
    ),
    "type2_readings": (
        "SELECT * FROM type2_readings"
        " ORDER BY session_date, panel_id, elapsed_seconds"
    ),
    "type2_groups": (
        "SELECT * FROM type2_groups"
        " ORDER BY session_date, panel_id, start_second"
    ),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if not args.db.is_file():
        parser.error("Provide an existing SQLite database from load_sqlite.py.")

    with closing(sqlite3.connect(args.db)) as db:
        db.executescript(VIEWS.read_text(encoding="utf-8"))
        args.output_dir.mkdir(parents=True, exist_ok=True)
        for name, query in EXPORTS.items():
            rows = db.execute(query)
            path = args.output_dir / f"{name}.csv"
            with path.open("w", encoding="utf-8", newline="") as output:
                writer = csv.writer(output)
                writer.writerow(column[0] for column in rows.description)
                writer.writerows(rows)


if __name__ == "__main__":
    main()
