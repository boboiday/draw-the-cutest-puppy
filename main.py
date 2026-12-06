#!/usr/bin/env python3
"""Hand the finished puppy picture to the grader.

The picture itself is drawn ahead of time by generate.py and shipped in
this repo as entry.png. This program only moves that file into the
place the grader reads from, then checks the copy is whole: right
magic bytes, right length, right digest. It uses nothing but the
standard library, so it runs on the grading image as-is.
"""

import hashlib
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
DEST_DIR = Path("/output")
DEST_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_BYTES = 124120
EXPECTED_DIGEST = (
    "660ae7866e8f9befd860b6259ec08e11528a48a6f213bbf73979165cc75f6591"
)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        return fail(f"missing {SOURCE_NAME} next to this program")

    head = source.read_bytes()[: len(PNG_MAGIC)]
    if head != PNG_MAGIC:
        return fail(f"{SOURCE_NAME} in the repo is not a PNG file")

    dest_dir = DEST_DIR
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / DEST_NAME

    shutil.copyfile(source, dest)

    data = dest.read_bytes()
    if data[: len(PNG_MAGIC)] != PNG_MAGIC:
        return fail("copied file does not start with PNG magic bytes")
    if len(data) != EXPECTED_BYTES:
        return fail(
            f"copied file is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_DIGEST:
        return fail("copied file digest does not match the rendered picture")

    print(f"ok: wrote {dest} ({len(data)} bytes, sha256 {digest[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
