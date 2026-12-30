---
title: "Classes"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- TODO

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- TODO

::::::::::::::::::::::::::::::::::::::::::::::::

## Classes are Mutable Types

This Vector2D example shows an object of a class is mutable, as if two variables reference the same object, then changing one changes the other. 


``` python
import memory_graph as mg

class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]

v1 = Vector2D(3, 4)
v2 = v1
mg.render(locals(), "vec1.png")

v2.v.append(5)  # test mutability: v2 changes v1
v2.more = 100   #                  v2 changes v1
mg.render(locals(), "vec2.png")
```

| ![mutable1.png](files/classes/vec1.png) | ![mutable2.png](files/classes/vec2.png) |
|:--------------:|:--------------:|
| vec1.png | vec2.png |
Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/classes/vec_wd.py&play)

## Operators += and +

Earlier we spoke about the difference for values of mutable type between `x += y` and `x = x + y`:


``` python
import memory_graph as mg

a = [1, 2]
b = a
c = [3]
mg.render(locals(), "list_add1.png")

b += c     # change of value, changes 'a'
b = b + c  # assignment of new value, 'a' is unaffected
mg.render(locals(), "list_add2.png")
```
| ![mutable1.png](files/classes/list_add1.png) | ![mutable2.png](files/classes/list_add2.png) |
|:--------------:|:--------------:|
| list_add1.png | list_add2.png |
Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/classes/list_add_wd.py&play)

The same is true for objects after defining these two dunder methodes in "vector2d.py" for each operator:

- `__iadd__(self, other)` for `+=` 
- `__add__(self, other)` for `+`

where `__iadd__()` changes the current value referenced by `self` and where `__add__()` creates a new value. Often it's helpful to define `__add__()` in terms of `+=`, defined by `__iadd__()`, to avoid code duplication.


``` python
import memory_graph as mg
import copy

class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]

    def __repr__(self):  # enables printing
        return f"Vector2D({self.v[0]}, {self.v[1]})"

    def __iadd__(self, other):  # enables in-place addition (+=)
        self.v[0] += other.v[0]
        self.v[1] += other.v[1]
        return self  # allows chaining of operations

    def copy(self):
        return copy.deepcopy(self)  # create a deep copy of self

    def __add__(self, other):  # enables addition (+)
        c = self.copy()  # create a copy of self
        c += other       # use the in-place addition method
        return c         # return the new object

a = Vector2D(3, 4)
b = a
c = Vector2D(1, 2)
mg.render(locals(), "vector2d1.png")

b += c     # change of value, changes 'a'
b = b + c  # assignment of new value, 'a' is unaffected
mg.render(locals(), "vector2d2.png")

print(f'{a=}')  # a=Vector2D(4, 6)
print(f'{b=}')  # b=Vector2D(5, 8)
print(f'{c=}')  # c=Vector2D(1, 2)
```
| ![mutable1.png](files/classes/vector2d1.png) | ![mutable2.png](files/classes/vector2d2.png) |
|:--------------:|:--------------:|
| vector2d1.png | vector2d2.png |
Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/classes/vector2d_wd.py&play)

## Adding Vector2D objects to set

After adding `a` to a set and searching for `b` we find it, but we don't find `c` even though it as the same value. The reason is that a set uses both `hash()` and `==` to search for elements, and that these operations for a class are by default defined in terms of identity. So because `c` not the same object as `a` it is not found.


``` python
import vector2d

a = vector2d.Vector2D(3, 4)
b = a
c = vector2d.Vector2D(3, 4)

myset = {a}
print(b in myset)  # True
print(c in myset)  # False, *PROBLEM*

# default __hash__ is based on object identity, not value equality.
print(hash(a))  # 8120483776495
print(hash(b))  # 8120483776495 (same)
print(hash(c))  # 8120483776498 (different)

# default __eq__is based on object identity, not value equality.
print(a == b)  # True
print(a == c)  # False

```
Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/classes/vector_id_wd.py&play)

To fix this problem we have two options. The first options is to define the `__hash__()` and `__eq__()` in terms of value:


``` python
import copy

class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]

    def __repr__(self):  # enables printing
        return f"Vector2D({self.v[0]}, {self.v[1]})"

    def __hash__(self):
        return hash(tuple(self.v))  # defined hash() based on value

    def __eq__(self, other):
        return self.v == other.v  # define == based on value
        
a = Vector2D(3, 4)
b = a
c = Vector2D(3, 4)
d = Vector2D(10, 20)

myset = {a}
print(b in myset)  # True
print(c in myset)  # True
print(d in myset)  # False, correct as value of 'd' is not in myset

# as hash() is now based on value not identity
print(hash(a))  # 1079245023883434373
print(hash(c))  # 1079245023883434373

# and as == is now based on value not identity
print(a == c)  # True

# even though 'a' and 'c' have different identities
print(a is c)  # False
```
Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/classes/vector_hash_wd.py&play)

The problem with this approach it that we now have mutables values in a set that are indexed based on their value. A mutable values can change value after it is added to a set without the set knowing. In that case the value is likely at the wrong index and can no longer be found.

The second options avoids this problem by conversion to and from immutable type, but this conversion does require more memory and is slightly slower.


``` python
import copy

class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]

    def __repr__(self):  # enables printing
        return f"Vector2D({self.v[0]}, {self.v[1]})"

    def to_immutable(self):
        return tuple(self.v)  # convert to an immutable tuple

    @classmethod
    def from_immutable(cls, immutable_tuple):
        return cls(*immutable_tuple)  # create a new instance from an immutable tuple


a = Vector2D(3, 4)
b = a
c = Vector2D(3, 4)
d = Vector2D(10, 20)

myset = {a.to_immutable()}
print(b.to_immutable() in myset)  # True
print(c.to_immutable() in myset)  # True
print(d.to_immutable() in myset)  # False, correct as value of 'd' is not in myset

for v in myset:
    vec = Vector2D.from_immutable(v)  # convert back to Vector2D
    print(type(vec), vec)  # print the result
```
Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/classes/vector_immu_wd.py&play)


Which of these two approaches is best depends on the situation the set is used in. Choose wisely.

TODO: challenge, keypoints
<!--
::::::::::::::::::::::::::::::::::::: challenge
## challenge1

``` python
# Output of this program?
import copy

a = [[0]]
c1 = a
c2 = a.copy()
c3 = copy.deepcopy(a)

c1[0] += [1]
c2[0] += [2]
c3[0] += [3]

print(a)
# --- possible answers ---
# A) [[0]]
# B) [[0, 1]]
# C) [[0, 1, 2]]
# D) [[0, 1, 2, 3]]
```
:::::::::::::::::::::::: solution
C) [[0, 1, 2]]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/challenge1.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::: keypoints
- **assignment**: nothing is copied, all the values are shared
- **shallow copy**: only the first value is copied, all the nested values are shared
- **deep copy**: all the values are copied, nothing is shared
- **custom copy**: you decide what is copied and shared
- a value of immuable type is only copied when it has nested values of mutable type that need to be copied
::::::::::::::::::::::::::::::::::::::::::::::::
-->
