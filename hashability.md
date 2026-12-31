---
title: "Hashability"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- Why can only values of immutable type be added to a set? 

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Understand the principle of hashing, and convertion to hashable types

::::::::::::::::::::::::::::::::::::::::::::::::

# Searching in list and set

Searching is a `set` is much faster than searching in a `list`. Lets look at file "mycontainers.py" where in function `create_containers(N)` create a `list` and `set` of the same `N` random strings to search in:


``` python
import string
import random
random.seed(0)  # same random values each run

def random_str(k=5):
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

N = 6
mylist, myset = mycontainers.create_containers(N)
print(f'{mylist=}')
print(f'{myset=}')
```

``` text
mylist=['mynbi', 'qpmzj', 'plsgq', 'ejeyd', 'tzirw', 'ztejd']
myset={'tzirw', 'mynbi', 'ztejd', 'plsgq', 'qpmzj', 'ejeyd'}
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
search list, count: 100000 time: 36.49775004386902
search set,  count: 99576 time: 0.007670879364013672
```

## Searching in list

Searching for exmaple "ztejd" in this list of length `N=10` starts with comparing with the value at index 0 and repeatedly increasing the index by 1 until the value is found or the end of the list is reached. This is slow when the list is large because it takes on average `N/2` comparisons when the value is present and `N` comparisons when the value is not present. 

![search_list.png](files/hashability/search_list.png)

## Searching in set

Searching in a set is much faster because a set stores each value at the index equal to the hash of each value modulo its size.

```python
print( hash("ztejd") )     # -4024744093399775545
print( hash("ztejd") % N)  # 5
```

So the "ztejd" value get stored at index 5. If we later search this value we again compute this index and only have to compare with the values stored at this index.

![search_set_one.png](files/hashability/search_set_one.png)

If we add all `N=10` values to the set we see that multiple values can be stored at the same index, but we only need to search through a small number of values.

![search_set.png](files/hashability/search_set.png)

Because if this hashing a set can not hold duplicate values and the order in which values are added is lost.

A set does this hashing when adding and searching automatically, but it keeps the details of its implementation hidden. See a Data Structures and Algorithms (DSA) course for more information about hashing and data structures like (hash) sets. 
Hashing allows for fast set operations even on large sets.

![set_operations.png](files/hashability/set_operations.png)

``` python

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print( a | b )  # union:                {1, 2, 3, 4, 5, 6}
print( a & b )  # intersection:         {3, 4}
print( a - b )  # difference:           {1, 2}
print( b - a )  # difference:           {5, 6}
print( a ^ b )  # symmetric difference: {1, 2, 5, 6}
```
TODO: say something about |=, &|, -=, ^=

## Adding a list to a set

However, when we try to add a list to a set we run into an exception.


``` python

myset = set()  # empty set
lst = [1, 2, 3]

try:
    myset.add(lst)  # add a list to a set?
except TypeError as e:
    print(f'Error: {e}')  # Error: unhashable type: 'list'
```

Because a list is an mutable value it can be changed via the `lst` reference **after** adding it to the set. Changing the list value without the set knowing, would change its hash value and therefore the list value would be at the wrong index and will no longer be found in the set.

![figure_list_in_set.png](files/hashability/figure_list_in_set.png)

For this reason Python does not not define a hash function for mutable types like a list. If you do want to add mutable values to a set, first convert them to an immutable type:

- list -> tuple
- set -> frozenset
- dict -> frozendict


``` python
from frozendict import frozendict

def to_immutable(obj):
    if isinstance(obj, list):
        return tuple(obj)
    elif isinstance(obj, set):
        return frozenset(obj)
    elif isinstance(obj, dict):
        return frozendict(obj)
    else:
        raise TypeError(f"Unsupported type: {type(obj)}")

def from_immutable(obj):
    if isinstance(obj, tuple):
        return list(obj)
    elif isinstance(obj, frozenset):
        return set(obj)
    elif isinstance(obj, frozendict):
        return dict(obj)
    else:
        raise TypeError(f"Unsupported type: {type(obj)}")

myset = set()  # empty set
lst = [1, 2, 3]
st = {1, 2 ,3}
dct = {1: 'a', 2: 'b', 3: 'c'}

myset.add(to_immutable(lst))  # covert to immutable type
myset.add(to_immutable(st))
myset.add(to_immutable(dct))

for i in myset:
    x = from_immutable(i)  # optionally convert back to mutable type
    print(type(x), x)
```

``` text
<class 'set'> {1, 2, 3}
<class 'dict'> {1: 'a', 2: 'b', 3: 'c'}
<class 'list'> [1, 2, 3]
```
## Dictionary

Just like a set, a dictionary uses hashing to store and quickly search elements. An element of a dictionary is a key-value pair. You search for a key and get access to its associated value.
The union operator is available for a dictionary where the values of the right-hand side overwrite the values of the left-hand side of the correspondig keys. The other set operators are not available.


``` python

a = {1: 'a' , 2: 'b' , 3: 'c' }
b = {2: 'bb', 3: 'cc', 4: 'dd'}

print( a | b )  # union: {1: 'a', 2: 'bb', 3: 'cc', 4: 'dd'}
print( b | a )  # union: {2: 'b', 3: 'c' , 4: 'dd', 1: 'a' }
```

As with a set, a dict can not have duplicate keys, but the order in which elements are added is preserved in contrast to a set. To preserve this order some extra memory is needed and adding and removing from a dictionary is slightly slower than a set.

## Why Immutable Types?

Why does Python have immutable types? Because values of immutable type can safely be stored in a set and dictionary. If a reference is used to change a value after adding it, the original value is preserved so the set or dict can still find it. 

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
