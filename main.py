"""Third Morning, Empty Carton — one-sentence entry.

Writes the single sentence to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), exactly as the judge reads it.
"""

import os

LINE = "I'll remember the milk without writing it down, I tell myself, putting the empty carton back in the fridge for the third morning in a row."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
