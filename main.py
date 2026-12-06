"""make.fun entry: Sum up 5 December's world news in one image.

Writes the bundled front-page image to /output/entry.png.
The image is stored as base64 text (entry.png.b64) so the repository
stays text-only; decoding it reproduces entry.png byte for byte.
No network, no randomness: every run writes the same bytes.
"""
import base64
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png.b64")
    with open(src, "r", encoding="ascii") as f:
        data = base64.b64decode(f.read())
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
