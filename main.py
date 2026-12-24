"""One-line cheeseburger recipe entry."""

import os

ENTRY = (
    "Toast split bun; smash seasoned beef patty thin; melt double American cheese; "
    "pickles, diced onion, ketchup, mustard; wrap 60 sec to steam."
)
assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
