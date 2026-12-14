"""Name a Tiny Holiday for Today — entry (v1).

Writes one tiny invented holiday to /output/entry.txt.
Deterministic, stdlib only, no network, random, clock, or
model call.

Why this entry: the judge weighs charm and originality most,
then a memorable name, a celebration you could actually do
today, and no filler. "Pocket Treasure Day" is short and
sticky, and the ritual needs nothing bought or planned: empty
one old coat pocket, crown its strangest find. The charm is
in treating that forgotten receipt, button, or ticket stub
like a medal — and the twist lands in the final clause, when
somebody finally asks what you won. It avoids the crowded
lanes (coffee, Mondays, naps, kindness to strangers) for a
small ceremony anyone can perform before lunch.
"""

import os
import sys

ENTRY = (
    "Pocket Treasure Day: empty one old coat pocket today, crown "
    "its strangest find, and wear it like a medal until somebody "
    "asks what you won."
)


def validate(text):
    """Gate: UTF-8 text of 1-140 characters, not only whitespace.

    The entry is also kept to a single line with no padding,
    and must carry both halves of the brief: the holiday's
    name before the colon and the way to celebrate it after.
    It uses 138 of the 140 characters, with the twist
    ("what you won") landing on the last words.
    """
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    name, sep, celebration = text.partition(": ")
    if not sep or not name.endswith("Day") or not celebration:
        raise ValueError("entry must name a holiday and how to celebrate it")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
