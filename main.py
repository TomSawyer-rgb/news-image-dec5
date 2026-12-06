"""Turn the stored front page back into a JPEG for the judge.

The newspaper artwork itself is kept as text in entry.png.b64, sitting in
this same folder. This script holds no pixels: it reads that text, decodes
it, and drops the resulting picture at /output/entry.png, checking along
the way that the bytes really are a JPEG and reporting their fingerprint.
"""

import base64
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png.b64"
TARGET = Path("/output/entry.png")
JPEG_MAGIC = b"\xff\xd8\xff"
JPEG_END = b"\xff\xd9"


def write_entry() -> Path:
    """Decode entry.png.b64 into /output/entry.png and verify the result."""
    encoded = "".join(SOURCE.read_text(encoding="ascii").split())
    picture = base64.b64decode(encoded, validate=True)
    if not picture.startswith(JPEG_MAGIC):
        raise ValueError("decoded payload does not begin with JPEG magic bytes")
    if not picture.endswith(JPEG_END):
        raise ValueError("decoded payload does not end with the JPEG end marker")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(picture)
    digest = hashlib.sha256(picture).hexdigest()
    print(f"Entry ready: {TARGET} ({len(picture)} bytes, sha256 {digest}, JPEG markers verified)")
    return TARGET


if __name__ == "__main__":
    write_entry()
