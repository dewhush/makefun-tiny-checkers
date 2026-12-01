[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dewhush/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dewhush/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for the make.fun bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201

# Tiny Checkers

A checkers engine in at most 4,096 bytes of Python (`main.py`, standard
library only): iterative-deepening alpha-beta to a fixed node budget with
capture quiescence, a transposition table, and material + piece-square
evaluation. It plays the house ladder through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and searches by nodes,
never by clock, so replays match.
