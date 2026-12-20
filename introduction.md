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

## Reading a memory graph

Python names refer to objects. Assignment binds a name to an object; it does
not normally copy the object. Containers such as lists also hold references to
objects. In a memory graph, follow the arrows from names or container entries
to the objects they reference. Two arrows pointing to the same object indicate
sharing.

The figures in this lesson are generated with
[memory_graph](https://github.com/bterwijn/memory_graph#python-data-model).
To generate your own, follow the [setup instructions](../learners/setup.md).
Each code example is independent. Run it in a Python script, then open the
named PNG file. `mg.render` writes a graph of the supplied mapping of names to
objects; passing a small mapping keeps the graph focused.

## References and aliasing

```python
import memory_graph as mg

a = [4, 3, 2]
b = a
b.append(1)
print(a, b)
print(a is b)
mg.render({"a": a, "b": b}, "aliasing.png")
```

```output
[4, 3, 2, 1] [4, 3, 2, 1]
True
```

![A memory graph with both a and b pointing to the same list, containing 4, 3, 2, and 1.](https://raw.githubusercontent.com/bterwijn/memory_graph/main/images/mutable2.png){alt='Both a and b point to one list containing 4, 3, 2, and 1.'}

`a` and `b` are **aliases**: both refer to the same list. `append` mutates
that list, so the change is visible through either name. `is` tests object
identity, whereas `==` compares values: two separate lists can be equal
without being the same object.

```python
x = [1, 2]
y = [1, 2]
print(x == y, x is y)
```

```output
True False
```

## Mutation and rebinding

Lists, dictionaries, and sets are mutable: their contents can change without
replacing the object. Integers, strings, and tuples are immutable: they cannot
be changed in place. Operations that appear to change an immutable object
instead produce another value and bind the name to it.

```python
import memory_graph as mg

a = (4, 3, 2)
b = a
mg.render({"a": a, "b": b}, "tuple-before.png")
b += (1,)
mg.render({"a": a, "b": b}, "tuple-after.png")
print(a, b)
```

```output
(4, 3, 2) (4, 3, 2, 1)
```

![Before tuple concatenation, a and b refer to the same tuple.](https://raw.githubusercontent.com/bterwijn/memory_graph/main/images/immutable1.png){alt='Both a and b point to one tuple containing 4, 3, and 2.'}

![After tuple concatenation, b refers to a different tuple.](https://raw.githubusercontent.com/bterwijn/memory_graph/main/images/immutable2.png){alt='a points to the original tuple and b points to a tuple containing 4, 3, 2, and 1.'}

The first graph has two arrows to one tuple. In the second, `b` has been
**rebound** to the result of concatenation; `a` still refers to the original
tuple. Immutability is not recursive: a tuple cannot replace its entries, but
a list inside it can still be mutated.

Rebinding also matters for mutable objects. For lists, `+=` extends the
existing list, whereas `+` creates a new list:

```python
a = [100, 200]
b = a
b += [300]
print(a, b, a is b)
b = b + [400]
print(a, b, a is b)
```

```output
[100, 200, 300] [100, 200, 300] True
[100, 200, 300] [100, 200, 300, 400] False
```

The behavior of `+=` depends on the type; do not assume it always mutates.

::::::::::::::::::::::::::::::::::::: challenge

## Predict the aliases

Before running this code, predict the two lists and whether `a is b` is true.
Draw the arrows after each assignment, and check your prediction with
`mg.render({"a": a, "b": b}, "challenge-alias.png")`.

```python
import memory_graph as mg

a = [1, 2]
b = a
b.append(3)
b = [4]
```

:::::::::::::::::::::::: solution

`a` is `[1, 2, 3]`, `b` is `[4]`, and `a is b` is `False`. The append
changed the shared list; the final assignment rebound only `b`.

:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

## Assignment, shallow copy, and deep copy

For nested lists, compare these three ways to bind another name:

```python
import copy
import memory_graph as mg

a = [[1, 2], ["x", "y"]]
c1 = a
c2 = copy.copy(a)
c3 = copy.deepcopy(a)
mg.render({"a": a, "c1": c1, "c2": c2, "c3": c3}, "copies.png")
```

![Memory graph comparing assignment, a shallow copy, and a deep copy of a nested list.](https://raw.githubusercontent.com/bterwijn/memory_graph/main/images/copy_mutable.png){alt='a and c1 share the outer list; c2 has a separate outer list pointing to the same inner lists; c3 has separate outer and inner lists.'}

- Assignment (`c1`) copies no list: it refers to the same outer list as `a`.
- A **shallow copy** (`c2`) creates a new outer list, but its entries refer to
  the same inner lists as `a`. For lists, `a.copy()` and `a[:]` are also
  shallow copies.
- A **deep copy** (`c3`) recursively copies the nested mutable lists, so
  changes to those lists do not affect `a`.

For example, after the code above, `c2.append([3])` does not change `a`,
but `c2[0].append(3)` changes the inner list shared with `a` and `c1`.
`c3[0].append(4)` changes only the deep-copied inner list.

Deep copying does not promise a distinct object for every value: immutable
objects may be shared, and the copy mechanism preserves sharing within the
copied structure. Custom objects can also define their own copying behavior.
For example, a deep copy of a tuple containing a list must copy the list even
though the tuple itself is immutable.

::::::::::::::::::::::::::::::::::::: challenge

## Predict a nested copy

What does each `print` show? Draw a graph first, then run the code and use
memory_graph to inspect `original`, `shallow`, and `deep`.

```python
import copy
import memory_graph as mg

original = [[1], [2]]
shallow = original.copy()
deep = copy.deepcopy(original)
shallow[0].append(3)
deep[1].append(4)
shallow.append([5])
print(original)
print(shallow)
print(deep)
mg.render({"original": original, "shallow": shallow, "deep": deep},
          "challenge-copies.png")
```

:::::::::::::::::::::::: solution

```output
[[1, 3], [2]]
[[1, 3], [2], [5]]
[[1], [2, 4]]
```

The first inner list is shared by `original` and `shallow`. Their outer lists
are separate, and the nested lists in `deep` are separate from the originals.

:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints

- Assignment binds a name to an object; aliases share an object.
- Mutation changes an object, while rebinding changes what one name refers to.
- A shallow copy shares nested objects; a deep copy recursively copies nested
  mutable objects, subject to the object's copying behavior.
- A memory graph makes references and shared objects visible.

::::::::::::::::::::::::::::::::::::::::::::::::
