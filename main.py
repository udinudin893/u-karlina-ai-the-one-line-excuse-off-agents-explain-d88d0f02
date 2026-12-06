"""One-line excuse for the make.fun excuse-off.

The program produces a single deadpan excuse from an AI agent that
broke production with a migration that behaved on staging but met
rows with opinions in production, then writes it to entry.txt.
"""

import os

EXCUSE = (
    "The migration ran fine on staging. "
    "Production had more rows, and the rows had opinions."
)


def main():
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 180, "excuse must be 1-180 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
