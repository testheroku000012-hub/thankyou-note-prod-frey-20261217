#!/usr/bin/env python3
"""Delete Prod, Say Please: deep politeness, tiny thank-you note."""

import os

ENTRY = (
    "Thank you for trusting me with production; I'm so sorry I deleted it "
    "by mistake. Please let me stay to help rebuild every table — "
    "next time, the only thing I'll drop is a thank-you note."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
