---
title: "Mutability"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- What is the difference between mutable and immutable types?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Understand the effects of changing a value.

::::::::::::::::::::::::::::::::::::::::::::::::

# Mutability

Python has two distict categories of types, immutable and mutable types:

**immutable types**: `bool`, `int`, `float`, `complex`, `str`, `tuple`, `frozenset`, `frozendict`, `bytes`

**mutable types**: `list`, `set`, `dict`, classes, ... (most other types)

## Immutable Type

When a value of immutable type is changed it does **not** mutate in place, instead an automatic copy is made, and therefore its old value is preserved. 

An example, in the code below variable `a` and `b` both reference the same tuple value `(4, 3, 2)`. A tuple is an immutable type and so when we change variable `b` an automatic copy is made. Therefore, `a` and `b` each reference their own value afterwards.


``` python
import memory_graph as mg

a = (4, 3, 2)
b = a
mg.render(locals(), 'immutable1.png')

b += (1,)
mg.render(locals(), 'immutable2.png')
```

| ![mutable1.png](files/mutability/immutable1.png) | ![mutable2.png](files/mutability/immutable2.png) |
|:--------------:|:--------------:|
| immutable1.png | immutable2.png |

Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutability/immutable_wd.py&play).


## Mutable Type

When a value of mutable type is changed it **does** mutate in place, so no automatic copy is made.

An example, in the code below variable `a` and `b` both reference the same list value `[4, 3, 2]`. A list is a mutable type and so when we change variable `b` its value is mutated in place and so both `a` and `b` are changed.


``` python
import memory_graph as mg

a = [4, 3, 2]
b = a
mg.render(locals(), 'mutable1.png')

b += [1]  # equivalent to:  b.append(1)
mg.render(locals(), 'mutable2.png')
```

| ![mutable1.png](files/mutability/mutable1.png) | ![mutable2.png](files/mutability/mutable2.png) |
|:------------:|:------------:|
| mutable1.png | mutable2.png |

Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutability/mutable_wd.py&play).


## Why Mutable Types?
We have to be careful with a value of mutable types as changing it can change the value of multiple variables. If we are not careful this can easily result in incorrect output of a program (bugs). Then why does Python have mutable types?

One reason is that mutable types make Python faster. If every time we change or add a value to a long list, this list needs to be copied, then this would be very slow. It's much faster for a list to mutate in place.

On the other hand, the immutable types `bool`, `int`, `float`, `complex` have very small values so copying is not much of a concern, and the larger immutables types `str`, `tuple`, `frozenset`, `frozendict`, `bytes` generally don't need to change as much.

## Change vs Assignment

If two variables reference the same value of mutable type, then changing one variable changes the other. But, an assignment to one does **not** affect the other. An assignment, a single `=` sign, simply makes the variable reference the value it's assigned to.


``` python
import memory_graph as mg

a = [1]

b = a
b.append(2)  # also changes `a`

c = a
c += [3]     # also changes `a`

d = a
d = [4]      # assignment to `d`, no affect on `a`

e = a
e = e + [5]  # assignment to `e`, no affect on `a`
             # just like `x = e + 5` is an assignment to `x` 

print(a)  # [1, 2, 3]
mg.render(locals(), "assignment.png")
```
![mutable1.png](files/mutability/assignment.png)

Or see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutability/assignment_wd.py&play).

So, `x += y` is not the same as `x = x + y` for an `x` of mutable type. For a value of immutable type it is the same, and some people **incorrectly** tend to extend this to mutables types.

::::::::::::::::::::::::::::::::::::: challenge
## challenge1

``` python
# Output of this program?
list1  = [10, 20]
tuple1 = (10, 20)

list2  = list1
tuple2 = tuple1

list2  += [30]
tuple2 += (30,)

print(list1, tuple1)
# --- possible answers ---
# A) [10, 20] (10, 20)
# B) [10, 20, 30] (10, 20)
# C) [10, 20] (10, 20, 30)
# D) [10, 20, 30] (10, 20, 30)
```
:::::::::::::::::::::::: solution
B) [10, 20, 30] (10, 20)

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutability/challenge1.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::: challenge
## challenge2

``` python
# Output of this program?
float1 = 10
set1   = {10}
str1   = "10"
dict1  = {10: "10"}

float2 = float1
set2   = set1
str2   = str1
dict2  = dict1

float1 += 20         # adds:  20
set1   |= {20}       # adds:  20
str1   += "20"       # adds:  "20"
dict1  |= {20: "20"} # adds:  20: "20"

print(float2, set2, str2, dict2)
# --- possible answers ---
# A) 30 {10} 10 {10: '10', 20: '20'}
# B) 10 {10, 20} 1020 {10: '10'}
# C) 10 {10, 20} 10 {10: '10', 20: '20'}
# D) 30 {10} 1020 {10: '10'}
```
:::::::::::::::::::::::: solution
C) 10 {10, 20} 10 {10: '10', 20: '20'}

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutability/challenge2.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge3

``` python
# Output of this program?
a1 = [10]
a2 = a1
b1 = (10,)
b2 = b1
c1 = {10}
c2 = c1
d1 = frozenset({10})
d2 = d1

a2 += [20]   # adds:  20
b2 += (20,)  # adds:  20
c2 |= {20}   # adds:  20
d2 |= {20}   # adds:  20

print(a1, b1, c1, d1)
# --- possible answers ---
# A) [10, 20] (10,) {10, 20} frozenset({10})
# B) [10] (10, 20) {10, 20} frozenset({10})
# C) [10, 20] (10,) {10} frozenset({10, 20})
# D) [10] (10, 20) {10} frozenset({10, 20})
```
:::::::::::::::::::::::: solution
A) [10, 20] (10,) {10, 20} frozenset({10})

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutability/challenge3.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge4

``` python

# Output of this program?
a = [0]
b = a
b += [1]
b.append(2)
b = b + [3]
b.extend([4])

print(a)
# --- possible answers ---
# A) [0]
# B) [0, 1]
# C) [0, 1, 2]
# D) [0, 1, 2, 3]
# E) [0, 1, 2, 3, 4]
```
:::::::::::::::::::::::: solution
C) [0, 1, 2]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutability/challenge4.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints
- when changed, a value of **mutable** type mutates in place, a value of **immutable** type does **not** mutate in place, instead it is copied so that its old value is preserved 
- **immutable** types are: `bool`, `int`, `float`, `complex`, `str`, `tuple`, `frozenset`, `frozendict`, `bytes`, most other types are **mutable** types
- changing the value a variable reference might affect other variables, assigning a variable does not affect other variables
::::::::::::::::::::::::::::::::::::::::::::::::
