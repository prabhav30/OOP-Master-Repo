import numbers
import unittest
from number_tools import *

class TestNumberTools(unittest.TestCase):

    def test_is_even(self):
        # Test even integer
        self.assertEqual(is_even(10), True)
        # Test odd integer
        self.assertEqual(is_even(7), False)
        # Test zero
        self.assertEqual(is_even(0), True)
        # Test errors
        self.assertRaises(TypeError, is_even, 3.5)

    def average(numbers):
    
        if not isinstance(numbers, list):
            raise TypeError("Argument must be a list.")

        if len(numbers) == 0:
            raise ValueError("List must not be empty.")

        for n in numbers:
            if not isinstance(n, (int, float)):
                raise TypeError("All items must be int or float.")

        return sum(numbers) / len(numbers)

if __name__ == '__main__':
    unittest.main()

