#!/usr/bin/env python3
import sys
a = sys.argv[1:]
print("\n".join(a[::-1]) if len(a) > 1 else "none")
