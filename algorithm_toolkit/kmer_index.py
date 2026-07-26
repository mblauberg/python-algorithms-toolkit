"""Index fixed-length sequence fragments for frequency queries."""

from bisect import bisect_left, bisect_right
from collections.abc import Iterable
from heapq import merge
from itertools import groupby


class KmerIndex:
    """A sorted index of fixed-length substrings, including duplicates."""

    def __init__(self, k: int) -> None:
        if k <= 0:
            raise ValueError("k must be positive")
        self.k = k
        self._kmers: list[str] = []

    def add_sequence(self, sequence: str) -> None:
        """Index every overlapping length-``k`` window in ``sequence``."""
        if not isinstance(sequence, str) or any(base not in "ACGT" for base in sequence):
            raise ValueError("sequences must contain only A, C, G and T")
        self.add_all(
            sequence[index : index + self.k]
            for index in range(len(sequence) - self.k + 1)
        )

    def add_all(self, kmers: Iterable[str]) -> None:
        """Add a collection of fragments to the index."""
        additions = list(kmers)
        for kmer in additions:
            self._validate(kmer)
        additions.sort()
        self._kmers = list(merge(self._kmers, additions))

    def remove_all(self, kmers: Iterable[str]) -> int:
        """Remove every occurrence of the selected fragments."""
        selected = set(kmers)
        for kmer in selected:
            self._validate(kmer)
        retained = [kmer for kmer in self._kmers if kmer not in selected]
        removed = len(self._kmers) - len(retained)
        self._kmers = retained
        return removed

    def count(self, kmer: str) -> int:
        """Return the number of indexed occurrences of ``kmer``."""
        self._validate(kmer)
        return bisect_right(self._kmers, kmer) - bisect_left(self._kmers, kmer)

    def frequent(self, minimum_count: int) -> list[str]:
        """Return sorted distinct fragments occurring at least ``minimum_count`` times."""
        if minimum_count <= 0:
            raise ValueError("minimum_count must be positive")
        return [
            kmer
            for kmer, occurrences in groupby(self._kmers)
            if sum(1 for _ in occurrences) >= minimum_count
        ]

    def overlap_count(self, kmer: str, overlap: int | None = None) -> int:
        """Count fragments whose prefix matches ``kmer``'s suffix."""
        self._validate(kmer)
        if overlap is None:
            overlap = min(2, self.k)
        if not 1 <= overlap <= self.k:
            raise ValueError("overlap must be between one and k")
        prefix = kmer[-overlap:]
        remaining = self.k - overlap
        lower = prefix + ("A" * remaining)
        upper = prefix + ("T" * remaining)
        return bisect_right(self._kmers, upper) - bisect_left(self._kmers, lower)

    def __len__(self) -> int:
        """Return the total number of indexed fragments."""
        return len(self._kmers)

    def _validate(self, kmer: str) -> None:
        if (
            not isinstance(kmer, str)
            or len(kmer) != self.k
            or any(base not in "ACGT" for base in kmer)
        ):
            raise ValueError(
                f"k-mers must be length-{self.k} strings containing only A, C, G and T"
            )
