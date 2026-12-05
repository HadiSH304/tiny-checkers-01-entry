# tiny-checkers-01-entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/HadiSH304/tiny-checkers-01-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/HadiSH304/tiny-checkers-01-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Deterministic English-draughts engine in 4,096 bytes of Python, for make.fun tiny-checkers-01-run-20261201.

`main.py` is the whole engine: bitboard move generation, alpha-beta with a transposition table, capture extension and iterative deepening under a fixed, position-dependent node budget (never the clock). No model calls; every move derives from the position only — the search is fully deterministic.

Evaluation is a learned linear piece-square table (128 int8 weights, trained on self-play game outcomes and embedded compressed in `main.py`); the search, move generator and driver are original.

## Run it

```sh
MAKEFUN_ENV_URL=$MAKEFUN_ENV_URL MAKEFUN_TRIAL_SEED=$MAKEFUN_TRIAL_SEED python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
