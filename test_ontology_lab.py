import unittest
from fractions import Fraction

import ontology_lab as ol


class TestOntology(unittest.TestCase):
    def test_census_slots(self):
        self.assertEqual(ol.MODELS_SOP + ol.MODELS_TAU2
                         + ol.AGENTS_JIRA + ol.AGENTS_APPROVAL, 28)

    def test_width_compression(self):
        self.assertEqual(ol.range_width(ol.VIOL_BEFORE), Fraction(353, 10))
        self.assertEqual(ol.range_width(ol.VIOL_AFTER), Fraction(11, 10))
        self.assertAlmostEqual(float(ol.width_compression()), 32.0909, places=4)

    def test_max_min_ratios(self):
        self.assertAlmostEqual(float(ol.max_min_ratio(ol.VIOL_BEFORE)),
                               11.3824, places=4)
        self.assertAlmostEqual(float(ol.max_min_ratio(ol.VIOL_AFTER)),
                               2.8333, places=4)

    def test_pairing_free_bounds(self):
        low_drop, high_drop = ol.pairing_free_bounds()
        self.assertEqual(low_drop, Fraction(17, 10))
        # model thấp nhất vẫn giảm >= 50% tương đối dù ghép cặp xấu nhất
        self.assertEqual(low_drop / ol.VIOL_BEFORE[0], Fraction(1, 2))
        self.assertEqual(high_drop, (Fraction(37), Fraction(381, 10)))

    def test_min_common_denominator(self):
        n, hits = ol.min_common_denominator()
        self.assertEqual(n, 349)
        self.assertEqual(hits, [[12], [135], [2], [6]])
        self.assertEqual(17 * n, 5933)

    def test_no_smaller_common_denominator(self):
        targets = ol.VIOL_BEFORE + ol.VIOL_AFTER
        for n in range(1, 349):
            self.assertFalse(all(ol.counts_rounding_to(n, t)
                                 for t in targets))

    def test_differ_count_unique(self):
        self.assertEqual(ol.differ_count(), [59])
        self.assertAlmostEqual(100 * 59 / 207, 28.5024, places=4)

    def test_differ_wilson(self):
        lo, hi = ol.wilson(59, 207)
        self.assertAlmostEqual(lo * 100, 22.79, places=2)
        self.assertAlmostEqual(hi * 100, 35.00, places=2)

    def test_wrong_package_rate(self):
        self.assertAlmostEqual(float(ol.wrong_package_rate()) * 100,
                               10.4730, places=4)
        lo, hi = ol.wilson(31, 296)
        self.assertAlmostEqual(lo * 100, 7.48, places=2)
        self.assertAlmostEqual(hi * 100, 14.48, places=2)

    def test_kappa_gap_closed(self):
        self.assertEqual(ol.kappa_gap_closed(), Fraction(55, 73))
        self.assertAlmostEqual(float(ol.kappa_gap_closed()) * 100,
                               75.3425, places=4)

    def test_kappa_depends_on_marginals(self):
        # cùng kappa 0,82: p_e=0,2 -> p_o 85,6%; p_e=0,8 -> p_o 96,4%
        self.assertEqual(
            ol.kappa_observed_agreement(ol.KAPPA_AFTER, Fraction(1, 5)),
            Fraction(856, 1000))
        self.assertEqual(
            ol.kappa_observed_agreement(ol.KAPPA_AFTER, Fraction(4, 5)),
            Fraction(964, 1000))

    def test_jira_pairs(self):
        self.assertEqual(ol.jira_pair_comparisons(), 1200)

    def test_uncovered_share_table(self):
        # residual 1,7% với vi phạm ngoài rule 3,4% -> nửa case không rule
        self.assertEqual(ol.uncovered_share(Fraction(17, 10),
                                            Fraction(34, 10)),
                         Fraction(1, 2))
        self.assertAlmostEqual(
            float(ol.uncovered_share(Fraction(6, 10), Fraction(387, 10))),
            0.0155, places=4)

    def test_residual_not_zero(self):
        # core xác định nhưng vi phạm dư vẫn > 0 ở mọi model
        self.assertGreater(ol.VIOL_AFTER[0], 0)


if __name__ == "__main__":
    unittest.main()
