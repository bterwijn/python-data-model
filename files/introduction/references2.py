import memory_graph as mg

a = [1, 2]
b = [1, 2]
c = a
mg.render(locals(), 'locals1.png')

c[0] = 10
print(a, c)  # [10, 2] [10, 2]
mg.render(locals(), 'locals2.png')
