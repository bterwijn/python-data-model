---
title: "Hashability"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- Why are `set` and `dict` fast?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Understand the principle of hashing, and convertion to hashable types

::::::::::::::::::::::::::::::::::::::::::::::::

# Searching in list and set

Searching is a `set` is much faster than searching in a `list`. Lets look at file "mycontainers.py" where in function `create_containers(N)` create a `list` and `set` of the same `N` random strings to search in:


``` python
import string
import random

def random_str(k=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(k))

def create_containers(N):
    mylist = [random_str() for _ in range(N)] 
    myset  = set(mylist)
    return mylist, myset
```

Here we create and print `mylist` and `myset` of length `N=4`.


``` python
import mycontainers

N = 4
mylist, myset = mycontainers.create_containers(N)
print(f'{mylist=}')
print(f'{myset=}')
```

``` text
mylist=['bvqzwtxwcx', 'kdjrwulvub', 'vvkjypvwva', 'ncffhkauap']
myset={'kdjrwulvub', 'ncffhkauap', 'vvkjypvwva', 'bvqzwtxwcx'}
```

If we create `mylist` and `myset` of length `N=100000` and measure the time it takes to search each element in, we see that searching in a set is about 4500 times faster on average.


``` python
import mycontainers
import time

N = 100000
mylist, myset = mycontainers.create_containers(N)

count = 0
start = time.time()
for i in mylist:
    if i in mylist:  # search in list is O(n)
        count += 1
print(f"search list, count: {count} time: {time.time() - start}")

count = 0
start = time.time()
for i in myset:
    if i in myset:  # search in set is O(1)
        count += 1
print(f"search set,  count: {count} time: {time.time() - start}")
```

``` text
search list, count: 100000 time: 34.269134521484375
search set,  count: 100000 time: 0.007456064224243164
```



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
