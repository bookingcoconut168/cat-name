#!/usr/bin/env python3
"""Cat-name one-liner entry: writes one line to /output/entry.txt."""

LINE = "Biscuit \u2014 he earned it his first morning home, kneading my chest at 5 a.m. like bread dough, purring so loud he woke the neighbours, and he hasn't stopped since."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
