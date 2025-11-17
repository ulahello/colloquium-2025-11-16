"""
You can have values in a class that are connected to the entire class, not just
an instance of that class. Example:
"""


class Dog:
    total = 0

    def __init__(self, name):
        self.name = name
        Dog.total += 1

# now can always access Dog.total to get number of dogs created


"""
You can also have class methods with the classmethod decorator:
"""


# example stolen from https://www.geeksforgeeks.org/python/classmethod-in-python/
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        year, month, day = map(int, date_string.split("-"))
        return cls(year, month, day)


# then can use the method from the class itself
date = Date.from_string("2023-07-16")
