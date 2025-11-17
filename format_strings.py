# https://peps.python.org/pep-0498/

import math

"""
Format strings use the `str` representation of the expressions in curly braces
"""

lst = [1, 2, 3]
coords = (5, -4)

for s in [
        f"nothing fancy here",
        f"1 + 1 = {1+1}",
        f"my cool coordiate {coords}",
        f"my cool list lst={lst}",
        f"my cool list {lst=}", # helpful for debugging!!!
        f"pi≈{math.pi:.3}",
        f"right-padded int: {123:10d}",
        f"zero-padded int: {123:010d}",
]:
    print(repr(s))
