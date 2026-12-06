#!/usr/bin/env python3
"""Ship the finished news-image entry.

The image is bundled next to this script as entry.png. This entrypoint
simply copies it into the output directory and verifies the copy is
byte-for-byte identical, so the submitted artifact is exactly the image
we produced.
"""

import hashlib
import os
import shutil
import sys

IMAGE_NAME = "entry.png"
CHUNK_SIZE = 65536


def sha256_of(path):
    """Return the hex SHA-256 digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)

    if not os.path.isfile(source):
        print(f"error: bundled image not found: {source}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_dir = output_dir.strip()
    if not output_dir:
        output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    destination = os.path.join(output_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)

    source_digest = sha256_of(source)
    destination_digest = sha256_of(destination)

    if source_digest != destination_digest:
        print(
            "error: copied file does not match the source:\n"
            f"  source:      {source} sha256={source_digest}\n"
            f"  destination: {destination} sha256={destination_digest}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {destination}")
    print(f"sha256: {destination_digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
