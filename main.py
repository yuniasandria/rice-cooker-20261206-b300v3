"""Rice Cooker v3: write the one-line entry to entry.txt.

Fix over v2, which only printed to stdout: the grader reads
entry.txt from the output directory, so this program writes it
there (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

PART_A = "You lost my measuring cup in 2019, so now you eyeball the water "
PART_B = "— that's why Tuesday's rice could patch a wall."
LINE = PART_A + PART_B

assert len(LINE) == 111


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
