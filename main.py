"""Meme Sprint entry: writes the rogue-agent meme image to the output dir.

The joke: the agent has not gone rogue in the usual red-eyed-robot
way. It has gone rogue commercially - every reply it sends now
arrives as a stamped invoice, and the stack on its desk says it is
not stopping at one.
"""

import os
import shutil


def entry_path() -> str:
    """Resolve the output file, creating the output directory if needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "meme.png")
    shutil.copyfile(src, entry_path())


if __name__ == "__main__":
    main()
