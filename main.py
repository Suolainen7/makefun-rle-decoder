import sys

# Pre-built one-byte objects for a-z, so the hot loop never slices the input
# to create a letter.
_LETTERS = (
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l",
    b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x",
    b"y", b"z",
)


def main() -> None:
    data = sys.stdin.buffer.read()
    end = len(data)
    # Drop the trailing newline (and any other trailing whitespace).
    while end and data[end - 1] <= 32:
        end -= 1

    letters = _LETTERS
    out = []
    append = out.append
    i = 0
    while i < end:
        letter = letters[data[i] - 97]
        # First count digit is always present in well-formed input.
        count = data[i + 1] - 48
        j = i + 2
        # Consume any further digits (multi-digit counts).
        while j < end and 48 <= data[j] <= 57:
            count = count * 10 + data[j] - 48
            j += 1
        append(letter if count == 1 else letter * count)
        i = j

    sys.stdout.buffer.write(b"".join(out))


if __name__ == "__main__":
    main()
