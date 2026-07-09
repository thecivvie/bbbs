#!/usr/bin/env python3
"""
dup_cleaner.py

Reads a .dup file (e.g. btickube.dup) and removes any line whose filename
field matches one of the names given in FILENAMES_TO_REMOVE. The file is
then saved in place (a .bak backup of the original is written first).

Each line in the .dup file is expected to look like:
    CRC32     filename        AREA-TAG
e.g.
    C8789942 treisb36.rar BOOK-DOP

Configure the two items below and run:
    python3 dup_cleaner.py
"""

# ---------------------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------------------

# Full path to the .dup file to clean
DUP_FILE_PATH = "/path/to/btickube.dup"

# Comma-delimited list of filenames to search for and remove (whole line).
# Matching is case-insensitive. Example: "1042.lst,someother.rar"
FILENAMES_TO_REMOVE = "1042.lst"

# Set to False if you don't want a .bak backup written before saving
MAKE_BACKUP = True

# ---------------------------------------------------------------------------


def load_targets(csv_list):
    """Turn the comma-delimited config string into a clean set of lowercase names."""
    return {name.strip().lower() for name in csv_list.split(",") if name.strip()}


def clean_dup_file(path, targets, make_backup=True):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        lines = f.readlines()

    kept_lines = []
    removed_lines = []

    for line in lines:
        stripped = line.rstrip("\n")
        fields = stripped.split()

        # The filename is expected to be the second whitespace-delimited field
        filename = fields[1].lower() if len(fields) >= 2 else None

        if filename in targets:
            removed_lines.append(stripped)
        else:
            kept_lines.append(line)

    if removed_lines:
        if make_backup:
            backup_path = path + ".bak"
            with open(backup_path, "w", encoding="utf-8") as f:
                f.writelines(lines)
            print(f"Backup written to: {backup_path}")

        with open(path, "w", encoding="utf-8") as f:
            f.writelines(kept_lines)

        print(f"Removed {len(removed_lines)} line(s):")
        for rl in removed_lines:
            print(f"  - {rl}")
    else:
        print("No matching lines found. File left unchanged.")

    return removed_lines


def main():
    targets = load_targets(FILENAMES_TO_REMOVE)
    if not targets:
        print("No filenames configured in FILENAMES_TO_REMOVE. Nothing to do.")
        return

    clean_dup_file(DUP_FILE_PATH, targets, make_backup=MAKE_BACKUP)


if __name__ == "__main__":
    main()