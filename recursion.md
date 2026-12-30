---
title: "Recursion"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- TODO

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- TODO
::::::::::::::::::::::::::::::::::::::::::::::::



``` python
import memory_graph as mg

def factorial(n):
    if n==0:
        mg.render(mg.stack(), "factorial.png")
        return 1
    result = n * factorial(n-1)
    return result

print(factorial(4))  # 24
```
![nested_list.png](files/recursion/factorial.png) |
|:-------------:|
| factorial.png |
see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/recursion/factorial_wd.py&play)



``` python
import memory_graph as mg

def sum_list(lst):
    if not lst:
        mg.render(mg.stack(), "sum_list.png")
        return 0
    return lst[0] + sum_list(lst[1:])

print( sum_list([1, 2, 3, 4]) )  # 10
```
![nested_list.png](files/recursion/sum_list.png) |
|:------------:|
| sum_list.png |
see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/recursion/sum_list_wd.py&play)



``` python
import memory_graph as mg

def sum_list(lst, i=0):
    if i == len(lst):
        mg.render(mg.stack(), "sum_list_shared.png")
        return 0
    return lst[i] + sum_list(lst, i+1)

print( sum_list([1, 2, 3, 4]) )  # 10
```
![nested_list.png](files/recursion/sum_list_shared.png) |
|:-------------------:|
| sum_list_shared.png |
see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/recursion/sum_list_shared_wd.py&play)

'Continue' button

multiply list, copy, shared

better understand the call stack, eacj function call gets its own local variables until it returns

invocation tree reference

<!--
::::::::::::::::::::::::::::::::::::: challenge
## challenge1

``` python

def function(a, b, c, d):
    a += 10
    b += [10]
    c += {10}
    d += (10,)

a = 100
b = [100]
c = {100}
d = (100,)
function(a, b, c, d)

print(a, b, c, d)
# --- possible answers ---
# A) 100 [100] {100} (100,)
# B) 100 [100, 10] {100} (100)
# C) 100 [100, 10] {100, 10} (100)
# D) 110 [100, 10] {100, 10} (100, 10)
```
:::::::::::::::::::::::: solution
C) 100 [100, 10] {100, 10} (100)

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/challenge1.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::: keypoints
- the mutability rules also apply when calling a function with arguments
- a function can give its result by returning, modifying in place, or both
::::::::::::::::::::::::::::::::::::::::::::::::
-->
