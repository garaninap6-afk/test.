import unittest
from mortgage_logic import calculate_mortgage


class TestMortgageCalculator(unittest.TestCase):


    def test_correct_calculation(self):

        result = calculate_mortgage(1000000, 0, 10, 1)

        self.assertEqual(result['loan_body'], 1000000.0)

        self.assertAlmostEqual(result['monthly_payment'], 87915.89, places=2)

        self.assertAlmostEqual(result['total_payment'], 1054990.65, places=2)


    def test_with_down_payment(self):

        result = calculate_mortgage(5000000, 1000000, 15, 20)
        self.assertEqual(result['loan_body'], 4000000.0)


    def test_negative_values(self):
        result = calculate_mortgage(-1000, 0, 10, 5)
        self.assertIsInstance(result, str)  # Проверяем, что вернулась строка с ошибкой
        self.assertIn("все значения должны быть положительными", result)


    def test_down_payment_too_high(self):
        result = calculate_mortgage(1000000, 1500000, 10, 5)
        self.assertIsInstance(result, str)
        self.assertIn("не может быть больше или равен", result)


    def test_zero_rate(self):
        result = calculate_mortgage(1000000, 0, 0, 5)
        self.assertIsInstance(result, str)


if __name__ == '__main__':
    unittest.main()