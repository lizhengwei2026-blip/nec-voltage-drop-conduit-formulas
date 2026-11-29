import unittest
from nec_formulas import calc_voltage_drop, watts_to_amps

class TestNecFormulas(unittest.TestCase):
    def test_vdrop_12awg(self):
        r = calc_voltage_drop(20, 100, "12", 120, 1)
        self.assertAlmostEqual(r["voltage_drop_v"], 7.72, places=2)
        self.assertFalse(r["nec_branch_ok"])

    def test_watts_to_amps(self):
        self.assertEqual(watts_to_amps(4000, 240, 1.0, 1), 16.67)

if __name__ == "__main__":
    unittest.main()
