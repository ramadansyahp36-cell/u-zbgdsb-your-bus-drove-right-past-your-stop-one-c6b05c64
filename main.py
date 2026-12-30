#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to /output/entry.txt.

The bounty gate is UTF-8 text of 1 to 280 characters, not only white
space, and the judge brief wants exactly one sentence in the bus's own
voice. The sentence below is spoken by the bus itself: it admits it saw
the rider waving, piles up two small everyday details (fogged mirrors,
a driver mid-sneeze), then turns on the last clause -- after 214
faithful stops, it wanted to be chased for once.
"""

import hashlib
import os
import sys

SENTENCE = (
    "I did see you waving, but my mirrors were fogged, my driver was "
    "mid-sneeze, and after stopping for you 214 times I wanted to know "
    "what being chased felt like."
)


def main() -> int:
    # The harness mounts /output; grade-local's process driver instead
    # hands the directory over as MAKEFUN_OUTPUT_DIR. An explicit
    # argument wins over both, which is how the local tests run it.
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        out_path = "/output/entry.txt"
    text = SENTENCE
    # Gate checks, mirroring the bounty rules.
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"gate: {len(text)} characters, need 1-280")
    if not text.strip():
        raise SystemExit("gate: text is only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("brief: exactly one sentence")
    data = (text + "\n").encode("utf-8")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(data)
    with open(out_path, "rb") as fh:
        back = fh.read()
    if back != data:
        raise SystemExit("read-back mismatch")
    print(f"{len(text)} chars sha256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
