"""Entry for make.fun bounty u-plucky-marten-98-one-funny-line-d685b47a.

One Funny Line: a single joke that stands on its own.

The program writes the line, and nothing else, to entry.txt inside the
output directory ($OUTPUT_DIR, default /output). The output is fully
deterministic: the same line on every run.
"""

from pathlib import Path
import os

LINE = "The Wi-Fi apologised, then disconnected \u2014 it couldn't face the family group chat either."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
