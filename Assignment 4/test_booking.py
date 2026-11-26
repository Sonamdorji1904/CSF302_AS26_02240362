"""Run: python3 -m unittest -v test_booking.py"""

import random as random_362
import unittest as unittest_362
from booking import greedy_earliest_finish as greedy_earliest_finish_362
from booking import greedy_highest_fee as greedy_highest_fee_362
from booking import best_schedule as best_schedule_362
from booking import brute_force as brute_force_362


class TestBooking_362(unittest_362.TestCase):
    def check_valid_362(self_362, requests_362, answer_362):
        total_362, chosen_362 = answer_362
        self_362.assertEqual(len(chosen_362), len(set(chosen_362)))
        self_362.assertTrue(all(0 <= index_362 < len(requests_362) for index_362 in chosen_362))
        self_362.assertEqual(total_362, sum(requests_362[index_362][2] for index_362 in chosen_362))
        # Pairwise checks are independent of the algorithms' chronological scan.
        for i_362 in range(len(chosen_362)):
            for j_362 in range(i_362 + 1, len(chosen_362)):
                a_362 = requests_362[chosen_362[i_362]]
                b_362 = requests_362[chosen_362[j_362]]
                self_362.assertTrue(a_362[1] <= b_362[0] or b_362[1] <= a_362[0])

    def check_case_362(self_362, requests_362):
        original_362 = requests_362.copy()
        brute_362 = brute_force_362(requests_362)
        dp_362 = best_schedule_362(requests_362)
        self_362.assertEqual(dp_362[0], brute_362[0])
        for answer_362 in (brute_362, dp_362, greedy_earliest_finish_362(requests_362),
                           greedy_highest_fee_362(requests_362)):
            self_362.check_valid_362(requests_362, answer_362)
            self_362.assertLessEqual(answer_362[0], dp_362[0])
        self_362.assertEqual(requests_362, original_362)
        return dp_362

    def test_random_inputs_362(self_362):
        generator_362 = random_362.Random(362)
        for case_362 in range(600):
            requests_362 = []
            for i_362 in range(generator_362.randint(0, 10)):
                start_362 = generator_362.randint(-10, 20)
                requests_362.append((start_362, start_362 + generator_362.randint(0, 10),
                                     generator_362.randint(0, 100)))
            with self_362.subTest(case_362=case_362):
                self_362.check_case_362(requests_362)

    def test_no_requests_362(self_362):
        self_362.assertEqual(self_362.check_case_362([]), (0, []))

    def test_one_request_362(self_362):
        self_362.assertEqual(self_362.check_case_362([(9, 12, 3000)]), (3000, [0]))

    def test_all_overlapping_362(self_362):
        self_362.assertEqual(self_362.check_case_362([(0, 10, 10), (1, 9, 30), (2, 8, 20)]),
                             (30, [1]))

    def test_none_overlapping_362(self_362):
        self_362.assertEqual(self_362.check_case_362([(8, 9, 30), (0, 1, 10), (4, 5, 20)]),
                             (60, [1, 2, 0]))

    def test_back_to_back_362(self_362):
        self_362.assertEqual(self_362.check_case_362([(9, 12, 3000), (12, 14, 2500), (14, 16, 2000)]),
                             (7500, [0, 1, 2]))

    def test_assignment_example_362(self_362):
        requests_362 = [(9, 12, 3000), (10, 16, 8000), (13, 17, 4000),
                        (12, 14, 2500), (16, 18, 2000)]
        self_362.assertEqual(greedy_earliest_finish_362(requests_362), (7500, [0, 3, 4]))
        self_362.assertEqual(self_362.check_case_362(requests_362), (10000, [1, 4]))

    def test_equal_fees_362(self_362):
        generator_362 = random_362.Random(7362)
        for case_362 in range(600):
            requests_362 = []
            fee_362 = generator_362.choice((0, 1, 100, 5000))
            for i_362 in range(generator_362.randint(0, 10)):
                start_362 = generator_362.randint(-10, 20)
                requests_362.append((start_362, start_362 + generator_362.randint(0, 10), fee_362))
            greedy_362 = greedy_earliest_finish_362(requests_362)
            self_362.assertEqual(greedy_362[0], brute_force_362(requests_362)[0])
            self_362.check_valid_362(requests_362, greedy_362)

    def test_earliest_counterexample_362(self_362):
        requests_362 = [(9, 10, 1000), (9, 12, 3000)]
        self_362.assertEqual(greedy_earliest_finish_362(requests_362)[0], 1000)
        self_362.assertEqual(self_362.check_case_362(requests_362)[0], 3000)

    def test_highest_counterexample_362(self_362):
        requests_362 = [(9, 12, 5000), (9, 10, 3000), (10, 12, 3000)]
        self_362.assertEqual(greedy_highest_fee_362(requests_362)[0], 5000)
        self_362.assertEqual(self_362.check_case_362(requests_362)[0], 6000)

    def test_zero_duration_and_ties_362(self_362):
        # A positive-duration booking ending at t must precede a point booking at t.
        requests_362 = [(2, 2, 5), (0, 2, 10), (2, 2, 7), (2, 4, 20)]
        self_362.assertEqual(self_362.check_case_362(requests_362)[0], 42)
        self_362.check_case_362([(0, 3, 10), (0, 3, 10), (3, 5, 10)])

    def test_zero_fees_362(self_362):
        self_362.assertEqual(self_362.check_case_362([(0, 5, 0), (1, 2, 0)])[0], 0)

    def test_brute_force_limit_362(self_362):
        requests_362 = [(i_362, i_362 + 1, 1) for i_362 in range(15)]
        self_362.assertEqual(brute_force_362(requests_362)[0], 15)
        with self_362.assertRaises(ValueError):
            brute_force_362(requests_362 + [(15, 16, 1)])

    def test_invalid_requests_362(self_362):
        for function_362 in (greedy_earliest_finish_362, greedy_highest_fee_362,
                              best_schedule_362, brute_force_362):
            for requests_362 in ([(4, 3, 10)], [(0, 1, -10)]):
                with self_362.assertRaises(ValueError):
                    function_362(requests_362)


if __name__ == "__main__":
    unittest_362.main()
