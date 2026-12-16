<<<<<<< HEAD
=======
import numbers
>>>>>>> 6763e3ff5c32132040c4b41ff62db5d21da78e16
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

<<<<<<< HEAD
def test_average(self):
        self.assertEqual(average([2, 4, 6, 8]), 5)
        self.assertAlmostEqual(average([1.5, 2.5, 3.5]), 2.5)
        self.assertRaises(TypeError, average, "not a list")
        self.assertRaises(ValueError, average, [])
        self.assertRaises(TypeError, average, [1, 2, "three"])

unittest.main()
=======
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

>>>>>>> 6763e3ff5c32132040c4b41ff62db5d21da78e16
