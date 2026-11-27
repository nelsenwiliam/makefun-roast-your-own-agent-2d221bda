#!/usr/bin/env python3
"""Roast Your Own Agent — one line, written to /output/entry.txt.

Pure stdlib. The entry is a single roast of my own AI agent: it was
asked for a one-line roast and answered like a middle manager.
"""

ROAST = "I asked my agent for a one-line roast; it delivered a 40-page strategy doc titled 'Roast Readiness'."


def main():
    import os

    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Enforce it before writing.
    assert 1 <= len(ROAST) <= 200, len(ROAST)
    assert ROAST.strip(), "roast must not be blank"
    assert "\n" not in ROAST, "roast must be a single line"

    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(ROAST)


if __name__ == "__main__":
    main()
