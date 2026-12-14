"""Keep the public diagram, offline guide and stage index synchronized."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from scripts import build_review as view


class PublicGuide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs = dict(view.outputs())
        cls.page = cls.outputs[view.PAGE]
        cls.data = json.loads(re.search(r"const data=(.+);", cls.page)[1])

    def test_build(self):
        for path, body in self.outputs.items():
            self.assertEqual(body, path.read_text("utf-8"))
        self.assertNotIn("<script src", self.page)
        self.assertEqual(self.page.count("Bericht auf GitHub"),80)
        self.assertEqual([len(r["matches"]) for r in self.data["runs"][0]],
                         [int(r["status"]=="pass") for r in self.data["runs"][0]])

    def test_plot_counts(self):
        svg = ET.fromstring(self.outputs[view.PLATE])
        self.assertEqual(len(svg.findall('.//{*}circle')), 14+5+1)
        self.assertEqual(len(svg.findall(f'.//{{*}}path[@fill="{view.GOLD}"]')), 7+1+1)
        for run, count in zip(self.data["runs"],[14,5],strict=True):
            self.assertEqual(len(run),22)
            self.assertEqual(sum(r["status"]=="pass" for r in run),count)

    def test_zone_evidence(self):
        source = json.loads(view.read("05_analysis/k0_transfer.json"))
        self.assertEqual([r["zones"] for r in self.data["runs"][0]],source["rows"])
        plot = ET.fromstring(self.outputs[view.GAP_PLATE])
        self.assertIn("T = 19.538,668",list(plot.itertext()))
        self.assertIn("K0_TRANSFER_2026-12-14.md",self.page)
        self.assertIn('id="route"',self.page)

    def test_published_data(self):
        source=json.loads(view.read("05_analysis/cross_stage.json"))
        for key in ["masses","records"]:
            rows = source["masses"]["rows"] if key=="masses" else source["lineage"]["records"]
            self.assertEqual(self.data[key],rows)
        for r in self.data["masses"]:
            self.assertLess(max(abs(float(e)) for e in r["error_eV"]), 2*float(r["half_eV"]))
