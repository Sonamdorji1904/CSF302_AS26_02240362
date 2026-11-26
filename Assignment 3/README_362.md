# Assignment 3 Fixing a Slow Quicksort

## Submit these three files

- `sorts.py`
- `test_sorts.py`
- `Quicksort_Report_362.docx`

The other files contain the timing helper, actual measurements and graph images.
The report discloses ChatGPT assistance. Review the code and reflection before
submission so you can explain them in your viva.

## Run on your Mac

Open Terminal in the extracted folder:

```bash
python3 sorts.py
python3 -m unittest -v test_sorts.py
python3 benchmark_sorts_362.py
```

These commands require only Python's standard library. No installation is needed.
The example prints `[-20, 0, 100, 100, 500, 500]`.

The supplied test run passed all 12 methods, including 600 random lists checked
against `sorted()`. The basic-crash test expects RecursionError and therefore
passes when that error occurs. This deliberately preserves the basic algorithm
that the assignment asks you to diagnose.

## Use your own timing results

The report contains measured CLOUD results from CPython 3.12.14 on Linux, with
recursion limit 1,000. It does not describe timings on your Mac.

Running the benchmark replaces these result files in the current folder:

- `timings_sorts_362.json` contains raw samples and environment information.
- `size_timings_362.csv` contains the three input types and all required sizes.
- `cutoff_timings_362.csv` contains the six cutoff experiments.
- `sorted_comparison_362.csv` contains the fresh comparison with sorted().

Keep a copy of the supplied data if you want to compare it with your local run.
Update the report's environment, tables, graphs, selected cutoff, ratio and
reflection using your local results. Nearby cutoff timings can overlap; choose
the smallest measured median without claiming it is universally optimal.

For new graphs, open the CSV files in a spreadsheet program. Make XY scatter
charts of list size n against seconds for each input type, with logarithmic axes.
Leave crashed runs blank. For the cutoff experiment, make a column chart of
cutoff against median_seconds. A crash is a result, not a sorting time.

## What the code does

- Basic quicksort: last pivot, Lomuto partition using <=, two recursive calls.
- Improved quicksort: random pivot, three-way partition, insertion sort when
  the part has at most cutoff elements, recursion on the smaller part, a loop
  for the larger part.
- Both change the original list and return None.
- Neither uses sorted() or list.sort(). They do not create sublist slices.
- Internal variables, parameters, helpers and the test class use `_362`.
- `quicksort_basic` and `quicksort_improved` preserve the required public API.
  The public `cutoff` keyword is the naming exception; the implementation uses
  `cutoff_362`. Both naming styles are available in sorts.py.

Example using the assignment API while keeping local names suffixed:

```python
from sorts import quicksort_improved as quicksort_improved_362

a_362 = [500, 100, 500, -20]
quicksort_improved_362(a_362, cutoff=16)
print(a_362)
```

## Key viva points

1. Sorted input makes the last Lomuto pivot the maximum. The next part has n-1
   elements: T(n) = T(n-1) + Theta(n) = Theta(n squared).
2. The basic call stack has linear depth; do not raise the recursion limit to
   hide the failure in this experiment.
3. Random pivots reduce dependence on input order. They do not guarantee
   n log n worst-case running time.
4. Three-way partition removes all values equal to the pivot in one pass.
   Randomising a two-way Lomuto pivot alone does not fix all-equal input.
5. After swapping a large value with the right boundary, scan does not advance:
   the incoming value still needs to be classified.
6. Smaller-side recursion guarantees O(log n) stack space, independently of
   pivot quality. It does not guarantee O(n log n) time in the worst case.
7. Insertion sort avoids partition and call overhead for short lists. Too large
   a cutoff increases the amount of quadratic insertion work.
8. In the supplied run, cutoff 16 had the lowest tuning median. Python sorted()
   was 13.74 times faster in a fresh 100,000-element comparison.
9. This comparison changes both algorithm and implementation language, so it
   cannot determine a percentage attributable to C versus Python.
10. The improved version was slower on the tested random data, but completed
    the sorted and duplicate-heavy inputs that caused basic quicksort to crash.

## Timing method

For each size and type, the helper reports the median of five completed calls.
A RecursionError ends that entry and is recorded explicitly. No recursion-limit
change is made. Input copies, answer checks, generation and random seeding are
outside timing. Cutoff tuning uses seven calls per cutoff with rotating order.
The fresh comparison alternates algorithm order over seven rounds.

For sorted(), allocating its returned list is included; external input
preparation is excluded for both algorithms. Every completed output is checked
against sorted().
