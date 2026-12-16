#!/usr/bin/env python3
import sys
a = sys.argv[1:]
if a:
    print(f"parameters: {len(a)}")
    for s in a:
        print(f"{s}: {len(s)}")
else:
    print("none")
