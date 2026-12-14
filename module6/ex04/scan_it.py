#!/usr/bin/env python3

import sys
import re

if (len(sys.argv) != 3) or (sys.argv[1] == ""):
    print("none")
else:
    number_of_appearance = len(re.findall(re.escape(sys.argv[1]), sys.argv[2]))
    if number_of_appearance == 0:
        print("none")
    else:
        print(number_of_appearance)