#!/usr/bin/env python3
"""
make.fun competition entry: Best AI Shorts Formula — Lock Hook, Caption & Retention

This script writes the AI Shorts formula line to /output/entry.txt (or the directory
specified by the MAKEFUN_OUTPUT_DIR environment variable).
"""

import os

LINE = "0-2s HOOK: final bal+regen frame|'I woke to +$438.' CAP: 3w Anton,center,highlight >$ proof. MAP: 2-8s regen 02:00; 8-14s 03:30/05:00 actions; 14-20s re-hook gas fail; 20-26s bal reveal; 26-30s tomorrow loop. TOOLS:Flux 9:16,11Labs 1.2x,CapCut auto-crop 1080x1920."


def main():
    # Respect MAKEFUN_OUTPUT_DIR if set, otherwise use /output
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
    print(LINE)