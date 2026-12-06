"""news-image-20261206 — entry runner (Python 3.13, standard library only).

The front page was drawn with Pillow in the recording session and saved as
entry.png. At grading time the container has no third-party packages, so this
script only copies that PNG to $MAKEFUN_OUTPUT_DIR. The Pillow import is
guarded: when Pillow is absent the copy still happens via shutil.

Revision (6 Dec, after the first local check): the copy is now verified —
the source must start with the PNG magic bytes, and the copied file must
match the source in size and magic bytes, so a corrupt or truncated image
fails loudly instead of reaching the grader.
"""
import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

try:
    from PIL import Image  # noqa: F401  (optional; never required)
    HAVE_PIL = True
except ImportError:
    HAVE_PIL = False


def _check_png(path):
    """Raise unless path starts with the PNG magic bytes."""
    with open(path, "rb") as fh:
        head = fh.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise ValueError("not a PNG file: %s" % path)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    _check_png(src)
    if HAVE_PIL:
        with Image.open(src) as im:
            im.load()
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise ValueError("copied entry.png size mismatch")
    _check_png(dst)


if __name__ == "__main__":
    main()
