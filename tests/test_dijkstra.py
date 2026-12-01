import unittest
from campusflow.algorithms.dijkstra import dijkstra, reconstruct_path


class DijkstraTests(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "A": {"B": 4, "C": 1},
            "B": {"A": 4, "C": 2, "D": 1},
            "C": {"A": 1, "B": 2, "D": 5},
            "D": {"B": 1, "C": 5},
        }

    def test_shortest_distances(self):
        distances, previous = dijkstra(self.graph, "A")
        self.assertEqual(distances["D"], 4)
        self.assertEqual(reconstruct_path(previous, "D"), ["A", "C", "B", "D"])

    def test_negative_edge_rejected(self):
        with self.assertRaises(ValueError):
            dijkstra({"A": {"B": -2}, "B": {}}, "A")

    def test_unknown_source(self):
        with self.assertRaises(KeyError):
            dijkstra(self.graph, "Z")


if __name__ == "__main__":
    unittest.main()
