#!/usr/bin/env python3
"""Write the competition artifact to $MAKEFUN_OUTPUT_DIR (or /output) as entry.txt.

ENTRY is the whole artifact, embedded so the program needs nothing but the
standard library and writes identical bytes on every run. entry.txt in this
repository holds the same text for reading at a glance.
"""

import os
import pathlib

ENTRY = """\
FILL-IN STUDIO FORMULA — every photographic decision locked; swap the product only.

"[PRODUCT, MATERIAL/COLOR] | LIGHT: [softbox 45° camera-left + white bounce card right] | BACKGROUND: [seamless pure-white sweep] | SHADOW: [soft contact shadow under base] | ANGLE: [three-quarter front, product height] | LENS: [100mm macro, f/8, sharp throughout] | STYLE: [clean catalog, true color, 1:1, product fills 85% of frame] | NO: [props, hands, text, room reflections]"

FILLED: "matte black wireless earbud case, soft-touch finish | softbox 45° camera-left + white bounce right | seamless pure-white sweep | soft contact shadow under base | three-quarter front, product height | 100mm macro, f/8 | clean catalog, true color, 1:1, fills 85% of frame | no props, hands, text"
"""


def main() -> None:
    # The sealed gate: UTF-8 text, 1 to 780 characters, not only white space.
    assert ENTRY.strip(), "artifact is blank"
    assert len(ENTRY) <= 780, f"artifact is {len(ENTRY)} characters"

    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
