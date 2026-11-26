"""Hall booking algorithms. Public aliases match the assignment API.

All implementation names use _362. Requests have start <= finish and
nonnegative fees. Zero-duration requests and negative times are allowed.
Indices refer to the original input. Returned schedules are chronological.
Equal-revenue optima may return different valid schedules.
"""


import bisect as bisect_362


def prepare_362(requests_362):
    """Keep each original index and validate the booking model."""
    records_362 = []
    for index_362, (start_362, finish_362, fee_362) in enumerate(requests_362):
        if start_362 > finish_362 or fee_362 < 0:
            raise ValueError("Require start <= finish and fee >= 0.")
        records_362.append((start_362, finish_362, fee_362, index_362))
    return records_362


def finish_order_362(record_362):
    # Start breaks finish-time ties correctly for zero-duration requests.
    return record_362[1], record_362[0], record_362[3]


def greedy_earliest_finish_362(requests_362):
    records_362 = sorted(prepare_362(requests_362), key=finish_order_362)
    total_fee_362 = 0
    chosen_362 = []
    last_finish_362 = None
    for start_362, finish_362, fee_362, index_362 in records_362:
        if last_finish_362 is None or last_finish_362 <= start_362:
            chosen_362.append(index_362)
            total_fee_362 += fee_362
            last_finish_362 = finish_362
    return total_fee_362, chosen_362


def greedy_highest_fee_362(requests_362):
    records_362 = sorted(prepare_362(requests_362),
                         key=lambda record_362: (-record_362[2], record_362[1],
                                                 record_362[0], record_362[3]))
    accepted_362 = []
    total_fee_362 = 0
    for start_362, finish_362, fee_362, index_362 in records_362:
        fits_362 = True
        for other_start_362, other_finish_362, other_fee_362, other_index_362 in accepted_362:
            if not (finish_362 <= other_start_362 or other_finish_362 <= start_362):
                fits_362 = False
                break
        if fits_362:
            accepted_362.append((start_362, finish_362, fee_362, index_362))
            total_fee_362 += fee_362
    accepted_362.sort(key=finish_order_362)
    chosen_362 = [record_362[3] for record_362 in accepted_362]
    return total_fee_362, chosen_362


def best_schedule_362(requests_362):
    records_362 = sorted(prepare_362(requests_362), key=finish_order_362)
    n_362 = len(records_362)
    finishes_362 = [record_362[1] for record_362 in records_362]
    previous_362 = []
    optimum_362 = [0] * (n_362 + 1)

    for j_362 in range(n_362):
        # Find the last earlier request finishing no later than this start.
        p_362 = bisect_362.bisect_right(finishes_362, records_362[j_362][0], 0, j_362) - 1
        previous_362.append(p_362)
        take_362 = records_362[j_362][2] + optimum_362[p_362 + 1]
        skip_362 = optimum_362[j_362]
        optimum_362[j_362 + 1] = max(skip_362, take_362)

    chosen_362 = []
    j_362 = n_362 - 1
    while j_362 >= 0:
        take_362 = records_362[j_362][2] + optimum_362[previous_362[j_362] + 1]
        if take_362 > optimum_362[j_362]:
            chosen_362.append(records_362[j_362][3])
            j_362 = previous_362[j_362]
        else:
            j_362 -= 1
    chosen_362.reverse()
    return optimum_362[n_362], chosen_362


def brute_force_362(requests_362):
    """Try every subset; use only for n <= 15."""
    if len(requests_362) > 15:
        raise ValueError("Brute force is limited to 15 requests.")
    records_362 = sorted(prepare_362(requests_362), key=finish_order_362)
    best_fee_362 = 0
    best_chosen_362 = []
    for mask_362 in range(1 << len(records_362)):
        total_fee_362 = 0
        chosen_362 = []
        last_finish_362 = None
        valid_362 = True
        for j_362, (start_362, finish_362, fee_362, index_362) in enumerate(records_362):
            if mask_362 & (1 << j_362):
                if last_finish_362 is not None and last_finish_362 > start_362:
                    valid_362 = False
                    break
                chosen_362.append(index_362)
                total_fee_362 += fee_362
                last_finish_362 = finish_362
        if valid_362 and total_fee_362 > best_fee_362:
            best_fee_362 = total_fee_362
            best_chosen_362 = chosen_362
    return best_fee_362, best_chosen_362


# Public names required by the assignment.
greedy_earliest_finish = greedy_earliest_finish_362
greedy_highest_fee = greedy_highest_fee_362
best_schedule = best_schedule_362
brute_force = brute_force_362


if __name__ == "__main__":
    requests_362 = [(9, 12, 3000), (10, 16, 8000), (13, 17, 4000),
                    (12, 14, 2500), (16, 18, 2000)]
    print("Earliest finish:", greedy_earliest_finish_362(requests_362))
    print("Highest fee:", greedy_highest_fee_362(requests_362))
    print("Dynamic programming:", best_schedule_362(requests_362))
    print("Brute force:", brute_force_362(requests_362))
