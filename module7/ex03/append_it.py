#!/usr/bin/env python3

import sys

if len(sys.argv) == 1:
    print("none")
else:
    for parameter in sys.argv[1:]:
        if parameter.find("ism", -3) > 0:
            continue
        print(parameter + "ism")