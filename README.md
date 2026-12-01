# Tiny Checkers Engine

A checkers engine in under 4 KB of Python for `tiny-checkers-01-run-20261201`
(make.fun): alpha-beta search with a transposition table, capture-only
quiescence, killer-move ordering and iterative deepening to a fixed node
budget per move, so every trial replays deterministically. No model calls.

- `main.py` — the whole engine (<= 4,096 bytes), Python 3.13 standard library only
- Plays through the trial env at `MAKEFUN_ENV_URL` (`/game`, `/move`)

License: 0BSD (see LICENSE).
