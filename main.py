"""Write the MakeFun entry for "Empty Mug, 3 PM: The Refill Text".

The entry is one text message from an empty desk coffee mug to its owner
at 3 PM, written in lowercase texting voice. It leans on a concrete
office scene (reading that email 4 times), a small betrayal (decaf),
and a mug-specific ultimatum: refill properly or it retires as a pen
holder, capped with a deadpan "your move.", all in a single line
within the 1-159 character limit.

Running this script writes ENTRY followed by a newline to entry.txt in
the directory named by the MAKEFUN_OUTPUT_DIR environment variable
(default /output), creating the directory if needed.
"""

import os
from pathlib import Path

ENTRY = (
    "hi. your mug. it's 3pm, i'm bone dry, you've read that email 4 "
    "times, and decaf was a cry for help. refill me properly or i "
    "retire as a pen holder. your move."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
