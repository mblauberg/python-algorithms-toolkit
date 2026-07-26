import unittest

from algorithm_toolkit.kmer_index import KmerIndex


class KmerIndexTests(unittest.TestCase):
    def test_sequence_windows_are_indexed_with_duplicate_counts(self) -> None:
        index = KmerIndex(k=3)

        index.add_sequence("ATATAT")

        self.assertEqual(index.count("ATA"), 2)
        self.assertEqual(index.count("TAT"), 2)
        self.assertEqual(len(index), 4)

    def test_remove_all_deletes_every_occurrence_of_selected_kmers(self) -> None:
        index = KmerIndex(k=3)
        index.add_all(["AAA", "AAA", "AAC", "AAG", "AAG"])

        removed = index.remove_all(["AAA", "AAG"])

        self.assertEqual(removed, 4)
        self.assertEqual(index.count("AAA"), 0)
        self.assertEqual(index.count("AAC"), 1)
        self.assertEqual(index.count("AAG"), 0)
        self.assertEqual(len(index), 1)

    def test_frequency_and_suffix_overlap_queries(self) -> None:
        index = KmerIndex(k=3)
        index.add_all(["AAC", "AAC", "AAG", "CAA", "CAT", "TAA"])

        self.assertEqual(index.frequent(minimum_count=2), ["AAC"])
        self.assertEqual(index.overlap_count("ACA", overlap=2), 2)

    def test_invalid_inputs_are_rejected_without_partial_insertion(self) -> None:
        index = KmerIndex(k=3)
        index.add_all(["AAA"])

        with self.assertRaisesRegex(ValueError, "length-3"):
            index.add_all(["AAC", "TOO-LONG"])

        with self.assertRaisesRegex(ValueError, "only A, C, G and T"):
            index.add_sequence("AACN")

        with self.assertRaisesRegex(ValueError, "minimum_count"):
            index.frequent(0)

        with self.assertRaisesRegex(ValueError, "overlap"):
            index.overlap_count("AAA", overlap=4)

        self.assertEqual(len(index), 1)

    def test_k_must_be_positive(self) -> None:
        with self.assertRaisesRegex(ValueError, "positive"):
            KmerIndex(k=0)

    def test_default_overlap_supports_single_base_kmers(self) -> None:
        index = KmerIndex(k=1)
        index.add_all(["A", "A", "C"])

        self.assertEqual(index.overlap_count("A"), 2)


if __name__ == "__main__":
    unittest.main()
