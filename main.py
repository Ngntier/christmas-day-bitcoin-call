"""Christmas Day Bitcoin Call: a tight, evidence-based BTC outlook.

Writes the forecast to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Stdlib only; deterministic output.
"""

# The call in one breath: a battered market bounces on dip-buying, but the
# ETF money is still walking out the door — so the Christmas target stays a
# modest $48,000, not a moonshot, with a clear line that would prove it wrong.

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec, up ~7% in 24 hours after crashing "
    "to $40,953 over the weekend, its lowest since January 2024. It is still "
    "down ~21% on the week. The trigger was warnings from US security agencies "
    "and tech firms that AI advances threaten current encryption, sparking a "
    "flight from crypto. US spot ETFs confirm the exit: -$1.4bn net in December "
    "so far, including -$715.6m on 3 Dec, after a record -$6.2bn in November. "
    "The bounce looks technical: dip buyers defended $41,000, but ETF flows "
    "have not turned and year-end liquidity is thin. Call: $48,000 on "
    "Christmas Day, range $43,000-$52,000, confidence 55%. Wrong if BTC closes "
    "a day below $41,000, or ETF outflows top $500m on any day next week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
