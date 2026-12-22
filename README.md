# even-square-sum-fast

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Wwwxxxyy166/even-square-sum-fast/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c#leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Wwwxxxyy166/even-square-sum-fast/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads the single file in `/input`, which holds space-separated integers,
and writes the sum of the squares of the even integers to
`/output/<input-stem>.out`.

## How it works

- Parity is decided from each integer's last digit, so odd values are
  skipped without converting them.
- Even values are squared with Python's arbitrary-precision integers,
  so results stay exact for very large inputs (the digit-conversion cap
  is lifted for inputs beyond a few thousand digits).
- The input is streamed in chunks and tokens split across chunk
  boundaries are reassembled, keeping memory bounded on huge files.
- Negative integers and extra whitespace (including newlines) are
  handled; an empty input produces `0`.

## Run

```sh
python3 main.py
```

No dependencies beyond the Python 3 standard library.
