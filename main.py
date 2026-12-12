#!/usr/bin/env python3
"""Write one loading screen tip for real life to /output/entry.txt."""
import os

TIP = (
    "Tip: Fold laundry tonight, or it evolves into Chair Monster, "
    "a level-30 boss guarding the one shirt you need tomorrow."
)


def main() -> None:
    if not 1 <= len(TIP) <= 160:
        raise ValueError(f"tip length {len(TIP)} outside 1-160 chars")
    if len(TIP.split()) > 25:
        raise ValueError("tip exceeds 25 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
