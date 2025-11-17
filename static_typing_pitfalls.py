"""
Common pitfalls!
"""

from typing import Optional, Callable

"""
In older versions of Mypy, I remember having to replace `== None` and
`!= None` with `is` and `is not None`. This appears to no longer be a
major issue, but if you get weird type inference, use `is` to convince
Mypy that the type of a variable is or isn't None.
"""

def option_map_eq[T, U](x: Optional[T], f: Callable[[T], U]) -> Optional[U]:
    if x == None:
        return None
    return f(x)

def option_map_isinstance[T, U](x: Optional[T], f: Callable[[T], U]) -> Optional[U]:
    if isinstance(x, type(None)):
        return None
    return f(x)

def option_map_is[T, U](x: Optional[T], f: Callable[[T], U]) -> Optional[U]:
    if x is None:
        return None
    return f(x)


TODO

