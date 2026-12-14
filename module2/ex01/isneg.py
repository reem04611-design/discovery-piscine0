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
    print("This number is both positive and negative.")
elif number < 0:
    print("This number is negative.")
else:
    print("This number is positive.")
