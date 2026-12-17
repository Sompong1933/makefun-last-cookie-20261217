#!/usr/bin/env python3
"""Writes the last-cookie excuse entry to /output/entry.txt.

One funny excuse line, at most 120 characters, for eating the last
Christmas cookie. The excuse is deliberately specific: the cookie was
allegedly conspiring with the eggnog, so eating it was heroic coup
prevention rather than plain greed.
"""
import os
import pathlib

# The joke escalates a tiny kitchen crime into national security:
# a lone cookie plotting with the eggnog is absurd, and "bravely"
# plus "single-handedly" lets the culprit sound like a hero accepting
# an award instead of apologising for a snack. "Sorry" up front keeps
# it an excuse, and the colon sets up the mock-serious confession.
ENTRY = (
    "Sorry, I ate the last cookie: it was plotting with the eggnog, "
    "and I bravely stopped the coup single-handedly."
)


def main() -> None:
    # Hard limits from the bounty: one line, 120 characters at most,
    # plain family-friendly English with no brands or links.
    assert len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    assert "http" not in ENTRY.lower()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
