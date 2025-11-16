"""
Simple debugging in python doesn't give you all the power that you might need.
What if something inside your long function is crashing and you can't figure out
what? You can add a bunch of print statements, but that only goes so far. Here's
an example function that does a bunch of stuff with its input:
"""

def inverse(x):
    breakpoint()
    return 1 / x

initial = list(range(-3, 7))
inverses = []
for i in initial:
    inverses.append(inverse(i))
