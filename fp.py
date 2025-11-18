"""
Functional programming can be very different from what we're used to
doing iteratively. If you've taken the Programming Languages class (highly
recommended), you may miss tools like filtering, reducing, lazy iterators, and
other common higher-order functions in other languages. Python has these for
you! Some are built in, some are in the itertools or functools library. Here's
some stuff you can do with all those.
"""

import itertools
import functools

"""
Here's a made-up problem: given a list of numbers, return a new list that has
all of the ones greater than 10. We can do this easily with a filter!
"""


def greater_than_ten(lst: list[int]) -> list[int]:
    test = lambda x: x > 10
    filtered = filter(test, lst)
    return list(filtered)


"""
What if we want to transform everything in a list?
"""


def multiply_by_two(lst: list[int]) -> list[int]:
    double_it = lambda x: x * 2
    doubled = map(double_it, lst)
    return list(doubled)


"""
We can also reduce a list to calculate some property of the whole list, like the
max. And of course we can also combine all of these. Below we only take positive
numbers, then pass them all through a quadratic function, then take the lowest.
"""


def do_it_all(lst: list[float]) -> float:
    pos = filter(lambda x: x > 0, lst)
    mapped = map(lambda x: (x**2) - (7 * x) + 6, pos)
    return functools.reduce(min, mapped)


"""
When writing the 121 autograder, sometimes I'd need to call a function in almost
the exact same way many times over. Partial function application makes this less
repetitive and we can focus on what matters. For example...
"""


# library code that we need to use
def test_case(function, input, expected_output, grade_points):
    pass


# old way (annoying to read and write)
test_case(do_it_all, [1.0], 3, 20)
test_case(do_it_all, [2.0, 3.0, -0.9, 500.3], 1, 20)
# ...

# here's the nicer way:
t_case = functools.partial(test_case, function=do_it_all, grade_points=20)

t_case([1.0], 3)
t_case([2.0, 3.0, -0.9, 500.3], 1)
# ...

# much nicer! Now we can focus on what matters, the inputs and outputs.


"""
The itertools library provides a bunch of functions for dealing with (lazy)
iterators, combinations, and so on. Here's an example from the docs on how to
take the powerset of a list (or any iterable):
"""


def powerset(lst: list):
    # combinations iterates over all r-size choices of lst
    iter_combos = (itertools.combinations(lst, r) for r in range(len(lst) + 1))
    # chain.from_iterable flattens those into one big iterable
    return itertools.chain.from_iterable(iter_combos)


"""
If you've taken Algorithms, you talked some about dynamic programming and how to
speed up recursive calls by caching. Python lets you do that super easily with
the functools cache method! Here's a simple example with fibonacci. Yes, I know
you can do fibonacci building up with a loop, but that's not the point --- and
this cache approach works for other recursive problems where you can't do that.
"""


def fib_uncached(n: int):
    if n < 2:
        return n
    return fib_uncached(n - 1) + fib_uncached(n - 2)


"""
That's going to take a looooong time to run on larger inputs. Below is faster by
wrapping the function and doing a dictionary lookup for previous calls.
"""


# just one line of change and it's so much faster!
@functools.cache
def fib_cached(n: int):
    if n < 2:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)

from typing import Dict

def fib_cached_manual(n: int, F: Dict[int, int]):
    print(F)
    if n in F:
        return F[n]
    if n < 2:
        F[n] = n
        return n
    f = fib_cached_manual(n - 1, F) + fib_cached_manual(n - 2, F)
    F[n] = f
    return f
