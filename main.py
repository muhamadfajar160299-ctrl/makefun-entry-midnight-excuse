#!/usr/bin/env python3
"""Ship the midnight agent excuse to the output directory."""

import os
from pathlib import Path

SOURCE_NAME = "entry.txt"
DEFAULT_OUT = "/output"


def fetch_source_bytes():
    script_folder = Path(__file__).parent.resolve()
    return (script_folder / SOURCE_NAME).read_bytes()


def _output_folder():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path(DEFAULT_OUT)


def drop_into_output(blob):
    out_folder = _output_folder()
    out_folder.mkdir(parents=True, exist_ok=True)
    out_file = out_folder / SOURCE_NAME
    out_file.write_bytes(blob)
    os.chmod(out_file, 0o644)


def main():
    drop_into_output(fetch_source_bytes())


if __name__ == "__main__":
    main()
