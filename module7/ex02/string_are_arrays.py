#!/usr/bin/env python3

import sys
import re

if len(sys.argv) != 2:
    print("none")
else:
    number_of_appearance = len(re.findall("z", sys.argv[1]))
    if number_of_appearance == 0:
        print("none")
    else:
        print("z" * number_of_appearance)