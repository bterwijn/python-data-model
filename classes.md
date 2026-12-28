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

## Classes are Mutable

This Vector2D example shows an object of a class is mutable, as if two variables reference the same object, then changing one changes the other. 


``` python
import memory_graph as mg

class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]

    def __repr__(self):  # enables printing
        return f"Vector2D({self.v[0]}, {self.v[1]})"
        
v1 = Vector2D(3, 4)
v2 = v1
mg.render(locals(), "vec1.png")

v2.v.append(5)  # test mutability: v2 changes v1
v2.more = 100
mg.render(locals(), "vec2.png")
```

| ![mutable1.png](files/classes/vec1.png) | ![mutable2.png](files/classes/vec2.png) |
|:--------------:|:--------------:|
| vec1.png | vec2.png |

## Operators += and +

Earlier we spoke about the difference for values of mutable type between `x += y` and `x = x + y`:


``` python
a = [1, 2]
b = a

b += [3]     # change of value, changes 'a'
b = b + [4]  # assignment of new value, 'a' is unaffected
```

If we define these two operators for our Vector2D class we have to use two different dunder methodes:

- `__iadd__` for `+=` 
- `__add__` for `+`


``` python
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

    def __add__(self, other):  # enables addition (+)
        c = copy.deepcopy(self)  # create a deep copy of self
        c += other           # use the in-place addition method
        return c             # return the new object
        
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
print(f'{v1=}')  # v1=Vector2D(3, 4)
print(f'{v2=}')  # v2=Vector2D(1, 2)
v1 += v2
print(f'{v1=}')  # v1=Vector2D(4, 6)   v1 changed
v3 = v1 + v2
print(f'{v1=}')  # v1=Vector2D(4, 6)   v1 unchanged
print(f'{v3=}')  # v3=Vector2D(5, 8)
   
```


``` python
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

    def __add__(self, other):  # enables addition (+)
        c = copy.deepcopy(self)  # create a deep copy of self
        c += other           # use the in-place addition method
        return c             # return the new object
        
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
v3 = Vector2D(4, 6)
myset = {v1, v3}
print(f'{myset=}')
print( v1 in myset )       # True
print( v2 in myset )       # False
print( (v1+v2) in myset )  # False  **PROBLEM**

print(f'{myset=}')
for v in myset:
    print(type(v), v)  # print the result
```

``` python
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

    def __add__(self, other):  # enables addition (+)
        c = copy.deepcopy(self)  # create a deep copy of self
        c += other           # use the in-place addition method
        return c             # return the new object

    def __eq__(self, other):
        return self.v == other.v  # enables equality comparison (==)

    def __hash__(self):
        return hash(tuple(self.v))  # enables hashing
        
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
v3 = Vector2D(4, 6)
myset = {v1, v3}
print( v1 in myset )       # True
print( v2 in myset )       # False
print( (v1+v2) in myset )  # True

for v in myset:
    print(type(v), v)  # print the result
```

``` python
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

    def __add__(self, other):  # enables addition (+)
        c = copy.deepcopy(self)  # create a deep copy of self
        c += other           # use the in-place addition method
        return c             # return the new object

    def to_immutable(self):
        return tuple(self.v)  # convert to an immutable tuple

    @classmethod
    def from_immutable(cls, immutable_tuple):
        return cls(*immutable_tuple)  # create a new instance from an immutable tuple
        
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
v3 = Vector2D(4, 6)
myset = {v1.to_immutable(), v3.to_immutable()}
print( v1.to_immutable() in myset )       # True
print( v2.to_immutable() in myset )       # False
print( (v1+v2).to_immutable() in myset )  # True

for v in myset:
    vec = Vector2D.from_immutable(v)  # convert back Vector2D
    print(type(vec), vec)  # print the result
```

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
