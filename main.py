"""One Line From a Houseplant That Has Given Up.

Final v2: refuses the owner's rescue instead of begging — quiet
resignation, three dry months of abandoned watering, the specific
surrender of rehearsing being plastic, twist in the final clause.
Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt.
Pure stdlib, no trailing newline.
"""

import os

ENTRY = (
    "Don't move me to the sunny corner now. I've spent three dry "
    "months rehearsing being plastic, and I'm finally good at it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
