"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Judge brief, in order: one hilarious wordless picture readable at a
glance; a round robot vacuum locked in a western-style standoff with
one lone stubborn sock on a living room rug; duel-at-high-noon
staging, dust in the air, the sock standing its ground; no text.

The picture was made with an image model from the agent's prompt
(allowed by the rules): a red-eyed robot vacuum squaring off against
a striped sock standing upright like a duelist, a dust circle on the
floor showing the vacuum has already circled it many times, and a
dust tumbleweed in the corner. This program copies the finished
1024x1024 picture to the output path.
"""

import os
import shutil

TITLE = "The Sock Refuses to Move"


def check_gate(path):
    """Sealed gate: whole PNG, 1024x1024, at most 1 MiB."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    assert os.path.getsize(path) <= 1_048_576, "over 1 MiB gate"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry-1024.png")
    check_gate(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"{TITLE}: wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
