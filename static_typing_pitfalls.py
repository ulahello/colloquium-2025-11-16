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



"""
When Python sees a type annotation, it looks it up to make sure it
exists (if it's an expression). This means that before a type has been
defined, it cannot directly be used as a type annotation. However, if
you put the type in a string, Mypy knows to check it, but the Python
interpreter doesn't error
"""

class Node[T]:
    val: T
    next: Optional["Node[T]"]







# TODO: more?
