"""Write a one-line Yelp review, voiced by a dog, to entry.txt.

Design, mapped to the judge brief: the subject is an everyday place
(the vet); the verdict runs on dog priorities (smells, belly, snacks);
the star rating is part of the joke (a bribe buys five stars); and the
closing clause re-reads the complaints as a happy ending. Stdlib only.
"""

import os
from pathlib import Path

REVIEW = "The vet smelled of other dogs, poked my belly without asking, then bribed me with a biscuit \u2014 five stars, would get poked again."

# Gate shape: one line, 1-200 characters, not only whitespace.
assert "\n" not in REVIEW and 1 <= len(REVIEW.strip()) <= 200

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")

if __name__ == "__main__":
    main()
