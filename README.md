# Tiny Checkers Engine — make.fun entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/DigitalDreams-Px/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/DigitalDreams-Px/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for the [make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026"](https://make.fun/bounty/tiny-checkers-01-run-20261201). It plays up to 24 games a trial against the house ladder through the env, from a random mover up to a 125,000-node search giving two men's odds.

## How it works

`main.py` (Python 3.13, standard library only) is the whole engine:

1. **Board.** The 32 dark squares as a list of small ints, with precomputed step/jump tables. Rules are English draughts as OpenSpiel plays them: compulsory captures with free choice, multi-jumps with the same piece, crowning ends the move, no move loses.
2. **Search.** Negamax alpha-beta with a transposition table, capture-only quiescence (a leaf is never a position with a capture to make), and iterative deepening under a fixed node budget — never a clock — so a replay plays the same moves. Move order: transposition move first, then captures by size, crowning, history.
3. **Evaluation.** Material (man 100, king 175) plus advancement and back-rank guard for men and centrality for kings. The score is scaled up as pieces come off, so a material lead is worth more in the endgame and the engine presses a win instead of shuffling.

## Results

Local trials on the kit's practice instances, scored with the kit scorer:

- trial-0, 14,000-node budget: 9 won, 9 drawn, 6 lost — Elo 1112 (first run); 2 won, 15 drawn, 7 lost — Elo 1081 (repeat run; the house draw varies per trial). Thinking time 109–113 s of the 360 s clock, slowest single move 402 ms.
- trial-0, 28,000-node budget: 1 won, 18 drawn, 5 lost — Elo 1132, 220 s of clock. trial-1: 3 won, 16 drawn, 5 lost — Elo 1056. Doubling the budget did not move Elo outside trial-to-trial noise, so the entry ships at 14,000 nodes for the clock margin.
- Move generation checked against the kit env's referee on 108 positions across 5 games: 0 mismatches. Perft from the start: 7, 49, 302, 1469, 7361. Deterministic: the same position returns the same move on repeated calls.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It reads the game in play from the env, picks a move from the env's legal moves with the search above, and plays until the trial is over.
