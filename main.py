# SPDX-License-Identifier: MIT
"""Write the pillow's one-line alibi to /output/entry.txt."""

import os

LINE = (
    "I kept quiet when you whispered your ex's name at 3:12 a.m. "
    "beside your partner; that extra hour was my hush money, "
    "and you got off cheap."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(LINE)}")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
