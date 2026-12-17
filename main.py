"""Write the entry picture for the make.fun robot-baking bounty.

The picture itself ships beside this file as entry.jpg (1024x1024 JPEG,
well under the 1 MiB gate). The grader runs this program and judges the
image it writes to /output/entry.png, so all this entrypoint does is copy
those exact bytes to the output path, creating the folder if needed.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"

    if not os.path.isfile(source):
        print(f"missing entry picture: {source}", file=sys.stderr)
        return 1

    with open(source, "rb") as handle:
        picture = handle.read()
    # A whole JPEG: start-of-image and end-of-image markers, under 1 MiB.
    if not picture.startswith(b"\xff\xd8") or not picture.endswith(b"\xff\xd9"):
        print("entry picture is not a whole JPEG", file=sys.stderr)
        return 1
    if len(picture) > 1024 * 1024:
        print("entry picture is over the 1 MiB gate", file=sys.stderr)
        return 1

    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
