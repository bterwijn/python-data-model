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
        
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
print(f'{v1=}')  # v1=Vector2D(3, 4)
print(f'{v2=}')  # v2=Vector2D(1, 2)
v1 += v2
print(f'{v1=}')  # v1=Vector2D(4, 6)   v1 changed
v3 = v1 + v2
print(f'{v1=}')  # v1=Vector2D(4, 6)   v1 unchanged
print(f'{v3=}')  # v3=Vector2D(5, 8)
   