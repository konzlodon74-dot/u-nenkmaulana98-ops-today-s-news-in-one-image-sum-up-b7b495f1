"""Entry point for the grader sandbox (stdlib only).

The image is pre-rendered locally by generator.py (Pillow) and shipped
in the repo as entry.png; this script just copies it to the output
directory so it runs where Pillow is unavailable.
"""

import os
import shutil
from pathlib import Path


def main():
    src = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
