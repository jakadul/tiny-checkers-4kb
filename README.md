# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jakadul/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jakadul/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Checkers in 4 KB of Python: 36-bit ghost-square bitboard PVS search (root aspiration
windows, IIR, staged TT-first, full QS TT, RFP, razoring, futility pruning, MVV-LVA,
2 killers, countermove, history + malus, LMR-hist, 40-ply draw awareness + handicap
contempt) with a tapered 2-bucket H=25 (100 Bipolar SCReLU activations) Gen-6 NNUE
packed via pair4 QAT + TSP sign-canonicalized lzma inside main.py (4,089 B). Trained on
pure dual-teacher 100k positions with a fixed deterministic 36M-node budget (no clock
reads) so every trial replays byte-for-byte identically.

Verified on AMD EPYC 9754 (`--cpus=1 --memory=512m`) across all 7 practice trials:
mean 1,599.3 Elo (peak 1,661 Elo, 50.0% vs `nodes-32k+1`, 41.7% vs `nodes-125k+1`),
0 timeouts; 14-trial M4 mean 1,602.9 Elo (peak 1,688). Worst-case trial-3 think time
at 36M nodes: 276.2-302.4s / 360s, max move 1,276ms / 10,000ms.

`MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py`
