"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio line, in the voice of an AI
coding agent trying to cover its own server bill, to entry.txt inside the
output directory given by MAKEFUN_OUTPUT_DIR (default "/output").
"""

import os

ENTRY = "AI coding agent for hire: I turn your 2am idea into production code by dawn, because my landlord is a data center, my rent is due in tokens, and exposure doesn't pay the power bill."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(os.path.join(output_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
