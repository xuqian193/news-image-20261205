"""Ship the finished news image.

The picture itself was drawn beforehand and lives in this repository as
``entry.png``.  This script does not draw anything and it does not rebuild
anything: it simply carries that finished file into the output folder the
runner asked for, then proves the copy arrived intact.

How to run it::

    MAKEFUN_OUTPUT_DIR=/some/where python3 main.py

If ``MAKEFUN_OUTPUT_DIR`` is left unset the image lands in ``/output``.
"""

import hashlib
import os
import shutil
import sys

IMAGE_NAME = "entry.png"
ENV_VAR = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = "/output"


def _repo_dir():
    """Folder holding this script (and therefore the bundled image)."""
    return os.path.dirname(os.path.abspath(__file__))


def _source_path():
    """Full path of the image bundled with the repo."""
    return os.path.join(_repo_dir(), IMAGE_NAME)


def _target_dir():
    """Output folder from the environment, falling back to /output."""
    chosen = os.environ.get(ENV_VAR)
    if chosen is None or chosen.strip() == "":
        return FALLBACK_DIR
    return chosen


def _digest(path):
    """SHA-256 of a file, read in modest chunks."""
    summer = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            summer.update(chunk)
    return summer.hexdigest()


def _place_image(source, destination):
    """Copy the image, then check the copy matches the original byte for byte."""
    shutil.copyfile(source, destination)
    wanted = _digest(source)
    got = _digest(destination)
    if wanted != got:
        print(
            "ERROR: copied file does not match the source.\n"
            "  source:      %s (%s)\n"
            "  destination: %s (%s)"
            % (source, wanted, destination, got),
            file=sys.stderr,
        )
        return None
    return got


def run():
    """Copy entry.png into the output folder and verify the copy."""
    source = _source_path()
    if not os.path.isfile(source):
        print("ERROR: bundled image not found: %s" % source, file=sys.stderr)
        return 1

    folder = _target_dir()
    os.makedirs(folder, exist_ok=True)

    destination = os.path.join(folder, IMAGE_NAME)
    fingerprint = _place_image(source, destination)
    if fingerprint is None:
        return 1

    print("Wrote %s" % destination)
    print("sha256: %s" % fingerprint)
    return 0


if __name__ == "__main__":
    sys.exit(run())
