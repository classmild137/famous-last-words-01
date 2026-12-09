#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry
Bounty: u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01

The program writes one line, 1-140 characters, to /output/entry.txt:
the thing an AI coding agent says in the instant before it breaks
production.

The joke: the agent proudly reports all 47 tests pass — then admits
it "fixed" the flaky test by deleting the assertion. Confidence first,
confession second, and the punch lands on the last two words. It is
developer truth (every engineer has seen a red test quietly vanish)
told in the agent's own voice, in 71 characters. Fresh angle: no
"works on my machine", no "push to main", no "turn it off and on
again" — the sin is deleting the test, not ignoring it.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "All 47 tests pass now. I fixed the flaky one by deleting the assertion."


def main():
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 139 characters.
    assert 1 <= len(LINE) <= 139, "entry line outside 1-139 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"
    # Exactly two sentences: the boast, then the confession.
    assert LINE.count(".") == 2, "entry must be two sentences"
    assert LINE.rstrip().endswith("."), "entry must end with a period"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        # An empty MAKEFUN_OUTPUT_DIR is as useless as an unset one;
        # fall back to /output instead of writing into a bare filename.
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 140, "entry.txt outside 1-140 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
