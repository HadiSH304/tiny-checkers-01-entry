# tiny-checkers-01-entry

Deterministic English-draughts engine in 4,096 bytes of Python, for make.fun
tiny-checkers-01-run-20261201.

`main.py` is the whole engine: bitboard move generation, alpha-beta with a
transposition table, capture extension and iterative deepening under a fixed
node budget (never the clock). No model calls; every move derives from the
position and `MAKEFUN_TRIAL_SEED` only.

Evaluation (man 100 / king 130) uses the house's published piece-square
tables from the competition kit; the search, move generator and driver are
original.
