# [expr for pattern in iterator (if condition)]

for ls in [
        [x*3 for x in range(5)],
        [x for x in range(10) if x % 2 == 0],
        [[] for x in range(10)],
]:
    print(ls)


def my_cool_list(ls = [1, 2, 3]):
    return ls
