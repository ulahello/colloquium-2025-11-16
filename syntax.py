"""
In some other examples we use "decorator" syntax. This is syntactic sugar
for wrappping a function around something. The following pieces of code are
identical:
"""

from functools import cache


@cache
def fib(n):
    if n < 2:
        return 1
    return fib(n - 1) + fib(n - 2)


# ... is the same as ...


def fib(n):
    if n < 2:
        return 1
    return fib(n - 1) + fib(n - 2)


fib = cache(fib)


"""
The decorator syntax lets us easily wrap functions, class methods, and so on
in another function. The cache function, for example, wraps the given function
with a dictionary lookup and if that input has already been calculated it just
returns what was output before. (More discussion in the functional programming
section.)
"""

"""
Python also has match-case statements, which are like if/elif/elif/etc
statements but sometimes make nicer syntax.
"""


def prof_specialties(prof):
    # Without match-case, we'd have to write "elif prof.first_name == name"
    # so many times. This is a lot nicer to read!
    match prof.first_name:
        case "adam":
            return ["cryptography", "privacy"]
        case "greg":
            return ["programming languages", "machine learning"]
        case "erica":
            return ["cryptography", "consensus"]
        case "harper":
            return ["mechanism design", "algorithms"]
        case "jim":
            return ["algorithms", "parallelism", "misc"]
        case "charlie":
            return ["systems", "caching"]
        case someone_else:
            # can create a variable that will catch anything
            print(f"Who's {someone_else}?")
            return []


"""
One of the more controversial syntactic things we'll show is the "walrus"
operator. It's an assignment expression: it lets you assign a variable as an
expression instead of needing a whole line for it. Sometimes this is useful, but
it makes things a lot harder to read so use it sparingly.
"""

heights = {"alice": 2.1, "bob": 1.8, "eve": 1.9}

if (height := heights.get("bob")) is not None:
    print(f"bob is {height}m tall")

# that is syntactically equivalent to the following:
height = heights.get("bob")
if height is not None:
    print(f"bob is {height}m tall")

"""
As one more syntax thing, you can put string literals next to each other and
Python will automatically concatenate them. This is not super useful on its own,
but it's nice when you have a long string and don't want it to go 300 columns to
the right.
"""


player = "james"
animal = "rat"
welcome_message = (
    "Welcome, adventurer! Now we shall embark upon a grand quest: to attack "
    "the big scary kitchen counter. I know this may seem like a lot, but I "
    f"believe in you, {player}. Together we {animal}s will finally conquer "
    "that terrible human contraption and get to the food scraps on top."
)
