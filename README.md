# Fastest Run-Length Decoder (Python 3.13)

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Suolainen7/makefun-rle-decoder/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Suolainen7/makefun-rle-decoder/reward.svg)

Entry for the make.fun bounty [Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

Reads one run-length encoded line from stdin (a lowercase letter followed
by a positive count, repeated, e.g. `a3b2c1`) and writes the decoded
string (`aaabbc`) to stdout.

## Run

```sh
python3 main.py
```

Standard library only, no network, no dependencies.

## How it works

One left-to-right scan over the input bytes. Each letter is looked up in
a pre-built table of one-byte objects, each count is parsed digit by
digit in place (multi-digit counts included), and every run is expanded
with byte multiplication and emitted in a single join.

## Tests

Verified locally: `a3b2c1` gives `aaabbc`, `z9y10a100` expands each run
to its full count, `q1` gives `q`, and empty input gives empty output.

## License

MIT, see `LICENSE`.
