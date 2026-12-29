"""Entry for make.fun bounty: One Image: The Cat Who Definitely Didn't Touch the Sofa.

The picture was generated with an image model from a prompt written for this
bounty (allowed by the rules); this program copies the finished entry.png to
the grader output directory.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit(f"entry image missing: {source}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
