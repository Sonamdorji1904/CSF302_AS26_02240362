# Closest Camera Traps

Prepared for Sonam Dorji, student number 02240362.

## What to submit

- `closest.py`
- `test_closest.py`
- `Closest_Camera_Traps_Report_362.docx`

The remaining files support timing, checking and understanding the work.
The report discloses ChatGPT assistance at the top. Review the explanations and
reflection before submission so they accurately describe your own understanding.

## Run on your Mac

Open Terminal in the extracted folder, then run:

```bash
python3 closest.py
python3 -m unittest -v test_closest.py
python3 benchmark_362.py
```

The implementation, tests and timing helper need only Python's standard library.
Expected example output for both algorithms:

```text
(1.4142135623730951, 0, 5)
```

The supplied test run passed all 12 methods, including 600 random inputs.
The timing helper can take a few minutes. It stops an individual brute-force
worker after a 60-second waiting budget and skips larger brute-force sizes after
that timeout. Divide and conquer still runs through 64,000 points.

## Use your own timing results

The supplied report and graph contain actual CLOUD measurements from Linux,
Python 3.12.14, and an AMD EPYC 9V74 processor. They are not measurements from
your Mac. The assignment specifically requests results on your machine.

Running the timing helper writes `timings_362.json`, `timings_362.csv` and
`crossover_362.csv` in the current folder, replacing the supplied cloud data.
Keep a copy of the cloud files first if you want to compare them.
Update the report environment, timing table, graph, crossover table and reflection
using your local results. The JSON includes your platform and Python version.
The helper measures the smallest observed crossover over every n from 2 to 128.
If your run has no crossover in that interval, increase 129 in
`range(2, 129)` and rerun. A crossover is specific to the data and machine;
it is not a guaranteed threshold for all future inputs.

For a local graph without extra Python packages, open the timing CSV in Excel or
another spreadsheet program. Insert an XY scatter chart with lines, using n as
x and the two seconds columns as y. Set both axes to logarithmic scales. Leave
missing brute-force times blank; a timeout is not a completed measurement.
Label x as Number of points n, and y as Time in seconds.

## Names ending in _362

Implementation functions, variables, parameters, the test class and test methods
end in `_362`. Python special names and library-owned names are unchanged.
The assignment requires the public names `closest_pair` and
`closest_pair_brute`, so two aliases at the end of `closest.py` expose them.
Both naming styles work, for example:

```python
from closest import closest_pair as closest_pair_362

points_362 = [(0, 0), (3, 4)]
print(closest_pair_362(points_362))  # (5.0, 0, 1)
```

## Understand the code for your viva

1. Brute force checks all n(n-1)/2 pairs, so its time is Theta(n squared).
2. Sorting changes positions, so each point keeps its original input index.
3. For at most three points, checking every pair is a constant-sized base case.
4. The recursive function returns the best pair AND a list sorted by y.
5. Merging y lists takes linear time. Sorting strips again would add a log factor.
6. A crossing pair that improves delta must be inside the strip of width 2 delta.
7. In y order, checking the next seven points per strip point is enough by packing.
8. Squared distances give the same ordering as distances without repeated roots.
9. A duplicate pair has distance zero, so the algorithm can return immediately.
10. Equal minimum distances can have different valid index pairs. Tests compare
    the minimum distance and independently check that the returned pair has it.
11. T(n) = 2T(n/2) + Theta(n). Master Method Case 2 gives Theta(n log n).
12. Divide and conquer has sorting, list allocation and recursion overhead, so
    brute force can be faster for small inputs.

## Scope

Coordinates should be ordinary finite grid values. The code does not validate
malformed points, NaN/infinity, or floating-point overflow/underflow. These are
outside the stated camera-map exercise. Lists with fewer than two points raise
ValueError. Inputs are not modified, and any minimum-distance pair is valid.
