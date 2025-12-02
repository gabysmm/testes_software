import unittest
from fizzbuzz import fizzbuzz


class TestFizzBuzz(unittest.TestCase):
    def test_first_fizz(self):
        self.assertEqual(fizzbuzz(1), "1")
        self.assertEqual(fizzbuzz(2), "2")
        self.assertEqual(fizzbuzz(3), "Fizz")

    def test_first_buzz(self):
        self.assertEqual(fizzbuzz(4), "4")
        self.assertEqual(fizzbuzz(5), "Buzz")

    def test_more_numbers(self):
        self.assertEqual(fizzbuzz(6), "Fizz")
        self.assertEqual(fizzbuzz(7), "7")
        self.assertEqual(fizzbuzz(8), "8")
        self.assertEqual(fizzbuzz(9), "Fizz")
        self.assertEqual(fizzbuzz(10), "Buzz")
        self.assertEqual(fizzbuzz(11), "11")
        self.assertEqual(fizzbuzz(12), "Fizz")
        self.assertEqual(fizzbuzz(13), "13")
        self.assertEqual(fizzbuzz(14), "14")
        self.assertEqual(fizzbuzz(15), "FizzBuzz")  

if __name__ == '__main__':
    unittest.main()