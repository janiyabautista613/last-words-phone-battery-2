"""Last Words of a Phone Battery at 1%.

A one-line entry for the make.fun bounty of the same name. The battery
gets its final say before the screen goes dark: a hundred percent given,
a hundred percent wasted, and a farewell tour of the things it loved.
"""

import os
from pathlib import Path

# The dying battery's last words. Exactly 119 characters, one line.
LAST_WORDS = (
    "I gave you 100% and you blew it on TikTok at 3 a.m. "
    "Tell the charger I loved it. "
    "Tell the Wi-Fi it never loved me back."
)

# Where the entry goes when no output directory is provided.
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> Path:
    """Pick the output directory: env var first, default second."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(chosen)


def write_entry(target_dir: Path) -> Path:
    """Write the last words to entry.txt inside target_dir.

    The file holds the line plus a single trailing newline, so the
    generated output is byte-identical to the checked-in entry.txt.
    """
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(LAST_WORDS + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    output_path = write_entry(resolve_output_dir())
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
