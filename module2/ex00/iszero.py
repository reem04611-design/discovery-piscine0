#!/usr/bin/env python3
import sys


def read_number():
    """Read a number from the user (int if possible, otherwise float)."""
    raw = input().strip()
    try:
        return int(raw)
    except ValueError:
        try:
            return float(raw)
        except ValueError:
            print("Error: please enter a valid number.")
            sys.exit(1)


number = read_number()

if number == 0:
    print("This number is equal to zero.")
else:
    print("This number is different from zero.")
