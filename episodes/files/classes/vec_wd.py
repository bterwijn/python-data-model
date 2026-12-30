
class Vector2D:
    def __init__(self, x, y):
        self.v = [x, y]
       
v1 = Vector2D(3, 4)
v2 = v1

v2.v.append(5)  # test mutability: v2 changes v1
v2.more = 100   #                  v2 changes v1
