#!/usr/bin/env python3
import sys


def downcase_it(s):
    return s.lower()


a = sys.argv[1:]
if not a:
    print("none")
for s in a:
    print(downcase_it(s))
