import memory_graph as mg

a = [1]

b = a
b.append(2)  # also changes `a`

c = a
c += [3]     # also changes `a`

d = a
d = [4]      # assignment to `d`, no affect on `a`

e = a
e = e + [5]  # assignment to `e`, no affect on `a`
             # just like `x = e + 5` is an assignment to `x` 

print(a)  # [1, 2, 3]
mg.render(locals(), "assignment.png")
