from typing import Iterable, Callable, Tuple, Optional
import random



"""
We can write a `filter` that lazily yields values pretty easily
"""

def my_filter[T](xs: Iterable[T], predicate: Callable[[T], bool]) -> Iterable[T]:
    for x in xs:
        print(f"Trying {x}")
        if predicate(x):
            print(f"Keeping {x}!")
            yield x

assert list(my_filter(range(30), lambda x: x % 13 == 0)) == [0, 13, 26]



class Node:
    key: int
    left: Optional["Node"]
    right: Optional["Node"]

    def __init__(self, key: int, left: Optional["Node"], right: Optional["Node"]) -> None:
        self.key = key
        self.left = left
        self.right = right

    def keys_inorder(self: Optional["Node"]) -> Iterable[int]:
        if self is None:
            return

        yield from Node.keys_inorder(self.left)
        yield self.key
        yield from Node.keys_inorder(self.right)

class Tree:
    root: Optional[Node]

    def __init__(self) -> None:
        self.root = None

    def insert(self, key: int) -> None:
        leaf = Node(key, None, None)
        prev = None
        cur = self.root
        while cur is not None:
            prev = cur
            if cur.key < key:
                cur = cur.right
            elif key < cur.key:
                cur = cur.left
            else:
                return
        if prev is None:
            self.root = leaf
        elif prev.key < key:
            prev.right = leaf
        elif key < prev.key:
            prev.left = leaf

    def keys_inorder(self) -> Iterable[int]:
        return Node.keys_inorder(self.root)

tree = Tree()
for k in random.sample(range(100), k=15):
    tree.insert(k)

print(list(tree.keys_inorder()))
