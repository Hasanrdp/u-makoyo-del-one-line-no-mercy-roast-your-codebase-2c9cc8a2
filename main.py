"""One Line, No Mercy: Roast Your Codebase.

Writes the roast as a single line to $OUTPUT_DIR/entry.txt
(or /output/entry.txt), with no trailing newline.

Note: the roast contains two periods — one inside
"temp_final_v2_REAL.py" and the final one — so it is NOT
"exactly one sentence" by period count. The pin checks
length, bytes, sha256, single line, and trailing period.
"""

import hashlib
import os

ROAST = (
    "Every function is named doStuff, processData, or handleThing, "
    "and the only honest name in the repo is temp_final_v2_REAL.py."
)

EXPECTED_CHARS = 124
EXPECTED_BYTES = 124
EXPECTED_SHA256 = (
    "0fb2d87fa2a94f15ab5c58d15c0bec22c96edee34f3bb9b43cc019c4a784b7be"
)


def verify(text):
    """Check the roast against the pinned values; raise on mismatch."""
    data = text.encode("utf-8")
    assert len(text) == EXPECTED_CHARS, f"chars {len(text)} != {EXPECTED_CHARS}"
    assert len(data) == EXPECTED_BYTES, f"bytes {len(data)} != {EXPECTED_BYTES}"
    assert "\n" not in text, "roast must be a single line"
    assert text.endswith("."), "roast must end with a period"
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != {EXPECTED_SHA256}"
    return data


def main():
    data = verify(ROAST)
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
