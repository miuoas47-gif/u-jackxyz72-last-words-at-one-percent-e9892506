"""Last Words at One Percent — a phone battery's final line.

Writes one line (the battery's last words at 1%) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
Deterministic: the same line on every run.
"""

import os

LINE = "I survived 400 charge cycles, one toilet, and 47 low-battery warnings you swiped away mid-scroll. This one's on you."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
