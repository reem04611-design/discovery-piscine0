#!/usr/bin/env python3
import sys


def shrink(s):
    print(s[:8])


def enlarge(s):
    print(s + "Z" * (8 - len(s)))


a = sys.argv[1:]
if not a:
    print("none")
for s in a:
    if len(s) > 8:
        shrink(s)
    elif len(s) < 8:
        enlarge(s)
    else:
        print(s)
