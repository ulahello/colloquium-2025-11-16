from typing import Optional, Tuple, List, Dict

def my_max(xs: List[int]) -> Optional[int]:
    best = None
    for x in xs:
        if best is None or best < x:
            best = x
    return best

def div_rem(x: int, y: int) -> Optional[Tuple[int, int]]:
    if y == 0:
        return None # NOTE(ula): remove this case
    return (x // y, x % y)

def count_freq(xs: List[str]) -> Dict[str, int]:
    f: Dict[str, int] = {}
    for x in xs:
        f.setdefault(x, 0)
        f[x] += 1
    return f





"""
Let's see if we can be a tad bit more generic. If we only need
that we can iterate over something (in a for loop for ex.), we can use
the Iterable type.
"""

from typing import Iterable

def my_max_better(xs: Iterable[int]) -> Optional[int]:
    best = None
    for x in xs:
        if best is None or best < x:
            best = x
    return best









"""
If the only things you want are:
- efficient indexing (reading, not writing)
- efficient length count
then you can use `Sequence`.
"""

from typing import Sequence

seq_list: Sequence[int] = [1, 2, 3]
seq_str: Sequence[str] = "woah!"

def combinations[T](xs: Sequence[T]) -> List[Sequence[T]]:
    out = []
    for i in range(len(xs)):
        for j in range(i + 1, len(xs) + 1):
            out.append(xs[i:j])
    return out

assert combinations([1, 2, 3]) == [[1], [1, 2], [1, 2, 3], [2], [2, 3], [3]]
assert combinations("hey") == ["h", "he", "hey", "e", "ey", "y"]








"""
You can also make union types!
`Optional[T]` is defined as `None | T`.
"""

def fizzbuzz(n: int) -> str | int:
    if n % 3 == 0 and n % 5 == 0:
        return "fizzbuzz"
    if n % 3 == 0:
        return "fizz"
    if n % 5 == 0:
        return "buzz"
    return n

assert list(map(fizzbuzz, range(1, 16))) == [
    1, 2, "fizz", 4, "buzz", "fizz", 7, 8, "fizz", "buzz", 11, "fizz", 13, 14, "fizzbuzz"
]









"""
Functions also have types! Anything that is callable has the type
`Callable[[<parameters>], <return type>]`.
"""

from typing import Callable

def increment(x: int) -> int:
    return x + 1

def add(x: int, y: int) -> int:
    return x + y

def hello(name: str) -> None:
    print(f"Hello, {name}!")

def nonzero(x: int) -> Optional[int]:
    return None if x == 0 else x

increment: Callable[[int], int] = increment
add: Callable[[int, int], int] = add
hello: Callable[[str], None] = hello
nonzero: Callable[[int], Optional[int]] = nonzero

string_dup: Callable[[str, int], str] = lambda s, n: s * n










"""
Generics! We can build a linked list of conceivably any type, so
what type do we give it? We need some sort of placeholder type that we
can "instantiate" later with a concrete type (such as int or str).

In older versions we had to separately declare T:

```python
from typing import TypeVar, Generic

T = TypeVar("T")

class Node(Generic[T]):
    ...
```

But as of Python 3.12, you can delare the type after the class or
function name (as below).
"""



def my_filter[T](xs: List[T], predicate: Callable[[T], bool]) -> List[T]:
    # We can also write this with generators, but we'll get to this (or we already did!)
    out = []
    for x in xs:
        if predicate(x):
            out.append(x)
    return out







class Node[T]:
    val: T
    next: Optional["Node[T]"] # NOTE(ula): replace with string type

    def __init__(self, val: T, next: Optional["Node[T]"]) -> None:
        self.val = val
        self.next = next

    def insert_right(self, val: T) -> None:
        right = self.next
        self.next = Node(val, right)

class Linked[T]:
    root: Optional[Node[T]]

    def __init__(self) -> None:
        self.root = None

    def insert(self, index: int, val: T) -> None:
        prev = None
        cur = self.root
        i = 0
        while cur is not None and i < index: # NOTE(ula): remove cur is not None
            prev = cur
            cur = cur.next
            i += 1

        # NOTE(ula): remove this check
        if i != index:
            raise ValueError("index out of bounds")

        if prev is None:
            # NOTE(ula): remove this case
            right = self.root
            self.root = Node(val, right)
        else:
            prev.insert_right(val)











"""
Misc types. More niche..
"""

from typing import NoReturn, Hashable

def crash(msg: str) -> NoReturn:
    print(f"Uh-oh! {msg}")
    exit()

def generic_count_freq(xs: Iterable[Hashable]) -> Dict[Hashable, int]:
    f: Dict[Hashable, int] = {}
    for x in xs:
        f.setdefault(x, 0)
        f[x] += 1
    return f











"""
Mildly dangerous tools that are useful if you don't nor can't give everything a type!
"""

from typing import Any

def angry_add(x, y): # type: ignore
    return x + y

# is equivalent to
def angrier_add(x: Any, y: Any) -> Any:
    return x + y


assert angrier_add(2, 4) == 6
assert angrier_add("ha", "hah") == "hahah"
# assert angrier_add("ha", 1) == UH-OH!


def cursed_generics(T: Any) -> Any:
    class MyList:
        xs: List[T]

        def __init__(self) -> None:
            self.xs = []

        def append(self, x: T) -> None:
            self.xs.append(x)

        def pop(self, i: int) -> T:
            return self.xs.pop(i)

        def __repr__(self) -> str:
            return repr(self.xs)

        def __str__(self) -> str:
            return str(self.xs)

    return MyList

lst = cursed_generics(int)()
lst.append(5)
print(lst)






"""
Common pitfalls!
"""

TODO

