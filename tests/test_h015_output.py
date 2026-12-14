"""Test the photographic evidence independently of the theoretical K0 table."""
import unittest

from scripts import audit_h015_output as archive


class ArchiveOutput(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = archive.read(archive.INPUT)
        cls.result = archive.calculate(cls.doc)

    def test_exact_record_comparison(self):
        self.assertEqual(self.result["replayed"],16)
        self.assertEqual(self.result,archive.read(archive.OUTPUT))
        self.assertEqual(self.result,archive.calculate(self.doc,90))

    def test_crossing(self):
        rows = self.result["rows"]
        self.assertEqual([r["structural_margins"][0] for r in rows[-3:]],[1,-1443,-4564])
        self.assertEqual([r["printed"][:2] for r in rows[-3:]],[[26,37],[26,38],[26,40]])
        self.assertEqual(self.result["negative_orders"],[28,32,36,39,40])
        self.assertEqual(rows[-2]["negative"],[2,3])
        self.assertEqual(rows[-1]["negative"],[2])

    def test_targets_do_not_drive_replay(self):
        doc = archive.read(archive.INPUT)
        doc["rows"][-1][3] = "0.13500676Q+04"
        row = archive.calculate(doc)["rows"][-1]
        self.assertFalse(row["match"])
        self.assertEqual(row["computed_MeV"],self.result["rows"][-1]["computed_MeV"])

    def test_reject_inconsistent_shift(self):
        doc = archive.read(archive.INPUT)
        doc["rows"][0][2][0] += 1
        with self.assertRaises(ValueError):
            archive.calculate(doc)
