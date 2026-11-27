import unittest
from data_lab import integer_report, text_report


class IntegerTests(unittest.TestCase):
    def test_unsigned_boundaries(self):
        self.assertEqual(integer_report(0)['binary'], '00000000')
        self.assertEqual(integer_report(255)['hex'], 'ff')

    def test_signed_boundaries(self):
        self.assertEqual(integer_report(-128, signed=True)['hex'], '80')
        self.assertEqual(integer_report(127, signed=True)['hex'], '7f')

    def test_negative_interpretation(self):
        report = integer_report(-5, signed=True)
        self.assertEqual(report['binary'], '11111011')
        self.assertEqual(report['unsigned_value'], 251)
        self.assertEqual(report['signed_value'], -5)

    def test_overflow(self):
        for number, signed in [(256, False), (-1, False), (128, True), (-129, True)]:
            with self.subTest(number=number, signed=signed):
                with self.assertRaises(ValueError):
                    integer_report(number, signed=signed)

    def test_byte_order(self):
        report = integer_report(0x1234, 16)
        self.assertEqual(report['big_endian'], '1234')
        self.assertEqual(report['little_endian'], '3412')

    def test_invalid_width_type(self):
        for width in (0, 7, 8.0, 128):
            with self.subTest(width=width):
                with self.assertRaises(ValueError):
                    integer_report(1, width)
        with self.assertRaises(ValueError):
            integer_report(True)


class TextTests(unittest.TestCase):
    def test_persian(self):
        report = text_report('سلام')
        self.assertEqual(report['code_points'], 4)
        self.assertEqual(report['utf8_bytes'], 8)
        self.assertEqual(report['utf8_hex'], 'd8b3d984d8a7d985')
        self.assertTrue(report['round_trip'])

    def test_mixed(self):
        self.assertEqual(text_report('Aس😀')['utf8_bytes'], 7)

    def test_empty(self):
        self.assertEqual(text_report('')['utf8_bytes'], 0)

    def test_limit(self):
        with self.assertRaises(ValueError):
            text_report('x' * 4097)

    def test_invalid_surrogate(self):
        with self.assertRaises(UnicodeEncodeError):
            text_report(chr(0xd800))


if __name__ == '__main__':
    unittest.main()
