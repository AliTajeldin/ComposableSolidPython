import unittest
from csp.units import inch_to_mm, inch_to_mm3

class TestUnits(unittest.TestCase):
    def test_inch_to_mm(self):
        self.assertAlmostEqual(inch_to_mm(1.0), 25.4)
        self.assertAlmostEqual(inch_to_mm(0.5), 12.7)
        self.assertAlmostEqual(inch_to_mm(2.5), 63.5)

    def test_inch_to_mm3(self):
        self.assertEqual(inch_to_mm3((1.0, 0.5, 2.5)), (25.4, 12.7, 63.5))

if __name__ == "__main__":
    unittest.main()
