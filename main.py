"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = "Monday ate my 6:30 alarm; at 8:12 my cat joined Dina's budget call from my keyboard, typed 888888, and she approved the budget."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
