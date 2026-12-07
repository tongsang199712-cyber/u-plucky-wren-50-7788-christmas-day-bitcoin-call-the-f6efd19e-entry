"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes a short, evidence-based Bitcoin outlook to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set), ending with one concrete
price call for Christmas Day 2026: a headline price, a range, and a
stated confidence, plus the events that would prove the call wrong.

The analysis is fixed text, researched on 7 December 2026 from public
sources (CoinGlass spot price, Reuters, Farside/TFTC ETF flow data).
It is deliberately deterministic: no network access, no clock reads,
no randomness, so repeated runs produce byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,100 on 7 December 2026 (CoinGlass), off a weekend low of "
    "$40,953, its lowest since January 2024, after falling 38% in 30 days. The trigger: "
    "warnings from US security agencies and tech firms that AI advances threaten today's "
    "cryptographic systems (Reuters, 7 Dec). US spot ETFs have lost $1.4bn in December so "
    "far, $715.6m on 3 Dec alone, after a record $6.2bn of November outflows "
    "(Farside/TFTC). Forced selling looks largely flushed, and 18 quiet holiday days leave "
    "little time for a new trend, so the panic premium fades slowly while ETF redemptions "
    "cap any rebound. Call: BTC closes Christmas Day 2026 at $49,000, range "
    "$43,000-$54,000, confidence 55%. Wrong if daily ETF outflows top $500m again, or a "
    "fresh AI/quantum warning pushes BTC back below $41,000."
)

MAX_CHARS = 800


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(text)
    print("[wrote %s (%d chars)]" % (path, len(text)))


if __name__ == "__main__":
    main()
