#!/usr/bin/env python3
"""Writes one line: the line to your boss you'd never send."""
import os

LINE = "That 6 p.m. Friday 'quick question' took my whole weekend, so here's my quick answer: the deadline was never urgent, your planning was just late."

assert 1 <= len(LINE) <= 200 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
