import memory_graph as mg

class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]

    def __repr__(self):  # enables printing
        return f"Vector2D({self.v[0]}, {self.v[1]})"
        
v1 = Vector2D(3, 4)
v2 = v1
mg.render(locals(), "vec1.png")

v2.v.append(5)  # test mutability: v2 changes v1
v2.more = 100
mg.render(locals(), "vec2.png")