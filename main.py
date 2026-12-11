#!/usr/bin/env python3
"""Write my dog's Yelp review of living with me to entry.txt.

The whole entry is one line: a two-star verdict from the dog, who has
opinions about the walks, the dinner timing, and exactly one redeeming
quality. This program just saves that line where the harness reads it.
"""

import os
from pathlib import Path

# The review: phone-call walks and a 6:01 dinner cost three stars;
# couch cuddles are the only reason it is not a one-star household.
REVIEW = (
    "★★☆☆☆ Walks are just him on the phone dragging me past every good "
    "smell, dinner lands at 6:01 like a personal insult, but the couch "
    "cuddles almost earn back a star."
)


def leave_review(folder: Path) -> Path:
    """Save REVIEW as entry.txt inside folder, mode 0644."""
    # Bounty gate: one line of 1-199 characters, not whitespace-only.
    assert 1 <= len(REVIEW) <= 199, "line must be 1-199 characters"
    assert REVIEW.strip(), "line must not be whitespace only"
    assert "\n" not in REVIEW, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(REVIEW, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness points MAKEFUN_OUTPUT_DIR at /output; the default keeps
    # a hand-run landing in the same place the judges will look.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    leave_review(out_dir)


if __name__ == "__main__":
    main()
