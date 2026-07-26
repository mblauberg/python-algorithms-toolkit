# Python Algorithms Toolkit

[![Tests](https://github.com/mblauberg/python-algorithms-toolkit/actions/workflows/test.yml/badge.svg)](https://github.com/mblauberg/python-algorithms-toolkit/actions/workflows/test.yml)

A small, dependency-free Python package for graph traversal, shortest paths,
probabilistic membership testing and fixed-length DNA sequence indexing. The
repository focuses on readable implementations with tests that document the
public behaviour.

## Included algorithms

- an undirected adjacency-list graph with breadth-first and depth-first traversal
- Dijkstra shortest-path distances for non-negative weighted graphs
- a Bloom filter with configurable capacity and false-positive rate
- a sorted k-mer index with frequency, deletion and sequence-overlap queries

## Quick start

Python 3.11 or newer is required. Clone the repository, then run:

```bash
python3 -m unittest discover -v
```

No third-party runtime packages are needed.

```python
from algorithm_toolkit import BloomFilter, KmerIndex, WeightedGraph

graph = WeightedGraph[str]()
graph.add_edge("Brisbane", "Sydney", 917)
graph.add_edge("Sydney", "Melbourne", 878)

print(graph.shortest_distances("Brisbane"))
# {'Brisbane': 0, 'Sydney': 917, 'Melbourne': 1795}

print(graph.shortest_path("Brisbane", "Melbourne"))
# ['Brisbane', 'Sydney', 'Melbourne']

visited = BloomFilter(expected_items=100)
visited.add("Brisbane")
print("Brisbane" in visited)
# True

kmers = KmerIndex(k=3)
kmers.add_sequence("ATATAT")
print(kmers.count("ATA"))
# 2
```

## Design notes

`WeightedGraph` preserves insertion order during traversal, accepts only finite
non-negative edge weights and raises `KeyError` when a requested vertex does
not exist. `shortest_path()` reconstructs one lowest-weight route and returns
an empty list when both vertices exist but are disconnected.

`BloomFilter` uses BLAKE2b-derived double hashing. Membership checks can return
false positives, as expected for this data structure. Values that were added
will not return false negatives while the filter remains unchanged. `len()`
reports additions rather than an exact count of distinct values.

`KmerIndex` accepts uppercase DNA sequences (`A`, `C`, `G` and `T`), stores
duplicate fragments in lexical order, and uses binary-search bounds for count
and overlap queries. Batch removal deletes every occurrence of each selected
fragment.

## Scope

This is an educational implementation intended for exploration and portfolio
demonstration. It is not a replacement for mature graph-processing or
probabilistic data-structure libraries.

See the [project history](HISTORY.md) for design evolution and provenance.
Released under the [MIT License](LICENSE).
