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

    def test_shortest_path_reconstructs_the_route_or_returns_empty(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B", 8)
        graph.add_edge("A", "C", 2)
        graph.add_edge("C", "B", 3)
        graph.add_edge("B", "D", 1)
        graph.add_edge("X", "Y", 1)

        self.assertEqual(graph.shortest_path("A", "D"), ["A", "C", "B", "D"])
        self.assertEqual(graph.shortest_path("A", "X"), [])

    def test_replacing_an_edge_updates_the_shortest_distance(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B", 8)
        graph.add_edge("A", "B", 3)

        self.assertEqual(graph.shortest_distances("A"), {"A": 0, "B": 3})

    def test_unknown_start_and_goal_vertices_are_rejected(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B")

        with self.assertRaises(KeyError):
            graph.breadth_first("missing")
        with self.assertRaises(KeyError):
            graph.depth_first("missing")
        with self.assertRaises(KeyError):
            graph.shortest_distances("missing")
        with self.assertRaises(KeyError):
            graph.shortest_path("A", "missing")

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

    def test_path_weight_overflow_is_reported(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B", 1e308)
        graph.add_edge("B", "C", 1e308)

        with self.assertRaisesRegex(OverflowError, "finite numeric range"):
            graph.shortest_path("A", "C")

    def test_large_finite_edge_does_not_overflow_on_backtracking(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B", 1e308)

        self.assertEqual(graph.shortest_distances("A"), {"A": 0, "B": 1e308})
        self.assertEqual(graph.shortest_path("A", "B"), ["A", "B"])

    def test_overflow_candidate_defers_to_a_finite_alternative(self) -> None:
        graph = WeightedGraph[str]()
        graph.add_edge("A", "B", 1e308)
        graph.add_edge("A", "D", 1e308)
        graph.add_edge("B", "C", 1e308)
        graph.add_edge("D", "C", 0)

        self.assertEqual(graph.shortest_path("A", "C"), ["A", "D", "C"])


if __name__ == "__main__":
    unittest.main()
