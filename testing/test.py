import unittest

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 5)

if __name__ == "__main__":
    unittest.main()




## the test results show that the function determines if the sum of the data list is correct.
## self.assertEqual checks if the result is correct.
## if the result is not correct, the test will show an AssertionError, explicitly state a failure,
## and show the expected result.