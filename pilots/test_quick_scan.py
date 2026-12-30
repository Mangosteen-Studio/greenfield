import csv
import json
import tempfile
import unittest
from pathlib import Path

from quick_scan import create, score


class Pilot(unittest.TestCase):
    def test_blinded_thresholds_and_missing_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "pilot"
            create(folder)
            with self.assertRaises(ValueError):
                score(folder)
            with self.assertRaises(FileExistsError):
                create(folder)
            key = json.loads((folder / "facilitator.json").read_text())
            for filename in ["pairs.csv", "followup.csv"]:
                file = folder / filename
                with file.open() as f:
                    header = next(csv.reader(f))
                with file.open("w", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(header)
                    if filename == "pairs.csv":
                        for i, (pair, side) in enumerate(key.items()):
                            w.writerow(
                                [
                                    pair,
                                    side if i < 15 else "tie",
                                    0,
                                    0,
                                    300,
                                    300,
                                    int(i < 14),
                                    int(i < 14),
                                ]
                            )
                    else:
                        for i in range(10):
                            w.writerow([f"S{i + 1:02}", int(i < 3), int(i < 4)])
            self.assertTrue(score(folder)["advance_to_review"])
            file.write_text(file.read_text().replace("S04,0,1", "S04,0,0"))
            self.assertFalse(score(folder)["advance_to_review"])
            file.write_text(file.read_text().replace("S04,0,0", "S03,0,0"))
            with self.assertRaises(ValueError):
                score(folder)
