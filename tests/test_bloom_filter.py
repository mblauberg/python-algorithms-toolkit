import unittest

from algorithm_toolkit.bloom_filter import BloomFilter


class BloomFilterTests(unittest.TestCase):
    def test_added_values_are_reported_as_possible_members(self) -> None:
        values = ["alpha", "beta", "gamma"]
        bloom_filter = BloomFilter(expected_items=20, false_positive_rate=0.01)

        for value in values:
            bloom_filter.add(value)

        self.assertTrue(all(value in bloom_filter for value in values))
        self.assertEqual(len(bloom_filter), 3)


if __name__ == "__main__":
    unittest.main()
