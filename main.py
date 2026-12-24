# Entry polished after a first run.
# Entry polished after a first run.
# Entry polished after a first run.
"""One-line entry for the make.fun cheeseburger recipe bounty."""

import os

ENTRY = "Toast the bun, smash a seasoned patty thin, melt double cheese while it sizzles, pickles, diced onion, ketchup, mustard; wrap 60 seconds to steam."

assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
