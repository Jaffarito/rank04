"""Tests de révision Exam Rank 04 (bibliothèque standard uniquement)."""

import unittest

from pool_1.array_rotation_detector.py_array_rotation_detector import array_rotation_detector
from pool_1.constellation_mapper.py_constellation_mapper import constellation_mapper
from pool_2.list_intersection_finder.py_list_intersection_finder import list_intersection_finder
from pool_2.merge_sorted_lists.py_merge_sorted_lists import merge_sorted_lists
from pool_3.package_dependency_resolver.py_package_dependency_resolver import package_dependency_resolver
from pool_3.palindrome_partitioner.py_palindrome_partitioner import palindrome_partitioner
from pool_4.sliding_window_maximum.py_sliding_window_maximum import sliding_window_maximum


class TestArrayRotationDetector(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(array_rotation_detector([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]))
        self.assertTrue(array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3]))
        self.assertTrue(array_rotation_detector([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]))
        self.assertFalse(array_rotation_detector([1, 2, 3], [1, 3, 2]))
        self.assertFalse(array_rotation_detector([1, 2, 3], [1, 2]))
        self.assertTrue(array_rotation_detector([], []))

    def test_duplicates_and_non_rotations(self):
        self.assertTrue(array_rotation_detector([1, 1, 2], [1, 2, 1]))
        self.assertFalse(array_rotation_detector([1, 1, 2, 3], [1, 2, 1, 3]))
        self.assertTrue(array_rotation_detector([4], [4]))


class TestConstellationMapper(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3), ["*..", ".*.", "..*"])
        self.assertEqual(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3), [".*.", "***", ".*."])
        self.assertEqual(constellation_mapper([], 2), ["..", ".."])
        self.assertEqual(constellation_mapper([(0, 0), (5, 5)], 3), ["*..", "...", "..."])

    def test_duplicate_invalid_and_empty_coordinates(self):
        self.assertEqual(constellation_mapper([(0, 0), (0, 0), (-1, 0)], 2), ["*.", ".."])
        self.assertEqual(constellation_mapper([(0, 0)], 0), [])


class TestListIntersectionFinder(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]), [2, 3])
        self.assertEqual(list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]), [4])
        self.assertEqual(list_intersection_finder([[1, 2, 3], [4, 5, 6]]), [])
        self.assertEqual(list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]]), [1, 2, 3])
        self.assertEqual(list_intersection_finder([]), [])
        self.assertEqual(list_intersection_finder([[1, 2, 3], []]), [])
        self.assertEqual(list_intersection_finder([[5]]), [5])

    def test_one_list_returns_copy(self):
        first = [1, 1, 2]
        result = list_intersection_finder([first])
        self.assertEqual(result, first)
        self.assertIsNot(result, first)


class TestMergeSortedLists(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]), [1, 2, 3, 4, 5, 6])
        self.assertEqual(merge_sorted_lists([[5], [1, 3], [2, 4]]), [1, 2, 3, 4, 5])
        self.assertEqual(merge_sorted_lists([[1, 1, 2], [2, 3, 3]]), [1, 1, 2, 2, 3, 3])
        self.assertEqual(merge_sorted_lists([[], [1, 2, 3]]), [1, 2, 3])
        self.assertEqual(merge_sorted_lists([]), [])
        self.assertEqual(merge_sorted_lists([[-5, -1, 0], [-3, 2, 4]]), [-5, -3, -1, 0, 2, 4])
        self.assertEqual(merge_sorted_lists([[10], [10], [10]]), [10, 10, 10])

    def test_single_list_is_copied(self):
        source = [1, 3, 5]
        result = merge_sorted_lists([source])
        self.assertEqual(result, source)
        self.assertIsNot(result, source)


class TestPackageDependencyResolver(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}), ["driver", "database", "app"])
        self.assertEqual(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}), ["A", "B", "C"])
        self.assertEqual(package_dependency_resolver({}), [])
        self.assertEqual(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}), [])
        self.assertEqual(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}), ["api", "web", "backend", "frontend"])
        self.assertEqual(package_dependency_resolver({"A": ["B"], "B": ["C"], "C": ["A"]}), [])

    def test_unknown_dependency_self_dependency_and_input_unchanged(self):
        source = {"b": ["missing"], "a": []}
        self.assertEqual(package_dependency_resolver(source), ["a", "b"])
        self.assertEqual(source, {"b": ["missing"], "a": []})
        self.assertEqual(package_dependency_resolver({"a": ["a"]}), [])


class TestPalindromePartitioner(unittest.TestCase):
    def test_examples(self):
        expected = {"aab": 1, "aba": 0, "abcba": 0, "abcd": 3, "abac": 1, "": 0, "baabaacd": 3}
        for s, cuts in expected.items():
            with self.subTest(s=s):
                self.assertEqual(palindrome_partitioner(s), cuts)

    def test_repeated_characters(self):
        self.assertEqual(palindrome_partitioner("aaaaa"), 0)
        self.assertEqual(palindrome_partitioner("a"), 0)


class TestSlidingWindowMaximum(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7])
        self.assertEqual(sliding_window_maximum([1, 2, 3, 4, 5], 2), [2, 3, 4, 5])
        self.assertEqual(sliding_window_maximum([5, 4, 3, 2, 1], 1), [5, 4, 3, 2, 1])
        self.assertEqual(sliding_window_maximum([1, 2, 3], 3), [3])
        self.assertEqual(sliding_window_maximum([1, 2, 3], 4), [])
        self.assertEqual(sliding_window_maximum([], 2), [])
        self.assertEqual(sliding_window_maximum([1, 2, 3], 0), [])

    def test_negative_values(self):
        self.assertEqual(sliding_window_maximum([-9, -3, -5], 2), [-3, -3])


if __name__ == "__main__":
    unittest.main()
