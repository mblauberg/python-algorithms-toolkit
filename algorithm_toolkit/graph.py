"""Weighted graph traversal and shortest-path algorithms."""

from collections import deque
from collections.abc import Hashable
import heapq
from itertools import count
import math
from typing import Generic, TypeVar


Vertex = TypeVar("Vertex", bound=Hashable)


class WeightedGraph(Generic[Vertex]):
    """An undirected adjacency-list graph with non-negative edge weights."""

    def __init__(self) -> None:
        self._adjacency: dict[Vertex, dict[Vertex, float]] = {}

    def add_edge(self, source: Vertex, target: Vertex, weight: float = 1) -> None:
        """Add or replace an undirected edge."""
        if not math.isfinite(weight) or weight < 0:
            raise ValueError("edge weights must be finite and non-negative")
        self._adjacency.setdefault(source, {})[target] = weight
        self._adjacency.setdefault(target, {})[source] = weight

    def breadth_first(self, start: Vertex) -> list[Vertex]:
        """Return reachable vertices in breadth-first order."""
        if start not in self._adjacency:
            raise KeyError(start)

        discovered = {start}
        pending = deque([start])
        order: list[Vertex] = []

        while pending:
            vertex = pending.popleft()
            order.append(vertex)
            for neighbour in self._adjacency[vertex]:
                if neighbour not in discovered:
                    discovered.add(neighbour)
                    pending.append(neighbour)

        return order

    def depth_first(self, start: Vertex) -> list[Vertex]:
        """Return reachable vertices in depth-first order."""
        if start not in self._adjacency:
            raise KeyError(start)

        discovered: set[Vertex] = set()
        pending = [start]
        order: list[Vertex] = []

        while pending:
            vertex = pending.pop()
            if vertex in discovered:
                continue
            discovered.add(vertex)
            order.append(vertex)
            pending.extend(
                reversed(
                    [
                        neighbour
                        for neighbour in self._adjacency[vertex]
                        if neighbour not in discovered
                    ]
                )
            )

        return order

    def shortest_distances(self, start: Vertex) -> dict[Vertex, float]:
        """Return Dijkstra distances from ``start`` to reachable vertices."""
        distances, _, overflowed = self._shortest_routes(start)
        if overflowed:
            raise OverflowError("path weight exceeds the finite numeric range")
        return distances

    def shortest_path(self, start: Vertex, goal: Vertex) -> list[Vertex]:
        """Return one lowest-weight route from ``start`` to ``goal``."""
        if goal not in self._adjacency:
            raise KeyError(goal)
        distances, predecessors, overflowed = self._shortest_routes(start)
        if goal not in distances:
            if overflowed and self._is_reachable(start, goal):
                raise OverflowError("path weight exceeds the finite numeric range")
            return []

        path = [goal]
        while path[-1] != start:
            path.append(predecessors[path[-1]])
        path.reverse()
        return path

    def _shortest_routes(
        self, start: Vertex
    ) -> tuple[dict[Vertex, float], dict[Vertex, Vertex], set[Vertex]]:
        if start not in self._adjacency:
            raise KeyError(start)

        distances: dict[Vertex, float] = {start: 0}
        predecessors: dict[Vertex, Vertex] = {}
        overflowed: set[Vertex] = set()
        sequence = count()
        pending = [(0, next(sequence), start)]

        while pending:
            distance, _, vertex = heapq.heappop(pending)
            if distance > distances[vertex]:
                continue

            for neighbour, weight in self._adjacency[vertex].items():
                candidate = distance + weight
                if not math.isfinite(candidate):
                    if neighbour not in distances:
                        overflowed.add(neighbour)
                    continue
                if candidate < distances.get(neighbour, float("inf")):
                    distances[neighbour] = candidate
                    predecessors[neighbour] = vertex
                    overflowed.discard(neighbour)
                    heapq.heappush(
                        pending,
                        (candidate, next(sequence), neighbour),
                    )

        return distances, predecessors, overflowed

    def _is_reachable(self, start: Vertex, goal: Vertex) -> bool:
        discovered = {start}
        pending = [start]
        while pending:
            vertex = pending.pop()
            if vertex == goal:
                return True
            for neighbour in self._adjacency[vertex]:
                if neighbour not in discovered:
                    discovered.add(neighbour)
                    pending.append(neighbour)
        return False
