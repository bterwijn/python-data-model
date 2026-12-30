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


factorial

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
