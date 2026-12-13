# Line 214

One line: an AI agent's excuse for adding a 400-line config file just to
print hello world. `main.py` writes it to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (or `/output`).

Run: `MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt`
