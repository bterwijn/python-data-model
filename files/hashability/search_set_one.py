import memory_graph as mg
import mycontainers
import time
import random
random.seed(0)  # same random values each run
mg.dark_mode(True)
mg.transparent_background(True)
mg.config.type_labels = False
del mg.config.type_to_color[list]
mg.mg.splines('line')


N = 10
mylist, myset = mycontainers.create_containers(N)
mylist = mylist[5:6]

fakeset = [None] * 10
for i in mylist:
    h = hash(i) % N
    if fakeset[h] is None:
        fakeset[h] = []
    fakeset[h].append(i)

mg.render(fakeset, "search_set_one.png")
