---
title: Setup
---

You should be familiar with running Python code and with basic lists and
variables. No data files are needed.

## Run locally

Install Python 3 and [Graphviz](https://graphviz.org/download/), including its
`dot` executable. In a terminal, install memory_graph with:

```bash
python -m pip install --upgrade memory_graph
```

On systems where Python 3 is invoked as `python3`, use that command instead.
Check the installation with:

```bash
python -c "import memory_graph; print('memory_graph is available')"
dot -V
```

Run each lesson example as a Python script, or in an interactive Python
session. `mg.render` writes a PNG into the current working directory; open it
with an image viewer. If `dot` is not found, ensure Graphviz is installed and
its executable is on your PATH.

## Use a browser instead

The [Memory Graph Web Debugger](https://memory-graph.com/) runs without local
installation. Enter a Python example there and step through it to inspect the
graph. For a ready-to-run comparison of copies, open
[the copying example](https://memory-graph.com/#codeurl=https://raw.githubusercontent.com/bterwijn/memory_graph/refs/heads/main/src/copies.py&play).
In the debugger, omit `import memory_graph` and `mg.render` lines: the debugger
displays the program state itself.
