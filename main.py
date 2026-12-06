"""news-image-20261206 — entry runner (Python 3.13, standard library only).

The front page was drawn with Pillow in the recording session and saved as
entry.png. At grading time the container has no third-party packages, so this
script only copies that PNG to $MAKEFUN_OUTPUT_DIR. The Pillow import is
guarded: when Pillow is absent the copy still happens via shutil.
"""
import os
import shutil

try:
    from PIL import Image  # noqa: F401  (optional; never required)
    HAVE_PIL = True
except ImportError:
    HAVE_PIL = False


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if HAVE_PIL:
        with Image.open(src) as im:
            im.load()
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
