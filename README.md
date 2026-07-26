# Python Algorithms Toolkit

A small, dependency-free Python package that implements graph traversal,
shortest paths and probabilistic membership testing. The repository focuses on
readable implementations with tests that document the public behaviour.

## Included algorithms

- an undirected adjacency-list graph with breadth-first and depth-first traversal
- Dijkstra shortest-path distances for non-negative weighted graphs
- a Bloom filter with configurable capacity and false-positive rate

## Quick start

Python 3.11 or newer is required. Clone the repository, then run:

```bash
python3 -m unittest discover -v
```

No third-party runtime packages are needed.

```python
from algorithm_toolkit import BloomFilter, WeightedGraph

graph = WeightedGraph[str]()
graph.add_edge("Brisbane", "Sydney", 917)
graph.add_edge("Sydney", "Melbourne", 878)

print(graph.shortest_distances("Brisbane"))
# {'Brisbane': 0, 'Sydney': 917, 'Melbourne': 1795}

visited = BloomFilter(expected_items=100)
visited.add("Brisbane")
print("Brisbane" in visited)
# True
```

## Design notes

`WeightedGraph` preserves insertion order during traversal, accepts only finite
non-negative edge weights and raises `KeyError` when the starting vertex does
not exist.

`BloomFilter` uses BLAKE2b-derived double hashing. Membership checks can return
false positives, as expected for this data structure. Values that were added
will not return false negatives while the filter remains unchanged. `len()`
reports additions rather than an exact count of distinct values.

## Scope

This is an educational implementation intended for exploration and portfolio
demonstration. It is not a replacement for mature graph-processing or
probabilistic data-structure libraries.

Released under the [MIT License](LICENSE).
