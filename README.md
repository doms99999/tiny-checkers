[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/doms99999/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/doms99999/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers

Four kilobytes of Python that outplay the previous version by +127 Elo —
a bitboard alpha-beta engine for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (≤ 4,096 bytes, Python 3.13 stdlib only) plays 8×8 English
draughts against the house ladder through the env at `MAKEFUN_ENV_URL`:
iterative-deepening negamax with principal-variation search, late-move
reductions and shallow late-move pruning, forced moves played for free
(a single legal move does not consume search depth), a transposition
table keyed with the quiet-move counter, TT-move + history move
ordering, and a Texel-tuned evaluation — material (man 100, king 178)
plus piece-square tables and an endgame trade term, no mobility term —
over a flat per-move node budget by phase with a trial-wide governor,
plus an exact tablebase for positions with at most three pieces that
respects the 40-move rule. Deterministic: fixed node counts, no clock,
no unseeded randomness — every replay plays the same moves.

v3 vs v2, measured head-to-head: +70 Elo at equal nodes (80 games) and
+127 Elo clock-equivalent (40 games); the Texel parameter set alone
accounts for +100. Projected live Elo ~1250–1290, still short of the
prize cuts (1490 / 1570) — shipped because it is strictly stronger
than the live v2.

Run: `MAKEFUN_ENV_URL=http://localhost:8080 python3 -P -s main.py`
