"""Run: python3 analyse_booking_362.py

Generate 1,000 inputs of 50 requests and measure greedy/optimal revenue.
Only Python's standard library is required.
"""

import csv as csv_362
import json as json_362
import random as random_362
import statistics as statistics_362
from booking import greedy_earliest_finish as greedy_earliest_finish_362
from booking import greedy_highest_fee as greedy_highest_fee_362
from booking import best_schedule as best_schedule_362


def check_schedule_362(requests_362, answer_362):
    total_362, chosen_362 = answer_362
    if len(chosen_362) != len(set(chosen_362)):
        raise AssertionError("An index was repeated.")
    if not all(0 <= index_362 < len(requests_362) for index_362 in chosen_362):
        raise AssertionError("An index is out of range.")
    if total_362 != sum(requests_362[index_362][2] for index_362 in chosen_362):
        raise AssertionError("The reported fee is incorrect.")
    for i_362 in range(len(chosen_362)):
        for j_362 in range(i_362 + 1, len(chosen_362)):
            a_362 = requests_362[chosen_362[i_362]]
            b_362 = requests_362[chosen_362[j_362]]
            if not (a_362[1] <= b_362[0] or b_362[1] <= a_362[0]):
                raise AssertionError("Two accepted requests overlap.")


def main_362():
    generator_362 = random_362.Random(362)
    trials_362 = []
    for trial_362 in range(1, 1001):
        requests_362 = []
        for i_362 in range(50):
            start_362 = generator_362.randint(0, 99)
            finish_362 = start_362 + generator_362.randint(1, 20)
            fee_362 = generator_362.randint(100, 10000)
            requests_362.append((start_362, finish_362, fee_362))
        optimal_362 = best_schedule_362(requests_362)
        earliest_362 = greedy_earliest_finish_362(requests_362)
        highest_362 = greedy_highest_fee_362(requests_362)
        for answer_362 in (optimal_362, earliest_362, highest_362):
            check_schedule_362(requests_362, answer_362)
        if not (0 <= earliest_362[0] <= optimal_362[0] and 0 <= highest_362[0] <= optimal_362[0]):
            raise AssertionError("A greedy revenue exceeds the DP optimum.")
        # Generated fees are positive, so optimal revenue is nonzero.
        trials_362.append({"trial": trial_362, "optimal_fee": optimal_362[0],
                           "earliest_fee": earliest_362[0], "highest_fee": highest_362[0],
                           "earliest_ratio": earliest_362[0] / optimal_362[0],
                           "highest_ratio": highest_362[0] / optimal_362[0],
                           "requests": requests_362, "optimal_chosen": optimal_362[1],
                           "earliest_chosen": earliest_362[1], "highest_chosen": highest_362[1]})

    summary_362 = []
    for rule_362 in ("earliest", "highest"):
        key_362 = rule_362 + "_ratio"
        worst_362 = min(trials_362, key=lambda row_362: row_362[key_362])
        summary_362.append({"rule": rule_362,
                            "average_ratio": statistics_362.mean(row_362[key_362] for row_362 in trials_362),
                            "worst_ratio": worst_362[key_362], "worst_trial": worst_362["trial"],
                            "optimal_hits": sum(row_362[rule_362 + "_fee"] == row_362["optimal_fee"]
                                                 for row_362 in trials_362)})
    results_362 = {"seed": 362, "trial_count": 1000, "requests_per_trial": 50,
                    "start_range": [0, 99], "duration_range": [1, 20],
                    "fee_range": [100, 10000], "summary": summary_362, "trials": trials_362}
    with open("booking_results_362.json", "w", encoding="utf-8") as file_362:
        json_362.dump(results_362, file_362, indent=2)
    with open("booking_ratios_362.csv", "w", newline="", encoding="utf-8") as file_362:
        fields_362 = ["trial", "optimal_fee", "earliest_fee", "highest_fee", "earliest_ratio", "highest_ratio"]
        writer_362 = csv_362.DictWriter(file_362, fieldnames=fields_362, extrasaction="ignore")
        writer_362.writeheader()
        writer_362.writerows(trials_362)
    with open("booking_summary_362.csv", "w", newline="", encoding="utf-8") as file_362:
        writer_362 = csv_362.DictWriter(file_362, fieldnames=list(summary_362[0]))
        writer_362.writeheader()
        writer_362.writerows(summary_362)
    for row_362 in summary_362:
        print(row_362)


if __name__ == "__main__":
    main_362()
