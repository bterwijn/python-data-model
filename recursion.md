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

## Factorial

The factorial of 4, written as `4!`, is `1 * 2 * 3 * 4 = 24`. We can compute this using:

```python
import math

print(math.factorial(4)) # 24
```

We can also use a recursive function to compute `4!`. A recursive function is a function that calls itself. Then we also need a base case as stop condition to prevent the function from calling itself indefinitely. Each time a function it called it gets added to the call stack with its local variables, so that each separate call has its own local variables.


``` python
import memory_graph as mg

def factorial(n):
    if n==0:  # stop condition
        mg.render(mg.stack(), "factorial.png")
        return 1
    result = n * factorial(n-1)
    return result

print(factorial(4))  # 24
```

The `factorial()` function is called five time, reducing `n` each time, until the stop condition `n == 0` is reached. Then these function calls start returning their result one by one producing the result.

![nested_list.png](files/recursion/factorial.png) |
|:-------------:|
| factorial.png |

Watch each step of the recursive execution in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/recursion/factorial_wd.py&timestep=1&play). The final result is computed as: 

```
factorial(4) = 4 * factorial(3)
             = 4 * 3 * factorial(2)
             = 4 * 3 * 2 * factorial(1)
             = 4 * 3 * 2 * 1
             = 4 * 3 * 2
             = 4 * 6
             = 24
```

## Summing a list

Similarly we can also using recursion to compute the summuation of a list, say `sum([[1, 2, 3, 4]])` which should result in `10`. We can do this with our own recursive `sum_list([1, 2, 3, 4])` function that repeatedly adds the first element `1` to the remainder of the list `sum_list([2, 3, 4])`. 


``` python
import memory_graph as mg

def sum_list(lst):
    if len(lst) == 0:  # stop condition
        mg.render(mg.stack(), "sum_list.png")
        return 0
    return lst[0] + sum_list(lst[1:])

print( sum_list([1, 2, 3, 4]) )  # 10
```
![nested_list.png](files/recursion/sum_list.png) |
|:------------:|
| sum_list.png |
see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/recursion/sum_list_wd.py&timestep=1&play)

Each function calls the next function with `lst[1:]`. This is the slicing operator that creates a sublist starting at index 1 to the end. But, this sublist creation takes processing time and memory. It is faster to pass a single list to all functions calls with a start index that tells the function where the list starts. 


``` python
import memory_graph as mg

def sum_list(lst, start_index=0):
    if start_index == len(lst):  # stop condition
        mg.render(mg.stack(), "sum_list_shared.png")
        return 0
    return lst[start_index] + sum_list(lst, start_index+1)

print( sum_list([1, 2, 3, 4]) )  # 10
```
![nested_list.png](files/recursion/sum_list_shared.png) |
|:-------------------:|
| sum_list_shared.png |
see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/recursion/sum_list_shared_wd.py&timestep=1&play)

This is faster and generally better, but now all the function calls share the same list so that when one changes the list all functions see the effect and so this could also be a source of bugs. Be careful with sharing value.

We discussed recursion here to get a better understand of the call stack. Each function call gets its own local variables on the call stack, but these variable can share their value if you choose to. We will stop here but much more can be said about recursion as it's a powerful way of programming and thinking for certain problems. If later you want to learn more about recursion have a look at [this recursion explanation](https://github.com/bterwijn/invocation_tree#iteration-and-recursion) that uses the invocation_tree visualizer instead of memory_graph visualizer that we use here.



TODO 'Continue' button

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
