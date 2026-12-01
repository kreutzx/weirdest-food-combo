"""Defend Your Weirdest Food Combo in One Line: write one defense to entry.txt."""

import os

ENTRY_TEXT = "I defend pisang goreng dipped in sambal at 2 a.m. on my grandmother's porch: the chili wakes the banana up, and now plain pisang goreng tastes asleep to me."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
