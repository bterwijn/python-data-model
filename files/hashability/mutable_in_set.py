from frozendict import frozendict

def to_immutable(obj):
    if isinstance(obj, list):
        return tuple(obj)
    elif isinstance(obj, set):
        return frozenset(obj)
    elif isinstance(obj, dict):
        return frozendict(obj)
    else:
        raise TypeError(f"Unsupported type: {type(obj)}")

def from_immutable(obj):
    if isinstance(obj, tuple):
        return list(obj)
    elif isinstance(obj, frozenset):
        return set(obj)
    elif isinstance(obj, frozendict):
        return dict(obj)
    else:
        raise TypeError(f"Unsupported type: {type(obj)}")

myset = set()  # empty set
lst = [1, 2, 3]
st = {1, 2 ,3}
dct = {1: 'a', 2: 'b', 3: 'c'}

myset.add(to_immutable(lst))  # covert to immutable type
myset.add(to_immutable(st))
myset.add(to_immutable(dct))

for i in myset:
    x = from_immutable(i)  # optionally convert back to mutable type
    print(type(x), x)
