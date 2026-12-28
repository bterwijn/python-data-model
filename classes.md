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
