#!/usr/bin/env python3
import sys

params = sys.argv[1:]
if len(params) == 0:
    print("none")
else:
    for param in params:
        if param.find("ism", len(param) - 3) != -1 and len(param) >= 3:
            continue
        print(f"{param}ism")
