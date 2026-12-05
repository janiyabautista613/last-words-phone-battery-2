"""Last Words of a Phone Battery at 1%.

Writes the battery's final line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only, no network.
"""

import os

LINE = (
    "I gave you 100% and you blew it on TikTok at 3 a.m. "
    "Tell the charger I loved it. Tell the Wi-Fi "
    "it never loved me back."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
