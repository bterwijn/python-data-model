import memory_graph as mg

a = [ ]
a.append( [1, 2] )
a.append( [3, 4] )
print(a)  # [ [1, 2], [3, 4] ]

mg.render(locals(), "nested_list.png")