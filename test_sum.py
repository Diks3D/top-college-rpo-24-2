import random
import unittest

class TestSum(unittest.TestCase):

    def test_sum_list(self):
        lists = [
            [4,2,3,1],
            [True,2,False,3,4],
            [5,15, -10, 1 , -1],
            [10],
        ]
        for i in range(4):
            test_param = lists[i]
            with self.subTest(f"subtest #{i}"):
                self.assertEqual(sum(test_param), 10, "Should be 10")

    def test_sum_list_fail(self):
        test_param = [5, 2, 3, 4]
        self.assertNotEqual(sum(test_param), 10, "Should be 10")

    def test_sum_tuple(self):
        test_param = (4, 2, 3, 1)
        self.assertEqual(sum(test_param), 10, "Should be 10")

    def test_sum_dict(self):
        test_param = {3, 2, 4, 1}
        self.assertEqual(sum(test_param), 10, "Should be 10")

if __name__ == '__main__':
    unittest.main()