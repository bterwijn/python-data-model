import memory_graph as mg

a = [1]

b = a
b.append(2)  # change of value

c = a
c += [3]     # change of value

d = a
d = [4]      # assignment to `d`, no affect on `a`

e = a
e = e + [5]  # assignment of `d`, no affect on `a`
             # think `x = e + 5` is as assignment to `x` 

print(a)  # [1, 2, 3]
mg.render(locals(), "assignment.png")
