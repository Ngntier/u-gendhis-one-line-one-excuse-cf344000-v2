"""One Line, One Excuse (v2).

Writes a single funny excuse sentence for a game studio that delayed
its biggest game yet again, to entry.txt in the make.fun output dir.
"""

import os

LINE = (
    # One sentence, 142 chars: a studio statement that starts professional
    # and quietly falls apart — the save system, not the devs, is the holdup.
    "We are delaying the game because our save system read its own early "
    "reviews, achieved sentience, and is now refusing to load on moral grounds."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
