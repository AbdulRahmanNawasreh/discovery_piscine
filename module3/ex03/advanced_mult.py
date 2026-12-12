#!/usr/bin/env python3

for i in range(11):
    print(f"Table of {i}: ", end="")
    for j in range(11):
        print(f"{i * j}", end=" ")
    print()