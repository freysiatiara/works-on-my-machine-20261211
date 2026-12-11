#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt (stdlib only)."""

import os

LINE = (
    "— because my /etc/hosts has pointed prod at localhost since March; "
    "Dana found out at 9:04, mid-demo, when the CEO's test order charged "
    "my own card."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    """Gate guard: the entry must be one UTF-8 line of 1-200 characters."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError("entry exceeds the 200-character limit")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main():
    line = validate(LINE)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
