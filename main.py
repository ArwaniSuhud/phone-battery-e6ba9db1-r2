#!/usr/bin/env python3
"""Write one line in the voice of a phone battery down to its last 3%.

The line is the whole entry: a deadpan verdict on the choice that drained
the battery, built on one small, recognisable moment instead of a list of
complaints.
"""

import os

LINE = (
    "At 3%, I'd like it noted you used my flashlight to find "
    "the charger in your other hand."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        previous_umask = os.umask(0o022)
        try:
            os.makedirs(output_dir, mode=0o755, exist_ok=True)
        finally:
            os.umask(previous_umask)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
