# tiny-checkers engine

Deterministic 8x8 English checkers engine (OpenSpiel rules) for
make.fun competition tiny-checkers-01-run-20261201.

- `main.py`: negamax + alpha-beta, transposition table, capture
  quiescence, iterative deepening 1..8 with a fixed 10000-node cap
  per layer. No clock, no randomness: the same position always
  gets the same move.
- Standard library only. Run with `MAKEFUN_ENV_URL` set:
  `python3 -P -s main.py`
