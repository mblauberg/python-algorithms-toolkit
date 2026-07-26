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

    def test_invalid_configuration_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "positive"):
            BloomFilter(expected_items=0)

        for rate in (0, 1, -0.1, 1.1):
            with self.subTest(rate=rate):
                with self.assertRaisesRegex(ValueError, "between zero and one"):
                    BloomFilter(expected_items=10, false_positive_rate=rate)

    def test_absent_and_non_string_values_are_not_reported_as_members(self) -> None:
        bloom_filter = BloomFilter(expected_items=10)
        bloom_filter.add("present")

        self.assertNotIn("absent", bloom_filter)
        self.assertNotIn(123, bloom_filter)


if __name__ == "__main__":
    unittest.main()
