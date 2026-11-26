"""Run: python3 -m unittest -v test_closest.py"""

import math as math_362
import random as random_362
import unittest as unittest_362
from closest import closest_pair as closest_pair_362
from closest import closest_pair_brute as closest_pair_brute_362


class TestClosest_362(unittest_362.TestCase):
    def check_answer_362(self_362, points_362):
        expected_362 = closest_pair_brute_362(points_362)
        actual_362 = closest_pair_362(points_362)
        self_362.assertTrue(math_362.isclose(actual_362[0], expected_362[0],
                                            rel_tol=1e-12, abs_tol=1e-12))
        distance_362, i_362, j_362 = actual_362
        self_362.assertTrue(0 <= i_362 < j_362 < len(points_362))
        # Check the reported pair too; equal-distance pairs may have different indices.
        pair_distance_362 = math_362.hypot(points_362[i_362][0] - points_362[j_362][0],
                                         points_362[i_362][1] - points_362[j_362][1])
        self_362.assertTrue(math_362.isclose(distance_362, pair_distance_362,
                                            rel_tol=1e-12, abs_tol=1e-12))
        return actual_362

    def test_random_inputs_362(self_362):
        generator_362 = random_362.Random(362)
        for case_362 in range(600):
            n_362 = generator_362.randint(2, 50)
            points_362 = [(generator_362.randint(-100, 100),
                           generator_362.randint(-100, 100)) for point_362 in range(n_362)]
            with self_362.subTest(case_362=case_362, n_362=n_362):
                self_362.check_answer_362(points_362)

    def test_two_points_362(self_362):
        self_362.assertEqual(self_362.check_answer_362([(0, 0), (3, 4)]), (5.0, 0, 1))

    def test_duplicate_points_362(self_362):
        self_362.assertEqual(self_362.check_answer_362([(8, 9), (1, 2), (8, 9), (4, 5)]),
                             (0.0, 0, 2))

    def test_all_identical_362(self_362):
        self_362.assertEqual(self_362.check_answer_362([(2, 2)] * 20)[0], 0.0)

    def test_vertical_line_362(self_362):
        self_362.assertEqual(self_362.check_answer_362([(5, 30), (5, 0), (5, 12),
                                                       (5, 13), (5, -10)])[0], 1.0)

    def test_across_dividing_line_362(self_362):
        # Sorted halves: [(-10,0),(-1,5)] and [(1,5),(10,0)].
        self_362.assertEqual(self_362.check_answer_362([(10, 0), (-1, 5), (-10, 0), (1, 5)]),
                             (2.0, 1, 3))

    def test_example_362(self_362):
        actual_362 = self_362.check_answer_362([(2, 3), (12, 30), (40, 50),
                                               (5, 1), (12, 10), (3, 4)])
        self_362.assertEqual(actual_362[1:], (0, 5))

    def test_tied_distances_362(self_362):
        self_362.check_answer_362([(0, 0), (1, 0), (0, 1), (1, 1)])

    def test_horizontal_line_362(self_362):
        self_362.check_answer_362([(9, 3), (-4, 3), (1, 3), (2, 3), (20, 3)])

    def test_fractional_coordinates_362(self_362):
        self_362.check_answer_362([(-0.5, 2.5), (0.25, 2.25), (7.1, -4.2), (0.2, 2.3)])

    def test_input_unchanged_362(self_362):
        points_362 = [(9, 2), (0, 1), (4, 5), (3, 5)]
        original_362 = points_362.copy()
        self_362.check_answer_362(points_362)
        self_362.assertEqual(points_362, original_362)

    def test_too_few_points_362(self_362):
        for function_362 in (closest_pair_362, closest_pair_brute_362):
            for points_362 in ([], [(1, 1)]):
                with self_362.assertRaises(ValueError):
                    function_362(points_362)


if __name__ == "__main__":
    unittest_362.main()
