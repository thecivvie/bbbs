#!/usr/bin/env python3
"""
strip_ansi.py — Remove ANSI/VT100 escape codes from a file and write plain text.

Handles both proper ESC-prefixed sequences and bare [ sequences (common in
raw terminal captures where the ESC byte was dropped).

Cursor-positioning sequences ([row;colH) are converted to newlines so that
screen-oriented output (e.g. binkd node listings) is reconstructed correctly.

Usage:
    python3 strip_ansi.py input.txt [output.txt]

If no output file is given, the result is written to stdout.
"""

import re
import sys


def strip_ansi(text: str) -> str:
    # Split on cursor-position sequences to restore line breaks
    lines = re.split(r'\x1b?\[\d+;\d+H', text)
    cleaned = []
    for line in lines:
        # Strip all remaining escape sequences: [K, [2J, colour codes, etc.
        line = re.sub(r'\x1b?\[[\d;]*[a-zA-Z]', '', line)
        line = line.strip()
        if line:
            cleaned.append(line)
    return '\n'.join(cleaned)


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} input_file [output_file]", file=sys.stderr)
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None

    with open(input_path, 'r', encoding='utf-8', errors='replace') as f:
        raw = f.read()

    clean = strip_ansi(raw)

    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(clean + '\n')
        print(f"Written to {output_path}")
    else:
        sys.stdout.write(clean + '\n')


if __name__ == '__main__':
    main()
