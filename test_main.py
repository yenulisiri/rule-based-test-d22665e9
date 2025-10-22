import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_positive_and_negative_numbers(self):
        result = self.calculator.add(5.0, -2.5)
        self.assertEqual(result, 2.5)
        self.assertEqual(self.calculator.getResult(), 2.5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -10.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative_numbers(self):
        result = self.calculator.multiply(3.0, -2.0)
        self.assertEqual(result, -6.0)
        self.assertEqual(self.calculator.getResult(), -6.0)

    def test_divide_valid_quotient(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Error: Cannot divide by zero.")
    
    def test_get_result(self):
        self.calculator.add(5, 5)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_clear_result(self):
        self.calculator.add(5, 5)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)
        
    def test_init_with_default_result(self):
        calc = Calculator()
        self.assertEqual(calc.result, 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator  # Setting calculator object

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_add_operation(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Result: 10.0 + 5.0 = 15.00", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtract_operation(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Result: 10.0 - 5.0 = 5.00", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiply_operation(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Result: 10.0 * 5.0 = 50.00", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_operation(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Result: 10.0 / 2.0 = 5.00", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_by_zero_error(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Operation Error: Error: Cannot divide by zero.", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear_operation(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Calculator state cleared.", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_input_number(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', return_value='3.14')
    def test_get_number_input_valid(self, input_mock):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 3.14)

    @patch('builtins.input', side_effect=['abc', '3.14'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_get_number_input_invalid_then_valid(self, stdout_mock, input_mock):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 3.14)
        self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_arithmetic_operation_precision(self, stdout_mock, input_mock):
        self.ui.calculator.add = MagicMock(return_value=15.000000001)
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("Result: 10.0 + 5.0 = 15.00", output)

if __name__ == '__main__':
    unittest.main()