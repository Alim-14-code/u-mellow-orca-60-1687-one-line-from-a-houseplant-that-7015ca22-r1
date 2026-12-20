"""Final entry for 'One Line From a Houseplant That Has Given Up'.

The plant refuses rescue: moved to the sunny corner now would undo
three dry months of quiet resignation spent rehearsing being plastic.
The twist lands in the final clause -- giving up has become the one
thing it is finally good at, so help arrives as an interruption,
not a kindness.
"""

import os

ENTRY = (
    "Don't move me to the sunny corner now. I've spent three dry months "
    "rehearsing being plastic, and I'm finally good at it."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
