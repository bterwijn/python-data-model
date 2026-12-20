---
title: 'Reference'
---

## Glossary

- **Reference:** a connection from a name or container entry to an object.
- **Alias:** another name or reference to the same object.
- **Identity:** whether two references point to the same object, tested with `is`.
- **Mutation:** changing an existing mutable object.
- **Rebinding:** making a name refer to a different object.
- **Shallow copy:** a new outer object containing references to the original
  object's contents.
- **Deep copy:** a recursive copy of an object and its contents, subject to
  the copying behavior of their types.

See the [memory_graph Python Data Model guide](https://github.com/bterwijn/memory_graph#python-data-model)
and the [Python copy documentation](https://docs.python.org/3/library/copy.html).
