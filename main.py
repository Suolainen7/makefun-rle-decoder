import sys

LETTERS = [bytes((code,)) for code in range(97, 123)]


def main():
    fields = sys.stdin.buffer.read().split()
    if not fields:
        return
    data = fields[0]
    size = len(data)
    pos = 0
    chunks = []
    append = chunks.append
    letters = LETTERS
    while pos < size:
        letter = letters[data[pos] - 97]
        pos += 1
        count = data[pos] - 48
        pos += 1
        while pos < size and 48 <= data[pos] <= 57:
            count = count * 10 + data[pos] - 48
            pos += 1
        append(letter * count)
    sys.stdout.buffer.write(b"".join(chunks))


if __name__ == "__main__":
    main()
