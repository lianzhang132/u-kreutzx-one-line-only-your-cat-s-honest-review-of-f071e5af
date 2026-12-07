"""One Line Only: Your Cat's Honest Review of You — entry program.

Writes one line, at most 120 characters, to /output/entry.txt: the
honest review a cat would give its human, covering the food service,
the closed doors and the laptop that is now a bed.
"""
import os

LINE = (
    "Two stars. The food arrives late, the doors stay shut, and the "
    "warm laptop is always taken away mid-nap."
)
MAX_CHARS = 120


def main():
    line = " ".join(LINE.split())
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "laptop" in line and "doors" in line and "food" in line
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()
