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

# Copying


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
* `c2` is a **shallow copy**, only the first value is copied, all the underlying values are shared
* `c3` is a **deep copy**, all the values are copied, nothing is shared


``` python
import memory_graph as mg
import copy

a = [ [1, 2], [3, 4] ]
c1 = a
c2 = copy.copy(a)  # equivalent to: a.copy() list(a) a[:]
c3 = copy.deepcopy(a)

mg.render(locals(), "copying1.png")

a[0].append(200)
a.append( [5, 6] )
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




::::::::::::::::::::::::::::::::::::: challenge
## challenge1

``` python
# Output of this program?
a = [100, 200]
b = [100, 200]
c = b
d = a

print(a is c, b == a, b is c, d == b)
# --- possible answers ---
# A) False True True True
# B) False True True False
# C) True True False False
# D) True False True True
```
:::::::::::::::::::::::: solution
A) False True True True

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/introduction/challenge1.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::


<!--
::::::::::::::::::::::::::::::::::::: keypoints
- variables are names that reference a value
- multiple variables can reference the same value and share it (aliasing)
- a memory graph can help us understand what data is shared
- the Memory Graph Web Debugger (MGDB) shows the memory graph at each step of program execution
::::::::::::::::::::::::::::::::::::::::::::::::
-->
