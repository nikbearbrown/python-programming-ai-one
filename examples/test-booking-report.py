import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("booking_report", HERE / "booking-report.py")
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)


class BookingReportTests(unittest.TestCase):
    def test_price_boundary(self):
        self.assertEqual([report.price_cents(x) for x in (2, 3, 4)], [1600, 2200, 3000])
        for x in (0, -1, True, 2.5):
            with self.assertRaises(ValueError):
                report.price_cents(x)

    def test_fixture(self):
        with (HERE / "bookings.csv").open(encoding="utf-8", newline="") as f:
            accepted, diagnostics = report.read_report(f)
        self.assertEqual(accepted, [
            ("B01", "Ceramics, East", 1600),
            ("B02", "North Room", 2200),
            ("B03", "Reading Room", 3000),
        ])
        self.assertEqual([line for line, _ in diagnostics], [4, 5, 6, 7])

    def test_cli_from_other_directory(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name)
            (path / "day.csv").write_bytes((HERE / "bookings.csv").read_bytes())
            result = subprocess.run([sys.executable, str(HERE / "booking-report.py"), "day.csv"],
                                    cwd=path, text=True, capture_output=True, check=True)
        self.assertIn("Total: 6800 cents", result.stdout)
        self.assertIn("line 4: duplicate ID B02", result.stderr)

    def test_malformed_quoting_is_fatal(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name)
            (path / "bad.csv").write_text('booking_id,room,hours\nB01,"unclosed,3\n',
                                          encoding="utf-8")
            result = subprocess.run([sys.executable, str(HERE / "booking-report.py"), "bad.csv"],
                                    cwd=path, text=True, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("Cannot make report", result.stderr)

    def test_bad_header(self):
        with self.assertRaises(ValueError):
            report.read_report(io.StringIO("room,hours,booking_id\n"))

    def test_multiline_record_reports_ending_line(self):
        s = io.StringIO('booking_id,room,hours\nB24,"Art\nStudio",0\n')
        _, notes = report.read_report(s)
        self.assertEqual(notes[0][0], 3)


if __name__ == "__main__":
    unittest.main()
