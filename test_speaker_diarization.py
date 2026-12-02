import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import speaker_diarization as m
class T(unittest.TestCase):
    def test_filter(self):
        line = m.Timeline().add("Ada", 0, 1, "Hello").add("Bea", 1, 2, "Hi")
        self.assertEqual(len(line.turns_for("Ada")), 1)
    def test_backwards(self):
        with self.assertRaises(ValueError):
            m.Timeline().add("Ada", 2, 3, "Hi").add("Bea", 1, 2, "No")
    def test_missing_speaker(self):
        with self.assertRaises(KeyError):
            m.Timeline().add("Ada", 0, 1, "Hi").turns_for("Cy")
