# Assignment 4 Booking the Hall

## Submit these three files

- `booking.py`
- `test_booking.py`
- `Booking_Hall_Report_362.docx`

The package also contains the analysis helper, experiment results and graph.
The report states that ChatGPT assisted with this work. Review the code and
reflection so you can explain the solution in your own words.

## Run

Open Terminal in the extracted folder:

```bash
python3 booking.py
python3 -m unittest -v test_booking.py
python3 analyse_booking_362.py
```

All three commands use only Python's standard library. No installation is needed.

The assignment example produces:

```text
Earliest finish: (7500, [0, 3, 4])
Highest fee: (10000, [1, 4])
Dynamic programming: (10000, [1, 4])
Brute force: (10000, [1, 4])
```

Highest fee happens to be optimal for this example; it is not always optimal.
The counterexample test demonstrates its failure on a different input.

## Verified results

All 14 unittest methods passed. They include:

- 600 random inputs of 0 to 10 requests, comparing DP with every subset.
- 600 random equal-fee inputs, comparing earliest finish with every subset.
- All required edge cases and the assignment example.
- Both greedy counterexamples, zero fees, zero-duration requests and ties.
- Valid indices, unique choices, compatible requests, correct fee sums and
  unchanged input.
- Invalid request rejection and the brute-force limit of 15 requests.

The seeded 1,000-case experiment produced:

| Rule | Average ratio | Worst observed ratio |
| --- | ---: | ---: |
| Earliest finish | 0.804450 | 0.420638 |
| Highest fee | 0.873387 | 0.513060 |

A ratio is greedy revenue divided by optimal revenue, calculated separately for
each input. Average means the mean of these 1,000 ratios; worst means the minimum.
These results describe the stated random distribution, not a performance bound
for every possible input. No machine-specific timing claim is involved.

## Experiment files

Running the analysis helper replaces these result files in the current folder:

- `booking_results_362.json`: all inputs, returned indices, revenues and ratios.
- `booking_ratios_362.csv`: one row per trial.
- `booking_summary_362.csv`: average, worst ratio, worst trial and optimal hits.

It uses seed 362 and 50 requests per trial. Start is an integer from 0 to 99,
duration from 1 to 20, and fee from 100 to 10,000, each drawn uniformly using
randint. Finish is start plus duration. Every returned schedule is checked.

The supplied graph and Word report contain those results. If you change the
experiment distribution or seed, update the report and graph too.

## Names and input contract

Implementation functions, variables, parameters and the test class use `_362`.
Public aliases preserve the four names required by the assignment. For example:

```python
from booking import best_schedule as best_schedule_362

requests_362 = [(9, 12, 3000), (12, 14, 2500)]
print(best_schedule_362(requests_362))  # (5500, [0, 1])
```

Requests have start <= finish and nonnegative fees. Zero-duration requests use
the exact compatibility rule from the assignment. Negative times are allowed.
Invalid time order or a negative fee raises ValueError. The nonnegative-fee
assumption is necessary for the usual equal-fee revenue claim: with negative
fees, accepting no requests could be better than accepting any.

Chosen indices refer to the original input and are returned in chronological
order. Inputs are not modified. Different optimal schedules can have the same
fee; tests therefore compare revenue and validate the returned choices.

## Key viva points

1. Earliest finish maximizes the number of compatible activities. Different fees
   make maximum count and maximum revenue different objectives.
2. Highest fee can block several smaller requests whose combined fee is higher.
   It must check compatibility with every accepted request, not just the last.
3. DP considers two exhaustive cases for request j: skip it, or take it and add
   the optimal compatible prefix. This is optimal substructure.
4. `bisect_right` finds the number of earlier finish times <= the current start.
   Subtracting 1 gives the last compatible index, or -1 when there is none.
5. The binary search excludes the current request. A prefix ending at index p
   has its optimum stored at table position p+1, so a missing predecessor uses 0.
6. Reconstruction chooses a request only when taking it strictly beats skipping.
   On a tie, skipping still gives an optimal revenue.
7. Brute force tries all 2^n subsets. It is an exact check for small n, not a
   practical solution for the 50-request experiment.
8. Earliest finish and DP take O(n log n); this highest-fee implementation takes
   O(n squared); brute force takes O(n * 2^n). All use O(n) extra space here.
9. When all fees equal a positive c, revenue equals c times the accepted count.
   The earliest-finish exchange preserves that count and compatibility. With
   fee zero, every schedule has revenue zero.
10. Passing random tests is evidence about an implementation. A universal
    correctness claim needs an argument; one counterexample disproves it.
