import unittest
from invoice import calculate_total


class InvoiceTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(calculate_total(120, 3), 360)

    def test_zero_quantity(self):
        self.assertEqual(calculate_total(120, 0), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_total(0, 3), 0)

    def test_negative(self):
        for price, quantity in [(-1, 3), (120, -1)]:
            with self.subTest(price=price, quantity=quantity):
                with self.assertRaises(ValueError):
                    calculate_total(price, quantity)

    def test_invalid_types(self):
        for price, quantity in [("120", 3), (120, 3.5), (True, 3)]:
            with self.subTest(price=price, quantity=quantity):
                with self.assertRaises(TypeError):
                    calculate_total(price, quantity)


if __name__ == "__main__":
    unittest.main()
