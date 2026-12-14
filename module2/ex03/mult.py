#!/usr/bin/env python3
import sys


def read_number(prompt):
    """Ask for a number (int if possible, otherwise float)."""
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        try:
            return float(raw)
        except ValueError:
            print("Error: please enter a valid number.")
            sys.exit(1)


first = read_number("Enter the first number:\n")
second = read_number("Enter the second number:\n")

result = first * second

print(f"{first} x {second} = {result}")

if result == 0:
    print("The result is positive and negative.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive.")
