"""Write one funny sentence: the backup plan when the Wi-Fi dies.

The bounty gate accepts UTF-8 text of 1 to 240 characters. The entry
is a single sentence with no links, account names, personal details,
or file references, so it stands on its own as a repeatable joke.
"""

import os
from pathlib import Path

MAX_CHARS = 240

ENTRY = (
    "When the Wi-Fi dies, I unplug the router for ten solemn seconds, "
    "plug it back in like a surgeon restarting a heart, and if it still "
    "blinks red, we adopt it, name it Kevin, and tell it our secrets."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
