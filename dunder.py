from typing import List, Iterable, Iterator

class MySequence[T]:
    ls: List[T]

    def __init__(self, *args: T) -> None:
        self.ls = list(args)

    def __getitem__(self, idx: int) -> T:
        return self.ls[idx]

    def __setitem__(self, idx: int, val: T) -> None:
        self.ls[idx] = val

    def __len__(self) -> int:
        return len(self.ls)

    def __str__(self) -> str:
        return str(self.ls)

    def __repr__(self) -> str:
        return repr(self.ls)

    def __iter__(self) -> Iterator[T]:
        return filter(lambda i: i[0] % 2 == 0, enumerate(self.ls))

seq = MySequence(1, 2, 3)
print(seq)
for x in seq:
    print(x)
