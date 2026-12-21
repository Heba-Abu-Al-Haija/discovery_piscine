#!/usr/bin/env python3

original_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []

for value in original_list:
    if value > 5:
        new_list.append(value + 2)

unique_values = set(new_list)

print(original_list)
print(unique_values)
