#!/usr/bin/env python3
"""Write the fridge complaint to /output/entry.txt. Entry for "Your Fridge's Funniest One-Line Complaint About You" (https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e), by @piratedyan-02."""
import os
from pathlib import Path
LINE = "You open me fourteen times a night like new snacks are spawning in there — pick something, I'm a fridge, not a streaming service with a cold open."
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
