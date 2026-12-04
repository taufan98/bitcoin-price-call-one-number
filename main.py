#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Writes one short Bitcoin price forecast for 21:00 WIB (14:00 UTC) on
5 December 2026 to /output/entry.txt.

Deterministic and offline: the forecast is grounded in the live market as of
4 Dec 2026 ~10:45 WIB (BTC ~$52,500, -11% on 3-4 Dec to a 28-month low near
$51,000 after US quantum-encryption/NSA warnings wiped ~$200B off crypto and
liquidations topped $2.64B; 3 Dec close ~$51,956, 2 Dec close ~$58,935;
7-day range ~$51,800-$61,639; $49,500 the key level below) and baked into
the program, so the grading sandbox (which has no network) reproduces it
byte for byte.
"""

import os

FORECAST = (
    "BTC/USD $54,200 at 21:00 WIB 5 Dec 2026. The 11% Dec 3\u20134 flush to "
    "~$51,000 on quantum FUD and $2.64B liquidations exhausted forced sellers; "
    "the low held twice. The oversold bounce retraces ~40% of the "
    "$58,935\u2013$51,000 drop. A close under $49,500 voids this and opens $44,000."
)


def main() -> None:
    # The gate requires 1-280 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(FORECAST) <= 280, f"forecast is {len(FORECAST)} chars"
    assert FORECAST.strip(), "forecast must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    # Verify the file on disk is exactly the forecast the gate will read.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == FORECAST, "written entry differs from forecast"
    print(f"Wrote {len(FORECAST)} chars to {path}")


if __name__ == "__main__":
    main()
