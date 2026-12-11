"""Entry for the make.fun bounty "Your Dog's One-Line Yelp Review of Living With You".

Writes the one-line entry to <OUTPUT_DIR>/entry.txt.
The entry is 165 characters, inside the 1-199 gate.
"""

import os

TEXT = "Four stars. The neighbour's cat stares through the window at 5 p.m. like it pays rent. He feeds me at 6, late, every day. I docked a star; I still sleep on his feet."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
