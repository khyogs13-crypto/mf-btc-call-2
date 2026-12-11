"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: the call is fixed at build time from the tape on
11 Dec 2026 — BTC near $46,900 after a 6.8% slide, November CPI
sticky at 3.7%, and a hawkish Fed hike still repricing risk.
"""

import os
import sys

CALL = (
    "BTC closes tomorrow at $45,900 as sticky 3.7% CPI and the Fed's "
    "hawkish hike keep risk-off selling through the $46,754 support."
)


def main() -> int:
    call = CALL.strip()
    if not 1 <= len(call) <= 160:
        raise SystemExit(f"call is {len(call)} chars, must be 1-160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(call)
    return 0


if __name__ == "__main__":
    sys.exit(main())
