import unittest

from algorithm_toolkit.graph import WeightedGraph


class WeightedGraphTests(unittest.TestCase):
    def test_breadth_first_visits_each_reachable_vertex_by_layer(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B", 4)
        graph.add_edge("A", "C", 1)
        graph.add_edge("B", "D", 2)
        graph.add_edge("C", "E", 3)

        self.assertEqual(graph.breadth_first("A"), ["A", "B", "C", "D", "E"])

    def test_depth_first_follows_each_branch_before_backtracking(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        graph.add_edge("C", "E")

        self.assertEqual(graph.depth_first("A"), ["A", "B", "D", "C", "E"])

    def test_shortest_distances_choose_the_lowest_weighted_routes(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B", 8)
        graph.add_edge("A", "C", 2)
        graph.add_edge("C", "B", 3)
        graph.add_edge("B", "D", 1)
        graph.add_edge("C", "D", 9)

        self.assertEqual(
            graph.shortest_distances("A"),
            {"A": 0, "B": 5, "C": 2, "D": 6},
        )

    def test_negative_edge_weights_are_rejected(self) -> None:
        graph = WeightedGraph[str]()

        with self.assertRaisesRegex(ValueError, "finite and non-negative"):
            graph.add_edge("A", "B", -1)

    def test_non_finite_edge_weights_are_rejected(self) -> None:
        graph = WeightedGraph[str]()

        for weight in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(weight=weight):
                with self.assertRaisesRegex(ValueError, "finite and non-negative"):
                    graph.add_edge("A", "B", weight)


if __name__ == "__main__":
    unittest.main()
