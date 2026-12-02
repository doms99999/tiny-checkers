[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/doms99999/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/doms99999/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers

The strongest checkers engine in 4 KB of Python — a bitboard alpha-beta
engine for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (≤ 4,096 bytes, Python 3.13 stdlib only) plays 8×8 English
draughts against the house ladder through the env at `MAKEFUN_ENV_URL`:
iterative-deepening negamax with principal-variation search and
late-move reductions to a fixed node budget (lean in the opening,
deep in the endgame, with a trial-wide node governor), transposition
table, TT-move + history move ordering, capture quiescence, and a
Texel-tuned evaluation built on material (man 100, king 183),
piece-square tables, mobility and an endgame trade term, plus an
exact tablebase for positions with at most three pieces. Deterministic: fixed node counts,
no clock, no unseeded randomness — every replay plays the same moves.

Run: `MAKEFUN_ENV_URL=http://localhost:8080 python3 -P -s main.py`
