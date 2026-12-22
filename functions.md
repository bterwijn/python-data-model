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
When calling functions it's helpful to make a memory graph of the whole **call stack** that includes each active function call with local variables. We can do that using for example:

```python
mg.render(mg.stack(), "filename.png")
```

When calling a function with arguments the same mutability rules apply. In the example below we call function `add_value()` with a `lst`, `tpl` , and `int`. Figure [add_value1.png](#add_value1.png) shows the state of the program just after calling the `add_value()` function, the local variables `lst` and `tpl` of the `add_value()` call reference the same value as the global `lst` and `tpl` variables.

Figue [add_value2.png](#add_value2.png) shows the state after adding `value` to the `lst` and `tpl` variables. Because a `lst` is of a mutable type it changes in place so the global `lst` variable also changes. Because `tpl` is of an immutable type an automatic copy is made so this change is confined to the local `tpl` variable and not the global one.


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
Therefore, we only see a change in the `lst` when printing the global `lst` and `tpl` variables at the end:


``` text
lst=[1, 2, 3, 4]
tpl=(1, 2, 3)
```
<a id="add_value1.png"></a><a id="add_value2.png"></a>

![add_value.png](files/functions/add_value1.png) | ![add_value.png](files/functions/add_value2.png) |
|:--------------:|:--------------:|
| add_value1.png | add_value2.png |

Run this program in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/add_value_wd.py&play) to see each step.

## Step Over
When the 'next line' highlight is at `add_value(lst, tpl, 4)` on [line 9 in MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/add_value_wd.py&breakpoints=9&continues=1), as in figure [step_over.png](#step_over.png), we have a choice. We can either click 'Step Into' to see the execution of the function call starting on line 3, or click 'Step Over' to execute the function without showing the steps and move straight to line 10. 

When you click 'Step Into' but change our mind and don't want to see the remaing execution of the function, you can click 'Step Out' to execute the remainder of the function without showing it. Play around and get familiar with the these user interface elements.

<a id="step_over.png">
![step_over.png](files/functions/step_over.png) 


## Return new or modify in place

In the example below we have two different functions that convert a list of temperatures from celcius to farenheit:

```python
to_farenheit(temperatures: list[float]) -> list[float]
```
takes in a list in celsius and returns a new list in farenheit, see figure [to_farenheit.png](#to_farenheit.png)

```python
to_farenheit_in_place(temperatures: list[float]) -> None
```
takes in a list in celcius and changes it in place and returns nothing, see figure [to_farenheit_in_place.png](#to_farenheit_in_place.png.png)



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

temperatures = [8.0, 14.0, 23.5]  # in celsius
print(f'{temperatures=}')

temperatures_f1 = to_farenheit(temperatures)  # returns a new list
print(f'{temperatures_f1=}')

temperatures_f2 = temperatures.copy()   # copies to preserve the original
to_farenheit_in_place(temperatures_f2)  # modifies the existing list
print(f'{temperatures_f2=}')
```
The result is the same, the difference is how much memory is used by these functions.

``` text
temperatures=[8.0, 14.0, 23.5]
temperatures_f1=[46.4, 57.2, 74.3]
temperatures_f2=[46.4, 57.2, 74.3]
```
<a id="to_farenheit.png"></a><a id="to_farenheit_in_place.png"></a>

![add_value.png](files/functions/to_farenheit.png) | ![add_value.png](files/functions/to_farenheit_in_place.png) |
|:--------------:|:--------------:|
| to_farenheit.png | to_farenheit_in_place.png |

Funtion `to_farenheit()` makes a new list so uses twice the memory and is slower than function `to_farenheit_in_place()` that modifies in place. On the other hand, `to_farenheit_in_place()` may surprice programmers by modifying the list in place which could easily cause bugs if a programmer is not careful. It's important to be clear in documentation about a function modifying data in place.

Run this program step by step in [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/farenheit_wd.py&play).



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
