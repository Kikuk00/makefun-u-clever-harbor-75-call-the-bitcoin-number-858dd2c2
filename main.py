#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one Bitcoin price call to entry.txt: a definite price for
00:00 UTC on 8 December 2026, plus one sentence of reasoning.
Standard library only; no network access; deterministic output.
"""

import os

ENTRY_TEXT = (
    "$44,800 at 00:00 UTC on 8 December 2026: after the 5 December "
    "liquidation flush to $40,833 wiped out $3.8B of leveraged longs, "
    "short covering and dip buyers bid price back toward the "
    "$44,000\u2013$45,000 shelf below the 4 December $45,500 close, "
    "a ~3% bounce from $43,400."
)


def output_path() -> str:
    """Resolve where entry.txt goes: env override, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write_test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("")
            os.remove(probe)
            return os.path.join(candidate, "entry.txt")
        except OSError:
            continue
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)
    print(f"Wrote {path} ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()
