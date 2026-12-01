import unittest
from campusflow.algorithms.merge_sort import merge_sort


class MergeSortTests(unittest.TestCase):
    def test_sorts_numbers(self):
        self.assertEqual(merge_sort([8, 3, 5, 1]), [1, 3, 5, 8])

    def test_reverse(self):
        self.assertEqual(merge_sort([2, 9, 1], reverse=True), [9, 2, 1])

    def test_stability(self):
        data = [("a", 2), ("b", 1), ("c", 2)]
        self.assertEqual(merge_sort(data, key=lambda x: x[1]), [("b", 1), ("a", 2), ("c", 2)])

    def test_empty_and_single(self):
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(merge_sort([4]), [4])


if __name__ == "__main__":
    unittest.main()
