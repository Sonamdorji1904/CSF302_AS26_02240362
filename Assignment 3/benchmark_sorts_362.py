"""Run: python3 benchmark_sorts_362.py

Standard library only. Writes timings_sorts_362.json and three CSV files.
Copies, random seeding and answer checks are outside the timed intervals.
The interpreter's recursion limit is recorded, never increased.
"""

import csv as csv_362
import json as json_362
import platform as platform_362
import random as random_362
import statistics as statistics_362
import sys as sys_362
import time as time_362
from sorts import quicksort_basic as quicksort_basic_362
from sorts import quicksort_improved as quicksort_improved_362


def measure_362(function_362, values_362, cutoff_362=None, seed_362=362):
    a_362 = values_362.copy()
    expected_362 = sorted(values_362)
    random_362.seed(seed_362)
    start_362 = time_362.perf_counter()
    try:
        if cutoff_362 is None:
            result_362 = function_362(a_362)
        else:
            result_362 = function_362(a_362, cutoff=cutoff_362)
    except RecursionError:
        return None, "RecursionError"
    elapsed_362 = time_362.perf_counter() - start_362
    if function_362 is sorted:
        if result_362 != expected_362:
            raise AssertionError("sorted() result is incorrect.")
    elif a_362 != expected_362 or result_362 is not None:
        raise AssertionError("The custom sort is incorrect or did not return None.")
    return elapsed_362, "ok"


def write_csv_362(name_362, rows_362):
    with open(name_362, "w", newline="", encoding="utf-8") as file_362:
        writer_362 = csv_362.DictWriter(file_362, fieldnames=list(rows_362[0]))
        writer_362.writeheader()
        writer_362.writerows(rows_362)


def main_362():
    generator_362 = random_362.Random(362)
    random_values_362 = [generator_362.randint(-10**9, 10**9) for i_362 in range(100000)]
    duplicate_values_362 = [generator_362.randint(0, 9) for i_362 in range(64000)]
    rows_362 = []
    for kind_362 in ("random", "sorted", "duplicates"):
        for n_362 in (1000, 2000, 4000, 8000, 16000, 32000, 64000):
            if kind_362 == "random":
                values_362 = random_values_362[:n_362]
            elif kind_362 == "sorted":
                values_362 = list(range(n_362))
            else:
                values_362 = duplicate_values_362[:n_362]
            for name_362, function_362 in (("basic", quicksort_basic_362),
                                           ("improved", quicksort_improved_362)):
                samples_362 = []
                for repeat_362 in range(5):
                    elapsed_362, status_362 = measure_362(function_362, values_362,
                                                         seed_362=362 + repeat_362)
                    if status_362 != "ok":
                        break
                    samples_362.append(elapsed_362)
                row_362 = {"input_type": kind_362, "n": n_362, "algorithm": name_362,
                            "seconds": statistics_362.median(samples_362) if status_362 == "ok" else None,
                            "status": status_362, "completed_runs": len(samples_362),
                            "samples_seconds": samples_362}
                rows_362.append(row_362)
                print({key_362: value_362 for key_362, value_362 in row_362.items()
                       if key_362 != "samples_seconds"}, flush=True)

    # Rotate the six cutoff values across seven rounds to reduce order bias.
    cutoffs_362 = (1, 4, 8, 16, 32, 64)
    cutoff_samples_362 = {cutoff_362: [] for cutoff_362 in cutoffs_362}
    for repeat_362 in range(7):
        shift_362 = repeat_362 % len(cutoffs_362)
        order_362 = cutoffs_362[shift_362:] + cutoffs_362[:shift_362]
        for cutoff_362 in order_362:
            elapsed_362, status_362 = measure_362(quicksort_improved_362, random_values_362,
                                                 cutoff_362, 10362 + repeat_362)
            if status_362 != "ok":
                raise RuntimeError("Improved quicksort failed during tuning.")
            cutoff_samples_362[cutoff_362].append(elapsed_362)
    cutoff_rows_362 = [{"cutoff": cutoff_362,
                        "median_seconds": statistics_362.median(cutoff_samples_362[cutoff_362]),
                        "samples_seconds": cutoff_samples_362[cutoff_362]} for cutoff_362 in cutoffs_362]
    best_cutoff_362 = min(cutoffs_362, key=lambda cutoff_362: statistics_362.median(cutoff_samples_362[cutoff_362]))

    # Fresh comparison after tuning. Both functions receive the same values.
    comparison_samples_362 = {"improved": [], "sorted": []}
    for repeat_362 in range(7):
        order_362 = ("improved", "sorted") if repeat_362 % 2 == 0 else ("sorted", "improved")
        for name_362 in order_362:
            function_362 = quicksort_improved_362 if name_362 == "improved" else sorted
            cutoff_362 = best_cutoff_362 if name_362 == "improved" else None
            elapsed_362, status_362 = measure_362(function_362, random_values_362,
                                                 cutoff_362, 20362 + repeat_362)
            if status_362 != "ok":
                raise RuntimeError("Comparison run failed.")
            comparison_samples_362[name_362].append(elapsed_362)
    comparison_rows_362 = [{"algorithm": name_362,
                            "median_seconds": statistics_362.median(samples_362),
                            "samples_seconds": samples_362}
                           for name_362, samples_362 in comparison_samples_362.items()]
    results_362 = {"python": platform_362.python_version(),
                    "platform": platform_362.platform(),
                    "implementation": platform_362.python_implementation(),
                    "recursion_limit": sys_362.getrecursionlimit(),
                    "seed": 362, "size_repetitions": 5, "tuning_repetitions": 7,
                    "timings": rows_362, "cutoff_timings": cutoff_rows_362,
                    "best_cutoff": best_cutoff_362, "comparison": comparison_rows_362}
    with open("timings_sorts_362.json", "w", encoding="utf-8") as file_362:
        json_362.dump(results_362, file_362, indent=2)
    write_csv_362("size_timings_362.csv", rows_362)
    write_csv_362("cutoff_timings_362.csv", cutoff_rows_362)
    write_csv_362("sorted_comparison_362.csv", comparison_rows_362)
    print("Best measured cutoff:", best_cutoff_362, flush=True)
    print("Cutoff results:", cutoff_rows_362, flush=True)
    print("Fresh comparison:", comparison_rows_362, flush=True)


if __name__ == "__main__":
    main_362()
