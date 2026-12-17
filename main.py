#!/usr/bin/env python3
"""Wi-Fi Router Confesses — one-line entry for make.fun.

The router finally confesses why it dies at the worst moment
every night, in a single deadpan sentence.
"""
import os

LINE = (
    "Every night I die a little earlier — 11:52, 11:47, 11:41 — "
    "that's not failure, that's me resigning in installments."
)


def confession():
    """Return the router's one-line confession."""
    return LINE


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(confession() + "\n")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
