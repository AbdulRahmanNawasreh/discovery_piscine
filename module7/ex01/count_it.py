#!/usr/bin/env python3

import sys

if len(sys.argv) == 1:
    print("none")
else:
    print(f"parameters: {len(sys.argv) - 1}")
    for paramenter in sys.argv[1:]:
        print(f"{paramenter}: {len(paramenter)}")