"""One polite rule for the shared office microwave.

The whole entry is a single sentence, written exactly as it would
appear taped above the microwave door. Running this file puts that
sentence in entry.txt inside the output folder and prints it too.
The output folder can be overridden with MAKEFUN_OUTPUT_DIR, which
keeps local test runs from touching the harness output path.
"""

import os
from pathlib import Path

RULE = (
    "Please cover your soup, kind colleague: this microwave has "
    "already survived your fish, and it is far too polite to complain."
)


def output_folder() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    return Path("/output")


def write_entry(folder: Path) -> Path:
    # One sentence only, short enough for the taped-up sign. A real
    # check, not an assert, so python -O cannot skip the guard.
    if not 1 <= len(RULE) <= 180 or "\n" in RULE:
        raise ValueError("entry must be one short single-line sentence")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RULE, encoding="utf-8")
    return target


def main() -> None:
    write_entry(output_folder())
    print(RULE)


if __name__ == "__main__":
    main()
