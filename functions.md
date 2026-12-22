---
title: "Functions"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- How to think about arguments to a function?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Understand that mutability rules apply to function arguments.

::::::::::::::::::::::::::::::::::::::::::::::::

# Functions



``` python
import memory_graph as mg

def add_value(lst, tpl, value):
    mg.render(mg.stack(), "add_value1.png")
    lst += [value]
    tpl += (value,)
    mg.render(mg.stack(), "add_value2.png")

lst = [1, 2, 3]
tpl = (1, 2, 3)

add_value(lst, tpl, 4)
print(f'{lst=}')
print(f'{tpl=}')
```

``` text
lst=[1, 2, 3, 4]
tpl=(1, 2, 3)
```
![add_value.png](files/functions/add_value1.png) | ![add_value.png](files/functions/add_value2.png) |
|:--------------:|:--------------:|
| add_value1.png | add_value2.png |

see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/add_value_wd.py&play)





``` python
import memory_graph as mg

def c_to_f(celsius: float) -> float:
    """ Convert Celsius to Farenheit """
    return (celsius * 9 / 5) + 32

def to_farenheit(temperatures: list[float]) -> list[float]:
    farenheit = [c_to_f(c) for c in temperatures]
    mg.render(mg.stack(), "to_farenheit.png")
    return farenheit

def to_farenheit_in_place(temperatures: list[float]) -> None:
    for index, value in enumerate(temperatures):
        temperatures[index] = c_to_f(value)
    mg.render(mg.stack(), "to_farenheit_in_place.png")

temperatures = [8.0, 14.0, 23.5]
print(f'{temperatures=}')

temperatures_f1 = to_farenheit(temperatures)  # returns a new list
print(f'{temperatures_f1=}')

temperatures_f2 = temperatures.copy()   # makes a copy first
to_farenheit_in_place(temperatures_f2)  # modifies the existing list
print(f'{temperatures_f2=}')
```

``` text
temperatures=[8.0, 14.0, 23.5]
temperatures_f1=[46.4, 57.2, 74.3]
temperatures_f2=[46.4, 57.2, 74.3]
```
![add_value.png](files/functions/to_farenheit.png) | ![add_value.png](files/functions/to_farenheit_in_place.png) |
|:--------------:|:--------------:|
| to_farenheit.png | to_farenheit_in_place.png |

see it in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/farenheit_wd.py&play)




<!--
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



::::::::::::::::::::::::::::::::::::: keypoints
- variables are names that reference a value
- multiple variables can reference the same value and share it (aliasing)
- a memory graph can help us understand what data is shared
- the Memory Graph Web Debugger (MGDB) shows the memory graph at each step of program execution
::::::::::::::::::::::::::::::::::::::::::::::::
-->
