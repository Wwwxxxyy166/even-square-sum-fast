"""Sum the squares of the even integers in the single file under /input.

The input file holds space-separated integers (possibly very large).
The result is written to /output/<input-stem>.out as a decimal integer.
"""

import sys
from pathlib import Path

INPUT_DIR = Path("/input")
OUTPUT_DIR = Path("/output")
EVEN_LAST_DIGITS = frozenset("02468")


def iter_tokens(stream, chunk_size=1 << 20):
    """Yield whitespace-separated tokens from *stream* without loading it all.

    A token split across a chunk boundary is reassembled before yielding,
    so arbitrarily large inputs and integers stream through in bounded
    memory (apart from a single token itself).
    """
    pending = ""
    while True:
        chunk = stream.read(chunk_size)
        if not chunk:
            break
        parts = (pending + chunk).split()
        if chunk[-1].isspace():
            pending = ""
        elif parts:
            pending = parts.pop()
        else:
            pending = ""
        yield from parts
    if pending:
        yield pending


def even_square_sum(tokens):
    """Return the exact sum of squares of the even integers in *tokens*."""
    # Allow integers with more digits than Python's default conversion cap.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    total = 0
    for token in tokens:
        # Parity is decided by the last digit, so odd values (however
        # large) never need converting at all.
        if token[-1] in EVEN_LAST_DIGITS:
            value = int(token)
            total += value * value
    return total


def solve(input_dir=INPUT_DIR, output_dir=OUTPUT_DIR):
    """Read the unique input file and write its answer to the output dir."""
    inputs = sorted(p for p in Path(input_dir).iterdir() if p.is_file())
    if len(inputs) != 1:
        raise SystemExit(f"expected exactly one file in {input_dir}, found {len(inputs)}")
    source = inputs[0]
    with source.open() as stream:
        result = even_square_sum(iter_tokens(stream))
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / (source.stem + ".out")
    target.write_text(str(result) + "\n")
    return target


if __name__ == "__main__":
    solve()
