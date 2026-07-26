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
        if start not in self._adjacency:
            raise KeyError(start)

        distances: dict[Vertex, float] = {start: 0}
        sequence = count()
        pending = [(0.0, next(sequence), start)]

        while pending:
            distance, _, vertex = heapq.heappop(pending)
            if distance > distances[vertex]:
                continue

            for neighbour, weight in self._adjacency[vertex].items():
                candidate = distance + weight
                if candidate < distances.get(neighbour, float("inf")):
                    distances[neighbour] = candidate
                    heapq.heappush(
                        pending,
                        (candidate, next(sequence), neighbour),
                    )

        return distances
