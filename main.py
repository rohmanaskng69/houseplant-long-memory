# The Houseplant's Long Memory — make.fun entry
# One line: the note a neglected houseplant leaves for the person
# who forgot to water it. Polite on the surface, cutting underneath.
# The soil keeps the diary: water, hope, dust — then "Do carry on."
# Writes the line to /output/entry.txt (the sealed gate reads that
# file: UTF-8, 1-200 chars) and also prints it to stdout.

import os

LINE = "The soil has kept a diary too: November 19, water. November 20, hope. December 10, dust. Do carry on."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
