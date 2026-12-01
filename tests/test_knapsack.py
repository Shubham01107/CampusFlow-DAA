import unittest
from campusflow.algorithms.knapsack import KnapsackItem, solve_knapsack


class KnapsackTests(unittest.TestCase):
    def test_optimal_selection(self):
        items = [KnapsackItem("A", 4, 10), KnapsackItem("B", 3, 8), KnapsackItem("C", 2, 5)]
        result = solve_knapsack(items, 5)
        self.assertEqual(result.total_value, 13)
        self.assertEqual(result.total_weight, 5)
        self.assertEqual({x.name for x in result.selected_items}, {"B", "C"})

    def test_capacity_zero(self):
        result = solve_knapsack([KnapsackItem("A", 1, 5)], 0)
        self.assertEqual(result.total_value, 0)
        self.assertEqual(result.selected_items, [])

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            solve_knapsack([], -1)


if __name__ == "__main__":
    unittest.main()
