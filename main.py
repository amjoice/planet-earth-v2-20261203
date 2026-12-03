#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes one patch-note line for Planet Earth v2.0 to /output/entry.txt.

Ten candidates were drafted and sparred pairwise against the published
judge brief, in its own order: a genuine patch note first, then a
specific-surprise laugh, a sharp idea recasting a true annoyance as a
software change, a straight engineer's face, and a one-line landing.
The winner — a deprecation notice for stable coastlines — beat the
runner-up (tectonic plates defragmenting without warning) because it
needs no technical knowledge to land, and was then iterated through five
versions. In the final wording "Deprecated" commits to the changelog
fiction, "stable" is the quiet lie, "existing installations" is the turn
(homes treated as software), and "before end of support" keeps it a
patch note rather than a complaint. 96 of the 180 characters the gate
allows; no explanation, no stand-up voice.

Pure standard library, deterministic, no network, no secrets.
"""

import os

PATCH_NOTE = (
    "Deprecated: stable coastlines. Existing installations must "
    "migrate inland before end of support."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PATCH_NOTE)


if __name__ == "__main__":
    main()
