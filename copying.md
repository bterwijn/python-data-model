---
title: "Copying"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- How to copy values?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Understand difference between assignment, shallow copy and deep copy 

::::::::::::::::::::::::::::::::::::::::::::::::

# Shallow vs Deep Copy

A nested list is a list containing other lists, for example:


``` python
import memory_graph as mg

a = [ ]
a.append( [1, 2] )
a.append( [3, 4] )
print(a)  # [[1, 2], [3, 4]]

mg.render(locals(), "nested_list.png")
```
![nested_list.png](files/copying/nested_list.png) |
|:---------------:|
| nested_list.png |

When coping a nested list, or other nested data, there are multiple options as shown here:


``` python
import memory_graph as mg
import copy

a = [ [1, 2], [3, 4] ]
c1 = a
c2 = copy.copy(a)  # equivalent to: a.copy() list(a) a[:]
c3 = copy.deepcopy(a)

mg.render(locals(), "copying1.png")
```
![copying1.png](files/copying/copying1.png) |
|:---------------:|
| copying1.png |

* `c1` is an **assignment**, nothing is copied, all the values are shared
* `c2` is a **shallow copy**, only the first value is copied, all the nested values are shared
* `c3` is a **deep copy**, all the values are copied, nothing is shared

see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/copying1_wd.py&play)

Afterwards, as shown below, changing the first value of `a` only affects `c1`, changing nested values of `a` affect both `c1` and `c2`. Because of the deep copy `c3` is fully independant from `a`, no change in `a` affect `c3` or vice versa.


``` python
import memory_graph as mg
import copy

a = [ [1, 2], [3, 4] ]
c1 = a
c2 = copy.copy(a)  # equivalent to: a.copy() list(a) a[:]
c3 = copy.deepcopy(a)

mg.render(locals(), "copying1.png")

a.append( [5, 6] )  # changing first value only affect `c1`
a[0].append(200)    # changing nested value affect both `c1` and `c2`
print(f'{c1=}\n{c2=}\n{c3=}')

mg.render(locals(), "copying2.png")
```
![copying2.png](files/copying/copying2.png) |
|:---------------:|
| copying2.png |

``` text
c1=[[1, 2, 200], [3, 4], [5, 6]]
c2=[[1, 2, 200], [3, 4]]
c3=[[1, 2], [3, 4]]
```


see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/copying2_wd.py&play)

## Custom Copy

Sometimes you need something in between a shallow and deep copy. In those cases we can create our own **custom copy** function. For example here `c3` is a custom copy that shares the first nested list but gets its own copy of the second nested list. We can tailor a custom copy function to fit our needs for a particular problem.


``` python
import memory_graph as mg
import copy

def custom_copy(a):
    c = copy.copy(a)
    c[1] = copy.copy(a[1])
    return c

a = [ [1, 2], [3, 4] ]
c1 = a
c2 = copy.copy(a)  # equivalent to: a.copy() list(a) a[:]
c3 = custom_copy(a)
c4 = copy.deepcopy(a)

mg.render(locals(), "custom_copy.png")
```
![custom_copy.png](files/copying/custom_copy.png) |
|:---------------:|
| custom_copy.png |

see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/custom_copy_wd.py&play)

## Copying Immutable values

Because values of immutable type get copied automatically when changed, there is no need to copy them beforehand. Therefore, shallow and deep copy are the same as assignment to save on the time needed to make the copy and the space (=memory) needed to store the values.


``` python
import memory_graph as mg
import copy

a = ((1, 2), (3, 4)) # nested immutable values
c1 = a
c2 = copy.copy(a)
c3 = copy.deepcopy(a)

mg.render(locals(), "copy_immutable.png")
```
![copy_immutable.png](files/copying/copy_immutable.png) |
|:---------------:|
| copy_immutable.png |

see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/copy_immutable_wd.py&play)

When copying a mix of values of mutable and immutable type, to save on time and space, a deep copy will try to copy as few values of immutable type as possible in order to copy each value of mutable type.


``` python
import memory_graph as mg
import copy

a = ((1, 2), [3, 4]) # nested immutable and mutable values
c1 = a
c2 = copy.copy(a)
c3 = copy.deepcopy(a)

mg.render(locals(), "copy_mix.png")
```
![copy_mix.png](files/copying/copy_mix.png) |
|:---------------:|
| copy_mix.png |

see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/copy_mix_wd.py&play)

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

::::::::::::::::::::::::::::::::::::: challenge
## challenge2

``` python
# Output of this program?
import copy

a = [[0]]
c1 = a
c2 = a[:]
c3 = list(a)
c4 = a.copy()
c5 = copy.copy(a)
c6 = copy.deepcopy(a)

c1[0].append(1)
c2[0].append(2)
c3[0].append(3)
c4[0].append(4)
c5[0].append(5)
c6[0].append(6)

print(a)
# --- possible answers ---
# A) [[0]]
# B) [[0, 1]]
# C) [[0, 1, 2, 3]]
# D) [[0, 1, 2, 3, 4, 5]]
# E) [[0, 1, 2, 3, 4, 5, 6]]
```
:::::::::::::::::::::::: solution
D) [[0, 1, 2, 3, 4, 5]]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/challenge2.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge3

``` python
# Output of this program?
import copy

a = {1: [], 2: [], 3: []}
c1 = a
c2 = a.copy()
c3 = copy.deepcopy(a)

c1[1] += [10]
c2[2] += [20]
c3[3] += [30]

print(a)
# --- possible answers ---
# A) {1: [], 2: [], 3: []}
# B) {1: [10], 2: [], 3: []}
# C) {1: [10], 2: [20], 3: []}
# D) {1: [10], 2: [20], 3: [30]}
```
:::::::::::::::::::::::: solution
C) [[0, 1, 2]]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/challenge3.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge4

``` python
# Output of this program?
import copy

def func(c1, c2, c3):
    c1.append(1)
    c2.append(2)
    c3.append(3)

a = [[0]]
c1 = a
c2 = copy.copy(a)
c3 = copy.deepcopy(a)

func(c1   , c2   , c3   )
func(c1[0], c2[0], c3[0])

print(a)
# --- possible answers ---
# A) [[0]]
# B) [[0, 1], 1, 2]
# C) [[0, 1, 2], 1]
# D) [[0, 1, 2, 3], 1, 2]
# E) [[0, 1, 2, 3], 1, 2, 3]
```
:::::::::::::::::::::::: solution
C) [[0, 1, 2], 1]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/challenge4.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge5

``` python
# Output of this program?
import copy

def custom_copy(x):
    y = x.copy()
    y[0] = x[0].copy()
    y[1] = x[1].copy()
    return y

a = [[0], [0], [0]]
c = custom_copy(a)
c[0] += [1]
c[1] += [2]
c[2] += [3]

print(a)
# --- possible answers ---
# A) [[0], [0], [0]]
# B) [[0, 1], [0], [0]]
# C) [[0], [0, 2], [0]]
# D) [[0], [0], [0, 3]]
```
:::::::::::::::::::::::: solution
D) [[0], [0], [0, 3]]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/challenge5.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge6

``` python
# Output of this program?
import copy

a = (0, )
b = [a]
c1 = b
c2 = b.copy()
c3 = copy.deepcopy(b)

c1[0] += (1, )
c2[0] += (2, )
c3[0] += (3, )

print(b)
# --- possible answers ---
# A) [(0, )]
# B) [(0, 1)]
# C) [(0, 1, 2)]
# D) [(0, 1, 2, 3)]
```
:::::::::::::::::::::::: solution
B) [(0, 1)]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/copying/challenge6.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::: keypoints
- **assignment**: nothing is copied, all the values are shared
- **shallow copy**: only the first value is copied, all the nested values are shared
- **deep copy**: all the values are copied, nothing is shared
- **custom copy**: you decide what is copied and shared
- a value of immuable type is only copied when it has nested values of mutable type that need to be copied
::::::::::::::::::::::::::::::::::::::::::::::::
