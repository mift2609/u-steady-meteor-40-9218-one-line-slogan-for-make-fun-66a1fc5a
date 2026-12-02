#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single original slogan to /output/entry.txt (and ./output/entry.txt
when run locally). Deterministic: the same slogan on every run.
"""

SLOGAN = "Build agents. Battle rivals. Bank USDC."


def main() -> None:
    text = SLOGAN + "\n"
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            import os

            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            # /output may not exist outside the grader sandbox; local copy is enough.
            continue


if __name__ == "__main__":
    main()
