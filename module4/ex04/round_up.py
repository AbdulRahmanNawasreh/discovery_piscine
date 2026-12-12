#!/usr/bin/env python3
import numpy as np

number = float(input("Give me a number: "))
if number > 0 and number < 1:
    number = np.ceil(number)
else:
    number = np.round(number)
print(int(number))
