# makefun-crack128-factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/xtab6/makefun-crack128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/xtab6/makefun-crack128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factor batches of up to 128 integers below 2^62 into primes in pure Python: primorial-gcd trial division below 1000, a perfect-square shortcut, deterministic Miller-Rabin for n < 2^64, and Pollard-Brent rho with batched gcd and a deterministic polynomial sequence.

## Run it

```sh
python3 -P -s main.py
```

It reads the single `/input/<id>.in` file (line 1 is N, then N integers) and writes the prime factors of each, in non-decreasing order, one line per integer, to `/output/<id>.out`. `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override those directories for the kit's process driver.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
