import unittest

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

if __name__ == "__main_":
    unittest.main()



#The test is checking if the sum function can correctly sum a list of integers. 
#If the test passes, it means that the sum function is working.
#If the test fails, it means that there is a problem with the sum function.
#