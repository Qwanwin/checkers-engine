# Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Qwanwin/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Qwanwin/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Compact Python 3.13 checkers engine for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty using standard library modules only, featuring compulsory captures, multi-jump continuation, king promotion, alpha-beta search, and `MAKEFUN_TRIAL_SEED` determinism.

## Usage

    MAKEFUN_ENV_URL="http://127.0.0.1:8000" MAKEFUN_TRIAL_SEED="42" python3 -P -s main.py
