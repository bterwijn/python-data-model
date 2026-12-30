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

    def to_immutable(self):
        return tuple(self.v)  # convert to an immutable tuple

    @classmethod
    def from_immutable(cls, immutable_tuple):
        return cls(*immutable_tuple)  # create a new instance from an immutable tuple


a = Vector2D(3, 4)
b = a
c = Vector2D(3, 4)
d = Vector2D(10, 20)

myset = {a.to_immutable()}
print(b.to_immutable() in myset)  # True
print(c.to_immutable() in myset)  # True
print(d.to_immutable() in myset)  # False, correct as value of 'd' is not in myset

for v in myset:
    vec = Vector2D.from_immutable(v)  # convert back to Vector2D
    print(type(vec), vec)  # print the result
