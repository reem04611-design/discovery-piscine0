#!/usr/bin/env python3
import sys
a = sys.argv[1:]
if not a:
    print("none")
for s in a:
    if not s.endswith("ism"):
        print(s + "ism")
