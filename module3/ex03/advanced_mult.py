#!/usr/bin/env python3

table = 0
while table <= 10:
    row = ""
    mult = 0
    while mult <= 10:
        if mult == 0:
            row = f"{table * mult}"
        else:
            row = f"{row} {table * mult}"
        mult += 1
    print(f"Table of {table}: {row}")
    table += 1
