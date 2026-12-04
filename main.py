"""Write one original office joke as UTF-8 without a trailing newline."""

import os


JOKE = "Our company gave everyone a voice, then assigned an intern to mute us."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as entry:
        entry.write(JOKE)


if __name__ == "__main__":
    main()
