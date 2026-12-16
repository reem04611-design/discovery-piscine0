#!/usr/bin/env python3
import re, sys
a = sys.argv[1:]
n = len(re.findall(re.escape(a[0]), a[1])) if len(a) == 2 else 0
print(n or "none")
