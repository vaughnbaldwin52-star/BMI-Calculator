import unittest

from BMI import bmi_category, calculate_bmi
from unit_converter import UnitConversionError, convert


class UnitConverterTests(unittest.TestCase):
    def test_converts_length_units(self):
        self.assertAlmostEqual(convert(6, "ft", "m"), 1.8288)
        self.assertAlmostEqual(convert(72, "inches", "feet"), 6)
        self.assertAlmostEqual(convert(180, "cm", "m"), 1.8)

    def test_converts_mass_units(self):
        self.assertAlmostEqual(convert(150, "lb", "kg"), 68.0388555)
        self.assertAlmostEqual(convert(16, "oz", "lb"), 1)
        self.assertAlmostEqual(convert(1000, "g", "kg"), 1)

    def test_accepts_case_and_whitespace(self):
        self.assertAlmostEqual(convert(1, " Feet ", "INCHES"), 12)

    def test_rejects_unknown_units(self):
        with self.assertRaises(UnitConversionError):
            convert(1, "stone", "kg")

    def test_rejects_incompatible_unit_types(self):
        with self.assertRaises(UnitConversionError):
            convert(1, "ft", "kg")


class BMITests(unittest.TestCase):
    def test_calculates_bmi_from_imperial_inputs(self):
        self.assertAlmostEqual(calculate_bmi(6, 180), 24.41, places=2)

    def test_classifies_bmi_ranges(self):
        self.assertEqual(bmi_category(18.4), "underweight")
        self.assertEqual(bmi_category(18.5), "normal weight")
        self.assertEqual(bmi_category(25), "overweight")
        self.assertEqual(bmi_category(30), "obese")


if __name__ == "__main__":
    unittest.main()
