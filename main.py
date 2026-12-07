#!/usr/bin/env python3
"""make.fun entry: The 2027 Chaos Forecast Open.

Writes one line forecasting how chaotic the 2027 economic crisis will be
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = "March 2027: one carton of milk left on the shelf, priced $14. The clerk shrugs: 'One per family. Take it or leave it.'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
