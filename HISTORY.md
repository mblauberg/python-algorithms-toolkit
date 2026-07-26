# Project history

Python Algorithms Toolkit consolidates and independently normalises algorithms
that Michael Blauberg originally developed while studying data structures and
algorithms in 2024.

The current package is intentionally organised as a small library rather than
as a collection of exercises:

- `WeightedGraph` replaces an older specialised graph and pathfinding API with
  one typed, tested interface.
- `BloomFilter` replaces an older implementation with deterministic BLAKE2b
  hashing and standard-library storage.
- `KmerIndex` redesigns earlier sequence-indexing work around Python's sorted
  collections, fixes duplicate counting and removal, and adds explicit input
  validation and a domain-oriented overlap query.

The original Git histories remain preserved in verified local Git bundles.
They are not attached to this public repository because their initial commits
also contained supplied scaffolding, instructions, tests and fixtures that
were not authored by Michael. This separation preserves authorship and licence
boundaries without losing the original development record.

The MIT License applies to the files in the current public project.
