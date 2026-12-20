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


``` python
import memory_graph as mg

a = [4, 3, 2]
b = a
mg.render(locals(), 'mutable1.png')

b += [1]  # equivalent to:  b.append(1)
mg.render(locals(), 'mutable2.png')
```
