"""The offline graphic, the accessible table and the bound data must agree."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from scripts import build_foundations as view


class Guide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(view.INPUT.read_text("utf-8"))["selection"]
        cls.page = view.page(cls.rows)

    def test_synchronization(self):
        self.assertEqual(self.page, view.PAGE.read_text("utf-8"))
        self.assertEqual(view.figure(self.rows), view.FIGURE.read_text("utf-8"))

    def test_reports_and_table(self):
        self.assertEqual(len(view.SECTIONS), 15)
        self.assertEqual(self.page.count("Bericht auf GitHub"), 15)
        self.assertNotIn("<script src", self.page)
        for row in self.rows:
            q, b, d = (row[key] for key in ("q", "max_B", "max_D"))
            self.assertIn(f'<th scope="row">{q}</th><td>{b}</td><td>{d}</td>', self.page)
            self.assertTrue(0 <= b <= d <= 17)
        data = json.loads(re.search(r"const rows=(.+);", self.page)[1])
        self.assertEqual(data, self.rows)
        printed = json.loads(view.INPUT.read_text("utf-8"))["rounding"]
        self.assertEqual(json.loads(re.search(r"const rounding=(.+);", self.page)[1]), printed)
        self.assertIn(view.REPO+view.REVIEW, self.page)
        self.assertTrue((view.ROOT/view.REVIEW).is_file())

    def test_every_column_and_symbol(self):
        ET.fromstring(view.figure(self.rows))
        plot = ET.fromstring(view.plot(self.rows, True))
        columns = plot.findall('g[@data-q]')
        self.assertEqual(len(columns), 12)
        for g, row in zip(columns, self.rows, strict=True):
            self.assertEqual(int(g.get("data-q")), row["q"])
            self.assertEqual(len(g.findall('path[@fill="#ffce72"]')), row["max_B"])
            self.assertEqual(len(g.findall('circle[@fill="#66dbcc"]')), row["max_D"]-row["max_B"])
            self.assertEqual(len(g.findall('circle[@stroke="#fff"]')), int(row["q"] == 2))
