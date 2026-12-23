import io
import subprocess
import sys
import unittest
from pathlib import Path

from study_log import summarize_sessions


class StudyTotalsTests(unittest.TestCase):
    def test_combines_sessions_by_subject(self):
        source = io.StringIO("subject,minutes\nMath,30\nSoftware,15\nMath,20\n")
        self.assertEqual(summarize_sessions(source), {"Math": 50, "Software": 15})

    def test_rejects_negative_minutes(self):
        source = io.StringIO("subject,minutes\nMath,-5\n")
        with self.assertRaisesRegex(ValueError, "positive minutes"):
            summarize_sessions(source)

    def test_rejects_an_incorrect_header(self):
        source = io.StringIO("topic,minutes\nMath,30\n")
        with self.assertRaisesRegex(ValueError, "expected the CSV header"):
            summarize_sessions(source)


class StudyLogCliTests(unittest.TestCase):
    def test_prints_summary_from_csv_file(self):
        result = subprocess.run(
            [sys.executable, "study_log.py", "example.csv"],
            cwd=Path(__file__).resolve().parent,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Math: 50 min\nSoftware: 45 min\nTotal: 95 min\n")
        print(result.stdout, end="")
