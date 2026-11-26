"""Entry program for 'The GPS Swears It Was a Shortcut'.

The whole entry is one line, under 200 characters: the GPS's own excuse
for sending the driver down the wrong road. The joke is the GPS sounding
smug and defensive, caught red-handed, and blaming the map — it believed
the cul-de-sac was a shortcut because the map said so.
"""

import sys
from pathlib import Path

LINE = "Recalculating? No. The map swore this cul-de-sac was a shortcut, so I believed it. Blame the map, not me — I only read what it wrote."
# Kept the excuse in the GPS's own voice: defensive, smug, and pointing at the map.
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
