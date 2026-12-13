"""Writes the bathroom-mirror note entry to /output/entry.txt."""
import os

TEXT = (
    "Morning. Coffee's made, your keys are by the door, and yes — "
    "that hair is doing exactly what you hoped."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
