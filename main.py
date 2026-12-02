"""Where the GPS Finally Gives Up — make.fun entry.

Writes a single line to /output/entry.txt: the voice of a GPS device
giving up on its driver. Stdlib only, no network.
"""

import os

ENTRY = "You ignored my last four turns. I quit. Ask a local."

# Gate: a single non-empty line, 1-200 characters, no newline inside,
# and not whitespace-only.
assert ENTRY.strip(), "entry must not be blank"
assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing space"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
    os.path.abspath(__file__)
)

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
