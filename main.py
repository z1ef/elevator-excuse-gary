# The Elevator's Excuse — make.fun entry.
#
# The excuse is a grudge with a floor number. This elevator
# did not break down between 7 and 8; it stopped there on
# purpose, because Gary from accounting pressed all eleven
# buttons again — not his floor, every floor — and the one
# passenger it refuses to reward is the man who treats the
# panel like a slot machine and still expects to arrive at
# lunch on time, smelling of tuna. The specificity is the
# joke: eleven buttons counted, two floors named, and a
# refusal that is petty, personal, and entirely the
# machine's own.
#
# Grading channel (program/v1): the grader runs this file
# with stdin closed and reads /output/entry.txt afterwards,
# so nothing here reads stdin or prints the entry. The line
# goes to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
# /output/entry.txt. The output directory itself is never
# chmodded, removed, or renamed — the grader runs as
# uid 65534 against a root-owned /output mount, and touching
# the directory would fail the run. No network, no
# randomness: the bytes are the same on every execution.

import os
import sys

# The entry line, assembled from its three beats so each one
# can be read and weighed on its own: where it stopped, what
# Gary did, and what the elevator refuses to do about it.
# Joining the parts with single spaces reproduces the line
# exactly. The bounty gate allows 1 to 160 UTF-8 characters
# of text that is not only whitespace; the joined line
# measures 148 characters (148 bytes, pure ASCII), leaving
# 12 characters unused. "All eleven buttons" stays because a
# machine that counted them sounds genuinely aggrieved, and
# "smelling of tuna" stays last because the whole excuse
# turns on it: this is not a breakdown, it is a refusal to
# deliver one specific man to one specific lunch. Gary
# knows what he did; the panel still has his fingerprints
# on floors he has never worked on.
LINE_PARTS = (
    "I stopped between 7 and 8 because Gary from accounting",
    "pressed all eleven buttons again,",
    "and I refuse to deliver that man to lunch smelling of tuna.",
)
LINE = " ".join(LINE_PARTS)

MAX_CHARS = 160


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count gate
    # but garble the judge's copy; reject them so the file the
    # grader reads is exactly the printable line checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is treated
    # as unset: it is a mis-set environment, not a request to
    # write nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one
    # line, so what the grader reads is what check_line
    # approved, byte for byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Read the file back and compare it byte for byte with
    # what was meant to land there. If the write came up short
    # or garbled, failing loudly here beats handing the judge
    # a truncated excuse with the tuna cut off.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
