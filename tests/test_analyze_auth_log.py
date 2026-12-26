import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from analyze_auth_log import analyze


class AnalyzeAuthLogTests(unittest.TestCase):
    def test_counts_failed_and_accepted_events_by_source(self):
        outcomes, sources = analyze([
            "sshd: Failed password for root from 192.0.2.1 port 1 ssh2",
            "sshd: Failed password for invalid user demo from 192.0.2.1 port 2 ssh2",
            "sshd: Accepted publickey for demo from 198.51.100.2 port 3 ssh2",
            "kernel: unrelated message",
        ])
        self.assertEqual(outcomes["failed"], 2)
        self.assertEqual(outcomes["accepted"], 1)
        self.assertEqual(sources["failed"]["192.0.2.1"], 2)
        self.assertEqual(sources["accepted"]["198.51.100.2"], 1)

    def test_empty_input_returns_empty_counters(self):
        outcomes, sources = analyze([])
        self.assertEqual(sum(outcomes.values()), 0)
        self.assertEqual(sources["failed"], {})


if __name__ == "__main__":
    unittest.main()
