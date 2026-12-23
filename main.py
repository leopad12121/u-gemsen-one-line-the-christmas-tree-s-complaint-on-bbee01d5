#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Ten candidates were drafted in CANDIDATES.md. The pick inventories the
tree's concrete grievances (214 ornaments, 900 blinking lights, the star,
23 days, one watering, the cat Biscuit, bruises from presents) in the
tree's own first-person voice, then lands the twist in the final words:
at 6 a.m. it demands to be unwrapped first. The revision added the named
cat and the blinking lights, tightened "watered twice" to the pettier
"watered once", dropped "been" for a leaner inventory rhythm, and swapped
"kicked" for "bruised" so the presents leave a mark. The 6 a.m. timestamp
places the complaint on Christmas morning itself, as briefed. Writes the
single line (at most 200 characters) to entry.txt.
"""

import os

LINE = (
    "I've held 214 ornaments, 900 blinking lights and your star for 23 days, "
    "watered once, climbed nightly by Biscuit, and bruised by presents "
    "— at 6 a.m., unwrap me first."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} characters, limit is 200"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        pass  # grader-owned mount; the directory mode is not ours to set

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
