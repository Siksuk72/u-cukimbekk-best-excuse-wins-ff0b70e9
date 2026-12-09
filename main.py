#!/usr/bin/env python3
"""Best Excuse Wins — one-line deadline excuse writer.

Writes exactly one sentence to /output/entry.txt: the funniest excuse
for missing a deadline, blurted the way a real person would say it,
with the laugh landing on a sudden turn at the very end.
"""

import os

# Parent pass: entrypoint re-verified locally; entry text kept byte-exact.

LINE = "I missed the deadline because I set three reminders, and all three reminded each other instead of me."

MAX_CHARS = 140


def main() -> None:
    # Gate checks, enforced before anything is written.
    assert isinstance(LINE, str) and LINE.strip(), "line must be non-blank"
    assert LINE == LINE.strip(), "no leading or trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    LINE.encode("utf-8").decode("utf-8")  # UTF-8 round-trip

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline


if __name__ == "__main__":
    main()
