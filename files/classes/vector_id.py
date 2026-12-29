import vector2d

a = vector2d.Vector2D(3, 4)
b = a
c = vector2d.Vector2D(3, 4)

myset = {a}
print(b in myset)  # True
print(c in myset)  # False, *PROBLEM*

# default __hash__ is based on object identity, not value equality.
print(hash(a))
print(hash(b))
print(hash(c))

# default __eq__is based on object identity, not value equality.
print(a == b)
print(a == c)


