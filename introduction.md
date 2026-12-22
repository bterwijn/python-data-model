---
title: "Python Data Model"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- How do Python variables refer to values?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Understand references and identity

::::::::::::::::::::::::::::::::::::::::::::::::

# References

The **Python Data Model** defines how data is organized in Python. It defines that a variable is just a name that references a value (also called an object) and that multiple variables can reference the same value.

An example, here we create three variables `a`, `b`, and `c` that each reference a list value. Because of the `c = a` assignment the variable `c` references the same value as `a`, this is called **aliasing**. We can think of it as `a` and `c` sharing a value. We can visualize sharing by making a memory graph of all the local variables and saving it as "locals1.png".


``` python
import memory_graph as mg

a = [1, 2]
b = [1, 2]
c = a
mg.render(locals(), 'locals1.png')

```
![locals1.png](files/introduction/locals1.png) |
|:---------------:|
| locals1.png |

## Identity

We can use the `id()` function to get the identity of a value, or the `is` operator to test if variables reference the same value. If two variables reference the same value, here `a` and `c`, their identity is same `id()` and `a is c` returns `True`. But, testing this way gets impractical as a program gets larger and gets more variables. A quicker way to understand which values are shared is making a memory graph.


``` python
print(id(a))  # 139331986756160  different number each run
print(id(b))  # 139331986754368
print(id(c))  # 139331986756160  same as id(a)

print(a is c)  # True   do reference the same value
print(a == c)  # True   values are equal, both [1, 2]

print(a is b)  # False  don't reference the same value
print(a == b)  # True   values are equal, both [1, 2]
```

Note that `a is b` tests is `a` and `b` have the same identity so it returns `False`, whereas `a == b` tests if their value is equal so it returns `True` as both reference a `[1, 2]` list value.


## Changing Shared Values

If we now use `c[0] = 10` to set the first value in the list to `10`, we see that both `c` and `a` change.


``` python
import memory_graph as mg

a = [1, 2]
b = [1, 2]
c = a
mg.render(locals(), 'locals1.png')

c[0] = 10
print(a, c)  # [10, 2] [10, 2]
mg.render(locals(), 'locals2.png')
```
![locals2.png](files/introduction/locals2.png) |
|:---------------:|
| locals2.png |

Similarly if we use `a[1] = 200` to set the second value to `200`, we also see that both `c` and `a` change.


``` python
import memory_graph as mg

a = [1, 2]
b = [1, 2]
c = a
mg.render(locals(), 'locals1.png')

c[0] = 10
print(a, c)  # [10, 2] [10, 2]
mg.render(locals(), 'locals2.png')

a[1] = 200
print(a, c)  # [10, 200] [10, 200]
mg.render(locals(), 'locals3.png')
```
![locals3.png](files/introduction/locals3.png) |
|:---------------:|
| locals3.png |

## Memory Graph

We can render and save a memory graph of any value, like `locals()` or a variable, to many different file formats like 'png', 'pdf', 'svg', ... using:

```python
mg.render(any_value, "filename.pdf")
```

We can also make a memory graph pop up instantly by using:

```python
mg.show(any_value)
```

or pop up and wait for an &lt;Enter&gt; key press before continuing further Python execution using:

```python
mg.block(show, any_value)
```

## Memory Graph Web Debugger

An even better way to see the memory graph is to run a Python program in the Memory Graph Web Debugger (MGDB) where we don't need to add any `mg.render`, `mg.show`, ... calls to our program. We can run our previous program in MGDB by [clicking this link](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/introduction/references3_wd.py&dark&play), open this link now in a separate tab (by middle or right mouse click?).

The program runs line by line until it is finished and shows the memory graph at each step.

![MGWD.png](files/introduction/MGWD.png)

Play around and get familiar with the following user interface elements:

- **Play/Pause**, starts or pauses the execution of lines until program termination
- **Speed**, controls the execution speed of a program
- **Step Into**, executes just a single line (use when paused) 
- **History**, stores the state of previously executed lines that we can look back in (drag the blue rectangle left and right)

where

- **Last Line** highlights the last line that was executed
- **Next Line** highlights the next line that will be executed

![MGWD_highlights.png](files/introduction/MGWD_highlights.png)

## Mental Model

It's important to have the right mental model to think about data in Python. The Memory Graph Web Debugger will help think in terms of references and help with other topics that we will soon discuss.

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

::::::::::::::::::::::::::::::::::::: challenge
## challenge2

``` python
# Output of this program?
a = [10, 20]
b = [10, 20]
c = a

c.append(30)

print(a, b)
# --- possible answers ---
# A) [10, 20] [10, 20]
# B) [10, 20] [10, 20, 30]
# C) [10, 20, 30] [10, 20]
# D) [10, 20, 30] [10, 20, 30]
```
:::::::::::::::::::::::: solution
C) [10, 20, 30] [10, 20]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/introduction/challenge2.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge3

``` python
# Output of this program?
a = [10, 20]
b = [10, 20]
c = b
d = a

c.append(30)
d.extend([40, 50])
b += [40, 50]

print(a, b)
# --- possible answers ---
# A) [10, 20] [10, 20]
# B) [10, 20] [10, 20, 40, 50]
# C) [10, 20] [10, 20, 30, 40, 50]
# D) [10, 20, 40, 50] [10, 20, 30, 40, 50]
```
:::::::::::::::::::::::: solution
D) [10, 20, 40, 50] [10, 20, 30, 40, 50]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/introduction/challenge3.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints
- variables are names that reference a value
- multiple variables can reference the same value and share it (aliasing)
- a memory graph can help us understand what data is shared
- the Memory Graph Web Debugger (MGDB) shows the memory graph at each step of program execution
::::::::::::::::::::::::::::::::::::::::::::::::
