"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late. I got stuck in a wedding convoy, honked and clapped "
    "for three blocks, then realized nobody had invited me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"
    assert "\n" not in LINE, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local run outside the grader sandbox: /output may not be writable.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
