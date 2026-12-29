import memory_graph as mg
import copy

class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]

    def __repr__(self):  # enables printing
        return f"Vector2D({self.v[0]}, {self.v[1]})"

    def __iadd__(self, other):  # enables in-place addition (+=)
        self.v[0] += other.v[0]
        self.v[1] += other.v[1]
        return self  # allows chaining of operations

    def copy(self):
        return copy.deepcopy(self)  # create a deep copy of self

    def __add__(self, other):  # enables addition (+)
        c = self.copy()  # create a copy of self
        c += other       # use the in-place addition method
        return c         # return the new object

a = Vector2D(3, 4)
b = a
c = Vector2D(1, 2)
mg.render(locals(), "vector2d1.png")

b += c     # change of value, changes 'a'
b = b + c  # assignment of new value, 'a' is unaffected
mg.render(locals(), "vector2d2.png")

print(f'{a=}')  # a=Vector2D(4, 6)
print(f'{b=}')  # b=Vector2D(5, 8)
print(f'{c=}')  # c=Vector2D(1, 2)