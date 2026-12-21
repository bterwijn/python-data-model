import memory_graph as mg

a = [1, 2]
b = [1, 2]
c = a
mg.render(locals(), 'locals1.png')

c[0] = 10
print(a, c)  # [10, 2] [10, 2]
mg.render(locals(), 'locals2.png')

a[1] = 200
print(a, c)  # [10, 200] [10, 200]
mg.render(locals(), 'locals3.png')
