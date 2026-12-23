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

::::::::::::::::::::::::::::::::::::: challenge
## challenge2

``` python

def funcB(a, b):
    a.add(3)
    b.append(3)

def funcA(a, b):
    a |= {2}
    b += [2]
    funcB(a ,b)
    a |= {4}
    b += [4]

a = {1}
b = [1]
funcA(a, b)

print(a, b)
# --- possible answers ---
# A) {1} [1]
# B) {1} [1, 2, 4]
# C) {1, 2, 4} [1, 2, 4]
# D) {1, 2, 3, 4} [1, 2, 3, 4] 
```
:::::::::::::::::::::::: solution
# D) {1, 2, 3, 4} [1, 2, 3, 4]

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/challenge2.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge3

``` python

def func(a):
    a[1] = 'ONE'
    a[2] = 'TWO'
    a[3] = 'THREE'
    return a

a = {1: 'one', 2: 'two'}
b = func(a)

print(a[1], b[3])
# --- possible answers ---
# A) one two
# B) one THREE
# C) ONE TWO
# D) ONE THREE
```
:::::::::::::::::::::::: solution
D) ONE THREE

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/challenge3.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: challenge
## challenge4

``` python

def func(a, b, c ,d):
    a = 1
    b = [2]
    c = (3,)
    d = {4}

a = 10
b = [20]
c = (30,)
d = {40}

print(a, b, c, d)
# --- possible answers ---
# A) 10 [20] (30,) {40}
# B) 1 [20] (3,) {40}
# C) 10 [2] (30,) {4}
# D) 1 [2] (3,) {4}
```
:::::::::::::::::::::::: solution
A) 10 [20] (30,) {40}

run [MGWD](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/functions/challenge4.py&play)
:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints
- the mutability rules also apply when calling a function with arguments
- a function can give its result by returning, modifying in place, or both
::::::::::::::::::::::::::::::::::::::::::::::::
