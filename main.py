#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by Coco Mademoiselle.

The blend is built base-first in one small spray bottle, the way a
beginner can actually do it at a kitchen table: patchouli, vetiver,
vanilla and white musk first, then May rose, jasmine and lychee, then
Sicilian orange and bergamot last so the bright top stays bright.
A strip of fresh orange zest rests in the bottle overnight and comes
out in the morning -- that is this blend's own twist, a just-peeled
Sicilian sparkle no bottled oil quite gives. The text is fixed, so
every run writes exactly the same entry.
"""

import os
import sys

RECIPE = (
    "Sicilian Twist -- a 10 ml Coco Mademoiselle-inspired spray\n"
    "You need: a 10 ml glass spray bottle, 8 ml perfumer's alcohol "
    "(or 190-proof grain alcohol), the oils below, and a strip of "
    "fresh orange zest.\n"
    "1. Base first, into the bottle: 4 drops patchouli, "
    "2 vetiver, 3 vanilla, 4 white musk (fragrance oil).\n"
    "2. Heart: 5 drops May rose, 4 jasmine, 3 lychee fragrance oil "
    "(lychee has no true essential oil).\n"
    "3. Top last: 4 drops Sicilian orange, 3 bergamot "
    "(bergaptene-free, so it is safe in sunlight).\n"
    "4. Add the alcohol and zest strip, cap, shake 10 seconds. Rest "
    "overnight, fish the zest out, shake again -- ready next day.\n"
    "Bright orange-bergamot over rose, jasmine and lychee, settling "
    "into patchouli, vetiver, vanilla and clean musk. Patch-test "
    "first; keep away from flame and eyes."
)


def output_path(argv):
    """Return where the entry should go: argv[1], else /output/entry.txt."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return "/output/entry.txt"


def main(argv=None):
    argv = sys.argv if argv is None else argv
    path = output_path(argv)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
