[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tmnm622/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tmnm622/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01 entry

A checkers engine in 4,089 bytes of Python. It plays the gauntlet through
the env at `MAKEFUN_ENV_URL` and exits when the trial is over.

The search is negamax alpha-beta with a transposition table, quiescence
through every forced capture, killer-move ordering, principal-variation
search, and late-move reductions for late quiet moves, all inside a fixed
node budget of 15,000 nodes a move — never a clock, so a replay plays the
same moves. Iterative deepening runs depths 2–11 inside that budget,
keeping the last depth that finished whole. A lone legal move is played
at once.

Evaluation: material (a man 100, a king 175) plus piece-square terms in
the house's shape, with the house's trade term — a material lead counts
for more as pieces come off. White's tables are the black ones rotated
180 degrees.

## What got cut to fit

The readable version was about 7,000 bytes. The incremental evaluation
went first: keeping the score current in make/unmake cost ~450 bytes,
and recomputing from scratch costs ~5% of search speed (70k nodes/s at
the start became 64k). Zobrist went too; the table is keyed by the board
tuple, a few percent slower but ~300 bytes smaller. History was dropped
for size, killers stayed, and the late-move reductions only just fit back
in once the move generator tried captures first.

Shrinking turned up one bug: the first version mirrored White's table by
flipping the rank, which puts a man on the wrong square — a1's mirror is
not a dark square. The fix is a 180-degree rotation, the same one the
house uses. Move generation and evaluation were checked against separate
implementations on 4,000 random positions, no mismatches.

## Local measurement (kit env + scorer, `--driver process`)

| trial | Elo | W/D/L |
| --- | --- | --- |
| 0 | 1131 | 7/9/8 |
| 1 | 1110 | 4/14/6 |
| 2 | 1129 | 3/18/3 |
| 3 | 1151 | 7/10/7 |
| 4 | 1018 | 3/16/5 |
| 5 | 1131 | 3/16/5 |
| 6 | 1144 | 6/13/5 |
| mean | 1116 | 4.7/13.7/5.6 |

The kit's greedy starter averages Elo 131.3 over the seven trials; the
house baseline (checkers-lite, depth 7) rates around 1150–1200, the
nodes-125k rung 1385. Under a 50% CPU throttler a trial used 309.4s of
the 360s clock, slowest move 750ms against a 10s limit.

Run: `MAKEFUN_ENV_URL=http://store:8080 python3 main.py` (`main.py` is
the whole engine).
