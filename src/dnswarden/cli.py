from __future__ import annotations

import argparse
from pathlib import Path
from .core import compile_hosts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compile hosts-style DNS blocklists.")
    parser.add_argument("files", nargs="+")
    args = parser.parse_args(argv)
    print(compile_hosts([Path(path).read_text(encoding="utf-8") for path in args.files]), end="")
    return 0
