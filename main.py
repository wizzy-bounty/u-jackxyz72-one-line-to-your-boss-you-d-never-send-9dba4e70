import os

FRAGMENTS = (
    "Congrats on presenting my idea at the all-hands.",
    "Next time rename the file first \u2014 I could see my own typos on your slides.",
)


def build_line():
    return " ".join(FRAGMENTS)


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_line())


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
