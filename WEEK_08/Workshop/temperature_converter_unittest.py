import unittest
from temperature_converter import *

class TestConverter(unittest.TestCase):

    def test_fahrenheit_to_celsius(self):
        # Test freezing temperature
        self.assertEqual(f_to_c(32), 0)
        # Test boiling temperature
        self.assertEqual(f_to_c(212), 100)
        # Test float
        self.assertAlmostEqual(f_to_c(31.0), -0.5555555555)
        # Test errors
        self.assertRaises(TypeError, f_to_c, 'freezing')

<<<<<<< HEAD
    def test_celsius_to_fahrenheit(self):
        # Test freezing and boiling points, a float, and invalid input.
        self.assertEqual(c_to_f(0), 32)
        self.assertEqual(c_to_f(100), 212)
        self.assertAlmostEqual(c_to_f(-0.5555555555), 31.0)
        self.assertRaises(TypeError, c_to_f, 'freezing')

=======

def test_celsius_to_fahrenheit(self):
    # Test freezing
    self.assertEqual(c_to_f(0), 32)
    # Test boiling
    self.assertEqual(c_to_f(100), 212)
    # Test negative
    self.assertAlmostEqual(c_to_f(-0.5555555555), 31.0)
    # Test error
    self.assertRaises(TypeError, c_to_f, 'freezing')
>>>>>>> 6763e3ff5c32132040c4b41ff62db5d21da78e16

unittest.main()