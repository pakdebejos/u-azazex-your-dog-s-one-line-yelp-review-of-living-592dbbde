"""Staff of One, Walk Pending: one-line entry for make.fun.

The program writes exactly one line - a dog's Yelp review of living with its human - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 142 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = "★★★★☆ Cozy place, loyal staff of one, unlimited ear scratches; deducting a star because 'walk' is said out loud far more often than it's done."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
