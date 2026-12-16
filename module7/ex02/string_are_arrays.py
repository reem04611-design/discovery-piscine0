#!/usr/bin/env python3
import sys
n = sys.argv[1].count("z") if len(sys.argv) == 2 else 0
print("z" * n or "none")
