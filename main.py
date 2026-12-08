"""Exact 0/1 knapsack solver (make.fun "0/1 Knapsack Blitz").

Reads the single batch file in /input/<id>.in and writes one answer per
case to /output/<id>.out.

Per case the solver picks the cheapest exact method the case's own
numbers allow:

  * every usable item fits          -> sum of the values
  * DP over capacities               -> when n * W is smallest
  * DP over values                   -> when n * total value is smallest
  * meet in the middle               -> when n is small

No item is ever dropped as "dominated": a lighter item with a higher
value does not make a heavier one useless, because an optimal set may
take both.  Every usable item is considered by the chosen method.
"""

import os
from bisect import bisect_right


def solve_capacity(items, W):
    """DP over capacities. items: list of (weight, value), all weight <= W."""
    dp = [0] * (W + 1)
    for wi, vi in items:
        if vi == 0 or wi > W:
            continue
        # dp[c] = max(dp[c], dp[c - wi] + vi) for c descending.
        # The slice is a snapshot of the old row, so the comprehension
        # reads only pre-item values (each item taken at most once).
        dp[wi:] = [a if a >= b + vi else b + vi
                   for a, b in zip(dp[wi:], dp)]
    return dp[W]


def solve_value(items, total_value):
    """DP over values: dp[v] = lightest weight achieving value v."""
    INF = 1 << 62
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for wi, vi in items:
        if vi == 0:
            continue
        dp[vi:] = [a if a <= b + wi else b + wi
                   for a, b in zip(dp[vi:], dp)]
    return dp  # caller scans for the best value within capacity


def _subsets(items, W):
    """All subset (weight, value) pairs of items with weight <= W,
    pruned to the Pareto frontier: sorted by weight, values strictly
    increasing (a pair beaten on both axes is useless)."""
    pairs = [(0, 0)]
    for wi, vi in items:
        pairs += [(w + wi, v + vi) for w, v in pairs if w + wi <= W]
    pairs.sort()
    frontier_w = []
    frontier_v = []
    best = -1
    for w, v in pairs:
        if v > best:
            frontier_w.append(w)
            frontier_v.append(v)
            best = v
    return frontier_w, frontier_v


def solve_mitm(items, W):
    """Meet in the middle: split the items, frontier each half, then
    for every left subset binary-search the best right subset that
    fills the remaining capacity (an exact fill counts)."""
    half = len(items) // 2
    lw, lv = _subsets(items[:half], W)
    rw, rv = _subsets(items[half:], W)
    ans = 0
    for w, v in zip(lw, lv):
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            total = v + rv[i]
            if total > ans:
                ans = total
    return ans


def solve_case(raw_items, W):
    # Keep only usable items: weight at most W and value above 0
    # (a zero-value item with weight >= 1 never improves an answer).
    items = [(w, v) for w, v in raw_items if w <= W and v > 0]
    if not items:
        return 0

    total_weight = 0
    total_value = 0
    for w, v in items:
        total_weight += w
        total_value += v
    if total_weight <= W:
        return total_value

    n = len(items)
    if n == 1:
        return items[0][1]

    cost_cap = n * (W + 1)
    cost_val = n * (total_value + 1)
    # Meet in the middle costs roughly 2 ** (n/2) subset enumerations;
    # weight it so it wins only when clearly cheaper than both DPs.
    cost_mitm = (1 << ((n + 1) // 2)) * 4 if n <= 40 else None

    if cost_mitm is not None and cost_mitm <= cost_cap and cost_mitm <= cost_val:
        return solve_mitm(items, W)
    if cost_cap <= cost_val:
        return solve_capacity(items, W)
    dp = solve_value(items, total_value)
    # Largest value whose lightest achieving weight fits in W.
    for v in range(total_value, 0, -1):
        if dp[v] <= W:
            return v
    return 0


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        raw = []
        for _ in range(n):
            raw.append((nums[pos], nums[pos + 1]))
            pos += 2
        out_lines.append(str(solve_case(raw, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(out_lines))
        fh.write("\n")


if __name__ == "__main__":
    main()
