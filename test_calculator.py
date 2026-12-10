import unittest

from calculator import apply_discount, calculate_average


class ApplyDiscountTests(unittest.TestCase):
    def test_basic_discount(self):
        self.assertEqual(apply_discount(100, 20), 80.0)

    def test_zero_and_full_discount(self):
        self.assertEqual(apply_discount(50, 0), 50.0)
        self.assertEqual(apply_discount(50, 100), 0.0)

    def test_rejects_discount_out_of_range(self):
        for bad in (-1, 101, 150, float("nan")):
            with self.subTest(discount=bad):
                with self.assertRaises(ValueError):
                    apply_discount(100, bad)

    def test_rejects_negative_or_nan_price(self):
        for bad in (-10, float("nan")):
            with self.subTest(price=bad):
                with self.assertRaises(ValueError):
                    apply_discount(bad, 20)


class CalculateAverageTests(unittest.TestCase):
    def test_whole_number_mean(self):
        result = calculate_average([70, 75, 80])
        self.assertEqual(result, 75.0)
        self.assertIsInstance(result, float)

    def test_fractional_mean_is_not_truncated(self):
        self.assertAlmostEqual(calculate_average([70, 75, 85]), 76.6666667, places=6)

    def test_negative_values(self):
        self.assertEqual(calculate_average([-1, -2]), -1.5)

    def test_accepts_generator(self):
        self.assertEqual(calculate_average(s for s in [1, 2, 3]), 2.0)

    def test_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_average([])


if __name__ == "__main__":
    unittest.main()
