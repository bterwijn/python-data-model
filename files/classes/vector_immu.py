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

    def __add__(self, other):  # enables addition (+)
        c = copy.deepcopy(self)  # create a deep copy of self
        c += other           # use the in-place addition method
        return c             # return the new object

    def to_immutable(self):
        return tuple(self.v)  # convert to an immutable tuple

    @classmethod
    def from_immutable(cls, immutable_tuple):
        return cls(*immutable_tuple)  # create a new instance from an immutable tuple
        
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
v3 = Vector2D(4, 6)
myset = {v1.to_immutable(), v3.to_immutable()}
print( v1.to_immutable() in myset )       # True
print( v2.to_immutable() in myset )       # False
print( (v1+v2).to_immutable() in myset )  # True

for v in myset:
    vec = Vector2D.from_immutable(v)  # convert back Vector2D
    print(type(vec), vec)  # print the result
