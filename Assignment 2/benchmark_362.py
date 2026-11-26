"""Optional timing helper. Run: python3 benchmark_362.py

Uses only the standard library. Works on macOS, Linux and Windows.
"""
import csv as csv_362
import json as json_362
import multiprocessing as multiprocessing_362
import platform as platform_362
import random as random_362
import statistics as statistics_362
import time as time_362
from closest import closest_pair as closest_pair_362
from closest import closest_pair_brute as closest_pair_brute_362


def time_brute_362(points_362, queue_362):
    start_362 = time_362.perf_counter()
    answer_362 = closest_pair_brute_362(points_362)
    queue_362.put((time_362.perf_counter() - start_362, answer_362))


def find_crossover_362():
    """Scan n = 2..128; median of seven batches of 20 calls."""
    rows_362 = []
    for n_362 in range(2, 129):
        generator_362 = random_362.Random(362 + n_362)
        points_362 = [(generator_362.uniform(0, 100000),
                       generator_362.uniform(0, 100000)) for i_362 in range(n_362)]
        samples_362 = [[], []]
        closest_pair_brute_362(points_362)
        closest_pair_362(points_362)
        for repeat_362 in range(7):
            order_362 = (0, 1) if repeat_362 % 2 == 0 else (1, 0)
            functions_362 = (closest_pair_brute_362, closest_pair_362)
            for index_362 in order_362:
                start_362 = time_362.perf_counter()
                for call_362 in range(20):
                    functions_362[index_362](points_362)
                samples_362[index_362].append((time_362.perf_counter() - start_362) / 20)
        rows_362.append({"n": n_362,
                         "brute_seconds": statistics_362.median(samples_362[0]),
                         "divide_seconds": statistics_362.median(samples_362[1])})
    return rows_362


def main_362():
    generator_362 = random_362.Random(362)
    all_points_362 = [(generator_362.uniform(0, 100000),
                       generator_362.uniform(0, 100000)) for i_362 in range(64000)]
    context_362 = multiprocessing_362.get_context("spawn")
    rows_362 = []
    stopped_362 = False
    for n_362 in (1000, 2000, 4000, 8000, 16000, 32000, 64000):
        points_362 = all_points_362[:n_362]
        start_362 = time_362.perf_counter()
        divide_answer_362 = closest_pair_362(points_362)
        divide_time_362 = time_362.perf_counter() - start_362
        brute_time_362 = None
        status_362 = "skipped after timeout"
        if not stopped_362:
            queue_362 = context_362.Queue()
            process_362 = context_362.Process(target=time_brute_362, args=(points_362, queue_362))
            process_362.start()
            process_362.join(60)
            if process_362.is_alive():
                process_362.terminate()
                process_362.join()
                stopped_362 = True
                status_362 = "timeout at 60 s"
            elif process_362.exitcode != 0:
                raise RuntimeError("Brute-force worker failed.")
            else:
                brute_time_362, brute_answer_362 = queue_362.get(timeout=5)
                if abs(brute_answer_362[0] - divide_answer_362[0]) > 1e-9:
                    raise AssertionError("The timed functions disagree.")
                status_362 = "completed"
            queue_362.close()
        row_362 = {"n": n_362, "brute_seconds": brute_time_362,
                    "divide_seconds": divide_time_362, "brute_status": status_362}
        rows_362.append(row_362)
        print(row_362, flush=True)

    crossover_rows_362 = find_crossover_362()
    crossover_362 = next((row_362["n"] for row_362 in crossover_rows_362
                           if row_362["divide_seconds"] < row_362["brute_seconds"]), None)
    results_362 = {"python": platform_362.python_version(),
                    "platform": platform_362.platform(),
                    "processor": platform_362.processor(), "seed": 362,
                    "large_run_repetitions": 1, "brute_timeout_seconds": 60,
                    "timings": rows_362, "crossover": crossover_362,
                    "crossover_timings": crossover_rows_362}
    with open("timings_362.json", "w", encoding="utf-8") as file_362:
        json_362.dump(results_362, file_362, indent=2)
    for name_362, data_362 in (("timings_362.csv", rows_362),
                               ("crossover_362.csv", crossover_rows_362)):
        with open(name_362, "w", newline="", encoding="utf-8") as file_362:
            writer_362 = csv_362.DictWriter(file_362, fieldnames=list(data_362[0]))
            writer_362.writeheader()
            writer_362.writerows(data_362)
    print("Smallest measured crossover n:", crossover_362, flush=True)


if __name__ == "__main__":
    main_362()
