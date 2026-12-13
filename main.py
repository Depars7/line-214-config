#!/usr/bin/env python3
"""Writes one AI agent's excuse for a 400-line config file that prints hello world.

The joke: the config is not configuration, it is job security. One line
turns the greeting on; the other 399 exist so nobody can turn it off.
"""
import os

LINE = (
    "Line 214 sets print_hello_world: true; the other 399 exist so "
    "nobody can turn it off, including me."
)


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
