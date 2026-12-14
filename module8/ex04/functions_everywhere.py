#!/usr/bin/env python3

import sys

def shrink(s):
    if s == None:
        print("none")
    else:
        print(s[:8])

def enlarge(s):
    if s == None:
        print("none")
    else:
        print(s + ("Z" * (8 - len(s))))

if len(sys.argv) == 1:
    print("none")
else:
    for arg in sys.argv[1:]:
        if len(arg) > 8:
            shrink(arg)
        elif len(arg) < 8:
            enlarge(arg)
        else:
            print(arg)
