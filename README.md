# tiny-checkers-01 entry

A checkers engine in 4,089 bytes of Python. It plays the gauntlet through
the env at `MAKEFUN_ENV_URL` and exits when the trial is over.

The search is negamax alpha-beta with a transposition table, quiescence
through every forced capture, killer-move ordering, principal-variation
search, and late-move reductions for late quiet moves, all inside a fixed
node budget of 15,000 nodes a move — never a clock, so a replay plays the
same moves. Iterative deepening runs depths 2 to 11 inside that budget
and keeps the last depth that finished whole. A position with one legal
move is played at once, without searching.

The evaluation is material (a man 100, a king 175) plus piece-square
terms in the house's shape — advancement and centre squares for men,
centre squares for kings — with the house's trade term, which makes a
material lead count for more as pieces come off the board. White's tables
are the black ones rotated 180 degrees.

## What got cut to fit

The readable version was about 7,000 bytes, so the fit cost real
machinery. An incremental evaluation was the first thing to go: keeping
the score up to date inside make/unmake cost roughly 450 bytes, and
recomputing it from scratch at quiescence leaves costs about 5% of the
search speed — 70,000 nodes a second at the start position became
64,000. The Zobrist hash went the same way; the table is now keyed by
the board tuple itself, which cost another few percent but saved about
300 bytes. The history heuristic was dropped for size as well, killer
moves stayed, and the late-move reductions only just fit back in after
the move generator was rearranged to try captures first.

One bug turned up while shrinking the code and was worth the check: the
first version mirrored White's piece-square table by flipping the rank,
which puts a man on the wrong square — a1's mirror is not a dark square
at all. The fix is a 180-degree rotation, the same one the house uses.
Move generation and the evaluation were both checked against separate
implementations on 4,000 random positions with no mismatches.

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

The starter that ships with the kit, a one-move greedy player, averages
Elo 131.3 over the seven practice trials. The house baseline,
checkers-lite at a fixed depth of 7, rates around 1150–1200, and the
nodes-125k rung of the ladder rates 1385. A trial under a 50% CPU
throttler used 309.4 seconds of the 360-second trial clock, with the
slowest single move at 750ms against a 10-second limit.

## Run it

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 main.py
```

`main.py` is the whole engine; it reads no other file.
