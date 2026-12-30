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

    def __hash__(self):
        return hash(tuple(self.v))  # defined hash() based on value

    def __eq__(self, other):
        return self.v == other.v  # define == based on value
        
a = Vector2D(3, 4)
b = a
c = Vector2D(3, 4)
d = Vector2D(10, 20)

myset = {a}
print(b in myset)  # True
print(c in myset)  # True
print(d in myset)  # False, correct as value of 'd' is not in myset

# as hash() is now based on value not identity
print(hash(a))  # 1079245023883434373
print(hash(c))  # 1079245023883434373

# and as == is now based on value not identity
print(a == c)  # True

# even though 'a' and 'c' have different identities
print(a is c)  # False
