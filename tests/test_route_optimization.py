import unittest
from campusflow.algorithms.route_optimization import (
    nearest_neighbour_route, route_length, two_opt
)


class RouteTests(unittest.TestCase):
    def setUp(self):
        self.distances = {
            "A": {"A": 0, "B": 1, "C": 5, "D": 4},
            "B": {"A": 1, "B": 0, "C": 4, "D": 5},
            "C": {"A": 5, "B": 4, "C": 0, "D": 1},
            "D": {"A": 4, "B": 5, "C": 1, "D": 0},
        }

    def test_nearest_neighbour_visits_every_stop(self):
        route = nearest_neighbour_route(["A", "B", "C", "D"], self.distances, "A")
        self.assertEqual(route[0], "A")
        self.assertEqual(set(route), {"A", "B", "C", "D"})

    def test_two_opt_does_not_worsen_tour(self):
        route = ["A", "B", "C", "D"]
        improved = two_opt(route, self.distances)
        self.assertLessEqual(route_length(improved, self.distances),
                             route_length(route, self.distances))

    def test_single_stop(self):
        self.assertEqual(nearest_neighbour_route(["A"], self.distances, "A"), ["A"])


if __name__ == "__main__":
    unittest.main()
