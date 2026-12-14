"""Protect the case assignments, scale diagnostic and structure outcomes."""

from decimal import Decimal as D
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from audit_book_wz import calculate


class BookWZTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = calculate(80)
        cls.printed = cls.result['profiles']['printed_pair']['rows']

    def test_fixed_orders_and_selection_at_two_precisions(self):
        high = calculate(110)
        self.assertEqual([r['resonance']['N'] for r in self.printed], [6815, 6823, 8091, 11366])
        self.assertEqual([r['resonance']['integers'] for r in self.printed],
                         [[76, 77, 138, 2], [76, 77, 142, 0], [79, 37, 11, 2], [79, 37, 0, 0]])
        for name, low_profile in self.result['profiles'].items():
            for low, upper in zip(low_profile['rows'], high['profiles'][name]['rows'], strict=True):
                for field in ('ground', 'resonance'):
                    self.assertEqual(low[field]['integers'], upper[field]['integers'])
                    self.assertLess(abs(D(low[field]['mass_MeV']) - D(upper[field]['mass_MeV'])), D('1e-60'))

    def test_ground_state_forward_selection_and_structure(self):
        self.assertEqual([r['ground_occupations_match'] for r in self.printed], [False, False, True, True])
        self.assertEqual([r['resonance']['beta_107a'][1] for r in self.printed], [-3662, -4224, 1303, 1369])
        self.assertEqual([r['resonance']['capped'] for r in self.printed], [False, False, False, True])

    def test_archive_scale_accounts_for_bulk_without_exact_reproduction(self):
        self.assertLess(D(self.result['archive_step_keV']), D(self.result['book_step_print_bounds_keV'][0]))
        self.assertLess(abs(D(self.result['h015_step_keV']) - D(self.result['archive_step_keV'])), D('0.000005'))
        self.assertFalse(self.result['profiles']['printed_pair']['common_step_interval_nonempty'])
        for row in self.printed:
            self.assertTrue(D('2.0') < D(row['resonance_difference_MeV']) < D('2.5'))
            self.assertTrue(D('0.005') < abs(D(row['archive_scale_difference_MeV'])) < D('0.04'))
            control = D(row['archive_scale_with_printed_ground_occupations_difference_MeV'])
            self.assertLess(abs(control), D('0.0001'))
