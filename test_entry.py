"""Local checks for the alarm-clock excuse-note entry."""

import tempfile
import unittest
from pathlib import Path

from main import ENTRY, main


class EntryTest(unittest.TestCase):
    def test_gate_constraints(self) -> None:
        self.assertTrue(1 <= len(ENTRY) <= 200)
        self.assertNotIn("\n", ENTRY)
        self.assertTrue(ENTRY.strip())

    def test_clock_voice_and_excuse(self) -> None:
        self.assertIn("please excuse him", ENTRY)
        self.assertIn("I rang at seven", ENTRY)
        self.assertIn("snooze", ENTRY)

    def test_main_writes_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            main(out)
            self.assertEqual(out.read_text(encoding="utf-8"), ENTRY)


if __name__ == "__main__":
    unittest.main()
