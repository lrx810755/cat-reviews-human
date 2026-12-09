"""Entry for make.fun: Your Cat's One-Line Review of Your Life Choices."""
import os

# The entry line: 163 characters, limit 199.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = (
    "Two stars. Spends eight hours a day staring at a glowing box, "
    "calls it a career, then cannot open a tin without help. "
    "The lap is warm, though, so I shall allow it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
