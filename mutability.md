---
title: "Python Data Model"
teaching: 35
exercises: 20
---

:::::::::::::::::::::::::::::::::::::: questions

- How do Python names refer to objects?
- When does a change affect another name, and when is a copy independent?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Explain references, identity, aliasing, mutation, and rebinding.
- Predict the effects of assignment and shallow and deep copies of nested data.
- Use memory_graph to inspect relationships between Python objects.

::::::::::::::::::::::::::::::::::::::::::::::::


``` python
import memory_graph as mg

a = (4, 3, 2)
b = a
mg.render(locals(), 'immutable1.png')

b += (1,)
mg.render(locals(), 'immutable2.png')
```

html
<table>
    <tr>
        <td style="text-align: center;"><img src="files/immutable1.png" alt="immutable1.png"></td>
        <td style="text-align: center;"><img src="files/immutable2.png" alt="immutable2.png"></td>
    </tr>
    <tr>
        <td style="text-align: center;">immutable1.png</td>
        <td style="text-align: center;">immutable2.png</td>
    </tr>
</table>

dark

| ![mutable1.png](files/immutable1-dark.png){style="filter: none !important;"} | ![mutable2.png](files/immutable2-dark.png){style="filter: none !important;"} |
|:-----------------------------------------------------------:|:-------------------------------------------------------------:|
| immutable1.png | immutable2.png |

style

| ![mutable1.png](files/immutable1.png){style="filter: none !important;"} | ![mutable2.png](files/immutable2.png){style="filter: none !important;"} |
|:-----------------------------------------------------------:|:-------------------------------------------------------------:|
| immutable1.png | immutable2.png |

normal

| ![mutable1.png](files/immutable1.png) | ![mutable2.png](files/immutable2.png) |
|:-----------------------------------------------------------:|:-------------------------------------------------------------:|
| immutable1.png | immutable2.png |

Or see it in [Memory Graph Web Debugger](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/immutable_wd.py&play).



``` python
import memory_graph as mg

a = [4, 3, 2]
b = a
mg.render(locals(), 'mutable1.png')

b += [1]  # equivalent to:  b.append(1)
mg.render(locals(), 'mutable2.png')
```
| ![mutable1.png](files/mutable1.png) | ![mutable2.png](files/mutable2.png) |
|:-----------------------------------------------------------:|:-------------------------------------------------------------:|
| immutable1.png | immutable2.png |
Or see it in [Memory Graph Web Debugger](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/python-data-model/refs/heads/main/episodes/files/mutable_wd.py&play).
