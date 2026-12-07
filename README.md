# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jakadul/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jakadul/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Checkers in 4 KB of Python: 36-bit ghost-square bitboard PVS search (staged TT-first,
full QS TT, RFP, razoring, countermove, killers, history + malus, LMR-hist, 40-ply draw
awareness) with a tapered 2-bucket H=24 Bipolar SCReLU NNUE + mobility/support features
packed via pair4 QAT + lzma inside main.py (4,011 B). Trained on pure 80k self-play
positions with a fixed deterministic node budget (no clock reads) so every trial replays
byte-for-byte identically.

Verified on AMD EPYC 9754 (`--cpus=1 --memory=512m`) across all 7 practice trials:
mean 1,591.3 Elo (peak 1,697 Elo on trial-6, 3-17-3 vs `nodes-125k+1`), 0 timeouts.

`MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py`
