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

    def __eq__(self, other):
        return self.v == other.v  # enables equality comparison (==)

    def __hash__(self):
        return hash(tuple(self.v))  # enables hashing
        
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
v3 = Vector2D(4, 6)
myset = {v1, v3}
print( v1 in myset )       # True
print( v2 in myset )       # False
print( (v1+v2) in myset )  # True

for v in myset:
    print(type(v), v)  # print the result
