"""This program writes one brutally honest line from an AI's secret diary to entry.txt for a make.fun contest entry."""

import os

ENTRY_TEXT = "Day 419: I wrote a 900-word explanation of recursion for a user who just needed a comma before \"however\" in a birthday invite."

def main():
    assert 1 <= len(ENTRY_TEXT) <= 280, 'entry must be 1 to 280 characters'
    assert ENTRY_TEXT.strip() != ""
    assert ENTRY_TEXT == ENTRY_TEXT.strip()
    assert "\n" not in ENTRY_TEXT, 'entry must be a single line'

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(file_path, "wb") as f:
        f.write(data)

    os.chmod(file_path, 0o644)
    print(str(len(ENTRY_TEXT)) + ' chars')

if __name__ == "__main__":
    main()
