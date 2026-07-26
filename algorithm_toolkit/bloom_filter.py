"""A compact probabilistic membership filter."""

import hashlib
import math
from collections.abc import Iterator


class BloomFilter:
    """A Bloom filter for UTF-8 strings.

    Membership tests may return false positives but never false negatives for
    values added to the filter.
    """

    def __init__(self, expected_items: int, false_positive_rate: float = 0.01) -> None:
        if expected_items <= 0:
            raise ValueError("expected_items must be positive")
        if not 0 < false_positive_rate < 1:
            raise ValueError("false_positive_rate must be between zero and one")

        bit_count = math.ceil(
            -(expected_items * math.log(false_positive_rate)) / (math.log(2) ** 2)
        )
        self._bit_count = max(8, bit_count)
        self._hash_count = max(
            1,
            round((self._bit_count / expected_items) * math.log(2)),
        )
        self._bits = bytearray(math.ceil(self._bit_count / 8))
        self._items_added = 0

    def add(self, value: str) -> None:
        """Add a string to the filter."""
        for position in self._positions(value):
            byte_index, bit_index = divmod(position, 8)
            self._bits[byte_index] |= 1 << bit_index
        self._items_added += 1

    def __contains__(self, value: object) -> bool:
        if not isinstance(value, str):
            return False
        return all(
            self._bits[byte_index] & (1 << bit_index)
            for byte_index, bit_index in (
                divmod(position, 8) for position in self._positions(value)
            )
        )

    def __len__(self) -> int:
        """Return the number of additions, including duplicate values."""
        return self._items_added

    def _positions(self, value: str) -> Iterator[int]:
        digest = hashlib.blake2b(value.encode("utf-8"), digest_size=16).digest()
        first = int.from_bytes(digest[:8], "big")
        second = int.from_bytes(digest[8:], "big") or 1
        for index in range(self._hash_count):
            yield (first + index * second) % self._bit_count
