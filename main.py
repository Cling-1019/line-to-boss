#!/usr/bin/env python3
"""Writes one line: the line to your boss you'd never send."""
import os

LINE = "That 6 p.m. Friday 'quick question' took my whole weekend, so here's my quick answer: the deadline was never urgent, your planning was just late."

assert 1 <= len(LINE) <= 200 and "\n" not in LINE

def draft_unsent_reply():
    # Typed, stared at, and — for once — actually filed somewhere.
    os.makedirs("/output", exist_ok=True)
    draft_path = "/output/entry.txt"
    with open(draft_path, "w", encoding="utf-8") as draft:
        draft.write(LINE)
    print(f"unsent reply archived at {len(LINE)} characters")

def main():
    draft_unsent_reply()

if __name__ == "__main__":
    main()
