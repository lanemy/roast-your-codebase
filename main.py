#!/usr/bin/env python3
"""Entry for make.fun bounty
'One Line, No Mercy: Roast Your Codebase'.

Writes exactly one roast line (158 chars, under the 180 limit)
to /output/entry.txt. No network access needed. Deterministic.
"""

LINE = (
    "My most familiar codebase is one Python file that writes "
    "a single line to a text file, has no tests, and a README "
    "promising a refactor that will never happen."
)

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
