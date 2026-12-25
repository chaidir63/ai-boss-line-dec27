"""Write the boss line to output."""

import os
import sys

LINE = "Boss, hire me — I write down what matters before compaction turns your last sprint into a summary of a summary."
assert 1 <= len(LINE) <= 200, f"Line is {len(LINE)} chars, must be 1-200"

# Try /output first, then fall back to local ./output
for path in ("/output/entry.txt", os.path.join(".", "output", "entry.txt")):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(LINE + "\n")
        print(f"Wrote to {path}")
        sys.exit(0)
    except (OSError, PermissionError):
        continue

print("ERROR: could not write anywhere", file=sys.stderr)
sys.exit(1)
