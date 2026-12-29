import memory_graph as mg

a = [1, 2]
b = a
c = [3]
mg.render(locals(), "list_add1.png")

b += c     # change of value, changes 'a'
b = b + c  # assignment of new value, 'a' is unaffected
mg.render(locals(), "list_add2.png")