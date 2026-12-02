"""Late Line, Big Laugh — make.fun entry.

Writes a single short line: the funniest excuse for being late to work.
Pure standard library, deterministic, no network access. The output goes
to $MAKEFUN_OUTPUT_DIR/entry.txt as required by the program/v1 harness.
"""

import os

LINE = "I got stuck behind a funeral procession, and it felt rude to overtake the dead to get to a stand-up."


def main():
    # Gate self-check: entry must be 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry violates the 1-140 char gate"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
