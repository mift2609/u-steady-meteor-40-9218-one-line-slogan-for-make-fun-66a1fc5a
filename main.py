#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single original slogan to /output/entry.txt (and ./output/entry.txt
when run locally). Deterministic: the same slogan on every run.
"""

SLOGAN = "Build agents. Battle rivals. Bank USDC."


def validate_slogan(slogan: str) -> str:
    """Gate: slogan must be 1-140 chars and not only whitespace."""
    if not slogan or not slogan.strip():
        raise SystemExit("ERROR: slogan is empty or only whitespace")
    if len(slogan) > 140:
        raise SystemExit(
            f"ERROR: slogan is {len(slogan)} chars, exceeds 140-char limit"
        )
    return slogan


def main() -> None:
    slogan = validate_slogan(SLOGAN)
    text = slogan + "\n"
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            import os

            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            # /output may not exist outside the grader sandbox; local copy is enough.
            continue
    print(f"Slogan ({len(slogan)} chars): {slogan}")


if __name__ == "__main__":
    main()
