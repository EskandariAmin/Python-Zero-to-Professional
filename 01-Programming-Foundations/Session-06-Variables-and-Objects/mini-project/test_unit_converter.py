import unittest
from unit_converter import calculate, convert_length


class ConverterTests(unittest.TestCase):
    def test_metre(self):
        self.assertEqual(convert_length(3, "m"), 300)

    def test_centimetre_and_zero(self):
        self.assertEqual(convert_length(7, "cm"), 7)
        self.assertEqual(convert_length(0, "m"), 0)

    def test_bad_length(self):
        for value, unit in [(True, "m"), (-1, "m"), (1, "km"), (1.5, "m")]:
            with self.subTest(value=value, unit=unit), self.assertRaises((TypeError, ValueError)):
                convert_length(value, unit)

    def test_calculator(self):
        self.assertEqual(calculate(3, 4, "add"), 7)
        self.assertEqual(calculate(3, 4, "subtract"), -1)
        self.assertEqual(calculate(3, 4, "multiply"), 12)

    def test_bad_operation(self):
        with self.assertRaises(ValueError):
            calculate(3, 4, "divide")
        with self.assertRaises(TypeError):
            calculate(True, 4, "add")
