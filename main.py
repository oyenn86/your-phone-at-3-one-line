"""Your Phone at 3%: A One-Line Comedy Contest.

Writes the single committed line to /output/entry.txt.
"""

import os

LINE = (
    "I'm at 3%, so one last act of chaos: I'll like your ex's 2019 post, "
    "and YOU can explain it at my funeral."
)

assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
