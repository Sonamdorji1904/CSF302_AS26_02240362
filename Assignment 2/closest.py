"""Closest camera traps. Indices always refer to the original input list.

All implementation names end in _362. The two aliases at the bottom
keep the exact public function names required by the assignment.
When several pairs tie, any closest pair may be returned.
Input: at least two points with ordinary finite grid coordinates.
"""

import math as math_362


def closest_pair_brute_362(points_362):
    """Check every pair in Theta(n squared) time."""
    if len(points_362) < 2:
        raise ValueError("At least two points are required.")

    best_362 = (float("inf"), -1, -1)
    for i_362 in range(len(points_362) - 1):
        x_362, y_362 = points_362[i_362]
        for j_362 in range(i_362 + 1, len(points_362)):
            dx_362 = x_362 - points_362[j_362][0]
            dy_362 = y_362 - points_362[j_362][1]
            distance_squared_362 = dx_362 * dx_362 + dy_362 * dy_362
            if distance_squared_362 < best_362[0]:
                best_362 = (distance_squared_362, i_362, j_362)

    return math_362.sqrt(best_362[0]), best_362[1], best_362[2]


def merge_y_362(left_362, right_362):
    """Merge two lists already sorted by y in linear time."""
    merged_362 = []
    i_362 = 0
    j_362 = 0
    while i_362 < len(left_362) and j_362 < len(right_362):
        if left_362[i_362][1] <= right_362[j_362][1]:
            merged_362.append(left_362[i_362])
            i_362 += 1
        else:
            merged_362.append(right_362[j_362])
            j_362 += 1
    merged_362.extend(left_362[i_362:])
    merged_362.extend(right_362[j_362:])
    return merged_362


def solve_362(points_x_362):
    """Return (best squared distance and indices, points sorted by y)."""
    n_362 = len(points_x_362)
    if n_362 <= 3:
        best_362 = (float("inf"), -1, -1)
        for i_362 in range(n_362 - 1):
            for j_362 in range(i_362 + 1, n_362):
                x1_362, y1_362, index1_362 = points_x_362[i_362]
                x2_362, y2_362, index2_362 = points_x_362[j_362]
                distance_squared_362 = (x1_362 - x2_362) ** 2 + (y1_362 - y2_362) ** 2
                if distance_squared_362 < best_362[0]:
                    best_362 = (distance_squared_362,
                                min(index1_362, index2_362),
                                max(index1_362, index2_362))
        return best_362, sorted(points_x_362, key=lambda point_362: point_362[1])

    middle_362 = n_362 // 2
    dividing_x_362 = points_x_362[middle_362][0]
    left_best_362, left_y_362 = solve_362(points_x_362[:middle_362])
    right_best_362, right_y_362 = solve_362(points_x_362[middle_362:])
    best_362 = min(left_best_362, right_best_362)
    points_y_362 = merge_y_362(left_y_362, right_y_362)

    # Squared distances avoid taking a square root for every comparison.
    strip_362 = [point_362 for point_362 in points_y_362
                 if (point_362[0] - dividing_x_362) ** 2 < best_362[0]]

    for i_362 in range(len(strip_362)):
        # In a y-sorted strip, only the next seven points can improve delta.
        for j_362 in range(i_362 + 1, min(i_362 + 8, len(strip_362))):
            x1_362, y1_362, index1_362 = strip_362[i_362]
            x2_362, y2_362, index2_362 = strip_362[j_362]
            if (y2_362 - y1_362) ** 2 >= best_362[0]:
                break
            distance_squared_362 = (x1_362 - x2_362) ** 2 + (y1_362 - y2_362) ** 2
            if distance_squared_362 < best_362[0]:
                best_362 = (distance_squared_362,
                            min(index1_362, index2_362),
                            max(index1_362, index2_362))
    return best_362, points_y_362


def closest_pair_362(points_362):
    """Find a closest pair using divide and conquer in Theta(n log n)."""
    if len(points_362) < 2:
        raise ValueError("At least two points are required.")

    points_x_362 = sorted((x_362, y_362, index_362)
                          for index_362, (x_362, y_362) in enumerate(points_362))

    # Equal coordinates are adjacent after sorting. Zero cannot be improved.
    for i_362 in range(1, len(points_x_362)):
        if points_x_362[i_362][:2] == points_x_362[i_362 - 1][:2]:
            index1_362 = points_x_362[i_362 - 1][2]
            index2_362 = points_x_362[i_362][2]
            return 0.0, min(index1_362, index2_362), max(index1_362, index2_362)

    best_362, points_y_362 = solve_362(points_x_362)
    return math_362.sqrt(best_362[0]), best_362[1], best_362[2]


# Required assignment API; implementation functions and variables use _362.
closest_pair_brute = closest_pair_brute_362
closest_pair = closest_pair_362


if __name__ == "__main__":
    points_362 = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    print("Brute force:", closest_pair_brute_362(points_362))
    print("Divide and conquer:", closest_pair_362(points_362))
