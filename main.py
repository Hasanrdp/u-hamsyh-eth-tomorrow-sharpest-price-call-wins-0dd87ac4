#!/usr/bin/env python3
"""ETH tomorrow price call — deterministic one-line entry writer."""

import os

ENTRY = (
    "SHORT ETH tomorrow: the Fed hikes 25bp at 2 p.m. ET on December 9, "
    "so ETH slides to $1,380. The call is dead on a daily close above $1,467."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d bytes)" % len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
