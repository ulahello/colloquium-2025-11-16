from typing import Dict, Tuple, Any

def fun_tuple(*args: Any) -> Tuple[Any, ...]:
    return args

print(fun_tuple(1, 2, 3))
print(fun_tuple())
# print(fun_tuple(x=1)) # error!









def fun_dict(**kwargs: Any) -> Dict[str, Any]:
    return kwargs

print(fun_dict(x=1, y=2, z=3))
print(fun_dict(name="ur cool name"))
# print(fun_dict(0)) # error!









def fun_both(*args: Any, **kwargs: Any) -> Tuple[Tuple[Any, ...], Dict[str, Any]]:
    return args, kwargs

print(fun_both(1, 2, z=3))











def add(x: int, y: int, z: int) -> int:
    return x + y + z

assert add(*(1, 2, 3)) == add(1, 2, 3)




def my_logging_add(*args, **kwargs):
    result = add(*args, **kwargs)
    print(args, kwargs, result)
    return result

my_logging_add(1, 2, 3)
my_logging_add(1, 2, z=3)
