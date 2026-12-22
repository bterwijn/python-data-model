import memory_graph as mg
import copy

a = [ [1, 2], [3, 4] ]
c1 = a
c2 = copy.copy(a)  # equivalent to: a.copy() list(a) a[:]
c3 = copy.deepcopy(a)

mg.render(locals(), "copying1.png")
