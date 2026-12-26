# Fastest Run-Length Decoder (Python 3.13)

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Suolainen7/makefun-rle-decoder/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Suolainen7/makefun-rle-decoder/reward.svg)

Entry for the make.fun bounty [Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

Reads one run-length encoded line from standard input — a lowercase letter
`a`–`z` followed by a positive decimal count, repeated (e.g. `a3b2c1`) — and
writes the decoded string (`aaabbc`) to standard output.

## Run

```sh
python3 main.py
```

Standard library only, no network, no dependencies. Compatible with
Python 3.13 (developed and tested locally on Python 3.12.3; the code uses
nothing version-specific).

## Algorithm

A single left-to-right scan over the input bytes:

1. Read all of stdin as bytes and trim trailing whitespace (the newline).
2. For each pair, look the letter up in a pre-built table of one-byte
   objects (`b"a"` … `b"z"`), so the hot loop never slices the input to
   create a letter.
3. Parse the count digit by digit in place — the first digit is read
   directly, further digits are folded in (`count = count * 10 + digit`),
   which handles multi-digit counts like `a100` with no `int()` call and
   no substring allocation.
4. Append `letter * count` (or the letter itself when the count is 1) to a
   list, then emit one `b"".join(...)` write. Byte multiplication does the
   expansion in C, so very large counts (e.g. `a1000000`) cost one
   allocation instead of a Python-level loop.

This was chosen after benchmarking alternatives in-process on the same
inputs: a regex `findall` + generator version, a two-regex-scan
`starmap(bytes.__mul__, ...)` version, `re.sub` with a callback, and
several hand-written scanners. The table-lookup scanner was fastest on
single-digit-heavy input (the common case) and within noise of the best
on multi-digit-heavy input, while avoiding the `re` import entirely.

## Correctness tests

All 10 local tests passed, covering: the example `a3b2c1` → `aaabbc`,
missing trailing newline, empty line, empty input, multi-digit counts
(`a100`, `z9y10`, `q12345`), count of 1, CRLF line ending, and a
5,000-pair generated input checked byte-for-byte.

## Local benchmark

Measured locally on Python 3.12.3 in a throttled sandbox VM, end-to-end
per process invocation (interpreter startup included), best / median of
the stated repetitions:

| Case | Input | Output | Reps | Best | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Small (`a3b2c1d5e1f9`) | 13 B | 21 B | 200 | 25.18 ms | 26.54 ms |
| 100k single-digit pairs | 200,001 B | 375,000 B | 30 | 58.68 ms | 60.13 ms |
| 40k two-digit pairs | 120,001 B | 1,760,000 B | 30 | 46.29 ms | 47.52 ms |
| Mixed multi-digit, 12k pairs | 34,001 B | 2,280,000 B | 30 | 34.62 ms | 36.39 ms |
| Big counts (`a1000000b2000000c500000`) | 24 B | 3,500,000 B | 100 | 30.27 ms | 32.04 ms |

Decode-only timings (in-process, best of 3 batches) for the same shapes:
100k single-digit pairs ≈ 26.3 ms, 40k two-digit pairs ≈ 16.8 ms,
mixed multi-digit ≈ 4.7 ms, big counts to 3.5 MB ≈ 0.21 ms.
Absolute numbers will differ on the judging machine; the relative
ordering of approaches is what drove the design.

## License

MIT — see `LICENSE`.
