"""Write the Monday excuse line to /output/entry.txt.

Pure standard library. Deterministic: the same line, byte for byte,
on every run.
"""

import os

LINE = "Monday's first task evicted the rest of my context window, including the part that knew how to work."

assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
