#!/usr/bin/env python3
import re
import sys

if len(sys.argv) != 3 or not sys.argv[1]:
    print("none")
else:
    matches = re.findall(re.escape(sys.argv[1]), sys.argv[2])
    if not matches:
        print("none")
    else:
        print(len(matches))
