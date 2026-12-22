import memory_graph as mg
import copy

def custom_copy(a):
    c = copy.copy(a)
    c[1] = copy.copy(a[1])
    return c

a = [ [1, 2], [3, 4] ]
c1 = a
c2 = copy.copy(a)  # equivalent to: a.copy() list(a) a[:]
c3 = custom_copy(a)
c4 = copy.deepcopy(a)

mg.render(locals(), "custom_copy.png")
