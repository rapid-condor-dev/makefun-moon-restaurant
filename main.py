"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant — one fresh
idea, committed fully: the worst food in the solar system, in a dome with
the best view in it — to /output/entry.txt.
"""

import os

LINE = (
    "The food is rehydrated, gritty with regolith, and priced like it was "
    "flown in \u2014 which it was \u2014 but the dome's view of Earth, the brisk "
    "service, and the absurdity of paying for it make this the one "
    "reservation I would fight to keep."
)

# Gate: exactly one sentence, 1-240 characters, not only whitespace.
assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 240, f"entry length {len(LINE)} out of range 1-240"
assert LINE.count(".") == 1 and LINE.rstrip().endswith("."), (
    "entry must be a single sentence ending in a period"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
print(LINE)
