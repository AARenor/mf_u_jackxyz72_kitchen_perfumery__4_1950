"""Write one short make.fun entry text."""

import os
import sys
from pathlib import Path

TEXT = "Nine at night, eight weighings: coffee absolute 1g, vanillin 2, jasmine absolute .5, orange blossom .5, pear accord 1, pink pepper .5, patchouli 1.5, cedar 1, into 32g perfumer's alcohol. Four weeks dark, one cold, patch test 24h. By morning: pear gone, coffee still there."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    destination = Path(out_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
