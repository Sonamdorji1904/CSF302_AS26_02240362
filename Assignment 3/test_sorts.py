"""Run: python3 -m unittest -v test_sorts.py"""

import random as random_362
import sys as sys_362
import unittest as unittest_362
from sorts import quicksort_basic as quicksort_basic_362
from sorts import quicksort_improved as quicksort_improved_362


class TestSorts_362(unittest_362.TestCase):
    def check_both_362(self_362, values_362):
        expected_362 = sorted(values_362)
        for function_362 in (quicksort_basic_362, quicksort_improved_362):
            a_362 = values_362.copy()
            alias_362 = a_362
            result_362 = function_362(a_362)
            self_362.assertEqual(a_362, expected_362)
            self_362.assertIs(a_362, alias_362)
            self_362.assertIsNone(result_362)

    def test_random_lists_362(self_362):
        generator_362 = random_362.Random(362)
        random_362.seed(362)
        for case_362 in range(600):
            n_362 = generator_362.randint(0, 100)
            values_362 = [generator_362.randint(-1000, 1000) for i_362 in range(n_362)]
            with self_362.subTest(case_362=case_362):
                self_362.check_both_362(values_362)

    def test_empty_362(self_362):
        self_362.check_both_362([])

    def test_one_element_362(self_362):
        self_362.check_both_362([100])

    def test_all_equal_362(self_362):
        self_362.check_both_362([500] * 100)

    def test_sorted_362(self_362):
        self_362.check_both_362(list(range(100)))

    def test_reverse_sorted_362(self_362):
        self_362.check_both_362(list(range(100, 0, -1)))

    def test_negative_numbers_362(self_362):
        self_362.check_both_362([-4, -100, -1, -4, 0, 8])

    def test_many_duplicates_362(self_362):
        self_362.check_both_362([9, 0, 3, 9, 0, 3, 1, 1] * 10)

    def test_all_cutoffs_362(self_362):
        generator_362 = random_362.Random(12362)
        for cutoff_362 in (1, 4, 8, 16, 32, 64):
            for n_362 in (0, 1, cutoff_362 - 1, cutoff_362, cutoff_362 + 1, 129):
                a_362 = [generator_362.randint(-20, 20) for i_362 in range(n_362)]
                expected_362 = sorted(a_362)
                quicksort_improved_362(a_362, cutoff=cutoff_362)
                self_362.assertEqual(a_362, expected_362)

    def test_invalid_cutoff_362(self_362):
        for cutoff_362 in (0, -1, 2.5):
            with self_362.assertRaises(ValueError):
                quicksort_improved_362([3, 1, 2], cutoff=cutoff_362)

    def test_large_improved_362(self_362):
        # These also check that the improved sort avoids a deep call stack.
        for values_362 in (list(range(20000)), list(range(20000, 0, -1)), [500] * 20000):
            expected_362 = sorted(values_362)
            quicksort_improved_362(values_362)
            self_362.assertEqual(values_362, expected_362)

    def test_basic_sorted_crash_362(self_362):
        # The assignment asks us to preserve and diagnose this basic failure.
        a_362 = list(range(sys_362.getrecursionlimit() + 50))
        with self_362.assertRaises(RecursionError):
            quicksort_basic_362(a_362)


if __name__ == "__main__":
    unittest_362.main()
