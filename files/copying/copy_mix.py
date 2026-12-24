import memory_graph as mg
import copy

a = ((1, 2), [3, 4]) # nested immutable and mutable values
c1 = a
c2 = copy.copy(a)
c3 = copy.deepcopy(a)

mg.render(locals(), "copy_mix.png")