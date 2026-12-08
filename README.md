# knapsack-blitz

[![make.fun · 0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yuyun56/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yuyun56/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

**An exact 0/1 knapsack solver that picks its method per case.** One
program, `main.py` (Python 3.13, standard library only), reads a batch
of cases from `/input/<id>.in` — the only file in `/input` — and writes
one answer per case to `/output/<id>.out`: the largest total value of a
set of items, each taken at most once, whose total weight is at most
the capacity W.

## How it solves

Every case is guaranteed to meet at least one of four bounds, so the
solver measures the case and takes the cheapest exact method that
bound allows:

- **Everything fits** — if the usable items' total weight is at most
  W, the answer is simply their total value.
- **DP over capacities** — a one-row DP indexed by capacity, updated
  item by item with a snapshot slice comprehension so each item is
  used at most once; chosen when n × W is the smallest cost.
- **DP over values** — a one-row DP holding the lightest weight that
  achieves each total value; chosen when n × total value is smallest
  (the regime of huge weights and tiny values).
- **Meet in the middle** — for small n: each half's subsets are
  enumerated, pruned to their Pareto frontier (sorted by weight,
  values strictly increasing), and combined with a binary search for
  the best partner that fills the remaining capacity, exact fills
  included.

Items heavier than W and items of value 0 are filtered out first; no
item is ever dropped as "dominated", because a lighter, more valuable
item never makes a heavier one useless — an optimal set may take both.

## Verified

The solver reproduces all four public examples exactly, matches a
brute-force enumeration on 600 randomized small cases plus
meet-in-the-middle cases of n = 20, and matches an independent
Pareto-frontier solver on synthetic cases shaped like the hidden
tests (n = 30 meet-in-the-middle, N = 500 tiny values, N = 150 with
W = 8,000, and a 15,000-item all-fit case), each well inside its time
cap.

## License

MIT — see `LICENSE`.
