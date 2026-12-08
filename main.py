#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

A small, deterministic program: it writes one 278-character Shorts
formula to entry.txt inside the output directory the harness provides.
The same bytes come out on every run, and nothing else is created.
"""

import os

# The formula, held in short pieces so the text stays readable here.
# Joined in order, the pieces form the entry exactly, with no trailing
# newline, so the file holds precisely 278 characters.
ENTRY = (
    "0-2s alarm 06:00, bal+$41; VO 'My AI farmed overnight—2am shocks.' "
    "Caps: word-by-word bold white, yellow $/nums, low-centre (CapCut); "
    "11Labs 1.1x; 9:16/30fps. 3-12s 02:00/03:30/05:00 1 line each; "
    "13-20s re-hook: failure; 21-28s balance; 29-30s next Q. "
    "Daily same alarm, new loop"
)


def main():
    """Write the formula to entry.txt and report success."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the directory only when it is missing; never remove it.
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
