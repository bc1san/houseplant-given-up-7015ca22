#!/usr/bin/env python3
"""One-line from a houseplant that has given up. Writes 1 line to /output/entry.txt."""
import os, sys
s = ("I've watched you water me with your tears instead of actual water "
     "for three months. I forgot what rain feels like. Send a leaf.")
assert "\n" not in s and len(s) <= 2000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(s)
print(f"{len(s)} chars OK")