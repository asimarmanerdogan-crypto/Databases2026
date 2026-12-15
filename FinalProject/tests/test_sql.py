"""Run the UGUISU SQLite checks with python FinalProject/tests/test_sql.py."""

import csv
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
SESSION = "2021-02-13"
INSERT = "INSERT INTO panel_readings VALUES (?, ?, ?, ?, ?, ?)"


class SqlRuleTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("PRAGMA foreign_keys = ON")
        for filename in ("schema.sql", "dashboard.sql"):
            self.db.executescript((PROJECT / "database" / filename).read_text(encoding="utf-8"))
        self.db.execute("INSERT INTO measurement_sessions VALUES (?)", (SESSION,))

    def test_type2_boundaries(self):
        cases = (
            (49, 10, 2000, "flagged"),
            (50, 10, 2000, "conditions_not_met"),
            (49, 15, 2000, "conditions_not_met"),
            (49, 10, 1999, "conditions_not_met"),
            (49, 10, None, "not_evaluable"),
        )
        for current, next_second, previous_voltage, expected in cases:
            with self.subTest(current=current, next_second=next_second,
                              previous_voltage=previous_voltage):
                self.db.execute("DELETE FROM panel_readings")
                self.db.executemany(INSERT, [
                    (SESSION, "+Y", 0, previous_voltage, 70, None),
                    (SESSION, "+Y", 5, 3000, current, None),
                    (SESSION, "+Y", next_second, 2500, 70, None),
                ])
                status = self.db.execute(
                    "SELECT type2_status FROM type2_evaluation WHERE elapsed_seconds = 5"
                ).fetchone()[0]
                self.assertEqual(status, expected)

    def test_invalid_panel(self):
        with self.assertRaisesRegex(sqlite3.IntegrityError, "CHECK"):
            self.db.execute(INSERT, (SESSION, "+Q", 5, 2500, 49, None))

    def test_unknown_session(self):
        with self.assertRaisesRegex(sqlite3.IntegrityError, "FOREIGN KEY"):
            self.db.execute(INSERT, ("2099-01-01", "+Y", 5, 2500, 49, None))

    def test_duplicate_measurement_key(self):
        self.db.execute(INSERT, (SESSION, "+Y", 5, 2500, 49, None))
        with self.assertRaisesRegex(sqlite3.IntegrityError, "UNIQUE"):
            self.db.execute(INSERT, (SESSION, "+Y", 5, 2700, 45, None))


class ProjectDataTests(unittest.TestCase):
    def test_loader_is_idempotent(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "reload.db"
            command = [
                sys.executable, str(PROJECT / "scripts" / "load_sqlite.py"),
                str(PROJECT / "database" / "cleaned_uguisu.csv"), "--db", str(database),
            ]
            for load in (1, 2):
                with self.subTest(load=load):
                    result = subprocess.run(command, capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    with closing(sqlite3.connect(database)) as db:
                        count = db.execute("SELECT COUNT(*) FROM panel_readings").fetchone()[0]
                    self.assertEqual(count, 16300)

    def test_dashboard_exports_cover_all_panels(self):
        panels = {"+X", "-X", "+Y", "+Z", "-Z"}
        expected = {
            "2020-10-23": (5395, 556, 7),
            "2021-02-13": (5400, 594, 9),
            "2021-04-10": (5505, 608, 9),
        }
        exports = ("panel_timeseries.csv", "type2_readings.csv", "type2_groups.csv")
        for index, filename in enumerate(exports):
            with self.subTest(file=filename):
                with (PROJECT / "dashboard_data" / filename).open(encoding="utf-8", newline="") as source:
                    rows = list(csv.DictReader(source))
                self.assertEqual({row["session_date"] for row in rows}, set(expected))
                for date, counts in expected.items():
                    session_rows = [row for row in rows if row["session_date"] == date]
                    self.assertEqual(len(session_rows), counts[index], date)
                    if filename == "panel_timeseries.csv":
                        self.assertEqual({row["panel_id"] for row in session_rows}, panels, date)

    def test_published_results(self):
        uri = (PROJECT / "database" / "uguisu.db").as_uri() + "?mode=ro"
        scopes = (
            ("2021-02-13", "+Y", 589, 7),
            ("2021-04-10", "+Y", 598, 6),
            ("2020-10-23", None, 556, 7),
            ("2021-02-13", None, 594, 9),
            ("2021-04-10", None, 608, 9),
        )
        with closing(sqlite3.connect(uri, uri=True)) as db:
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone(), ("ok",))
            for date, panel, expected_readings, expected_groups in scopes:
                with self.subTest(date=date, panel=panel):
                    args = (date, panel, panel)
                    readings = db.execute(
                        "SELECT COUNT(*) FROM type2_readings "
                        "WHERE session_date = ? AND (? IS NULL OR panel_id = ?)", args,
                    ).fetchone()[0]
                    groups, grouped_readings = db.execute(
                        "SELECT COUNT(*), SUM(reading_count) FROM type2_groups "
                        "WHERE session_date = ? AND (? IS NULL OR panel_id = ?)", args,
                    ).fetchone()
                    self.assertEqual(readings, expected_readings)
                    self.assertEqual(groups, expected_groups)
                    self.assertEqual(grouped_readings, readings)


if __name__ == "__main__":
    unittest.main(verbosity=2)
