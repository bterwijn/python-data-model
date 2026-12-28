import memory_graph as mg
import mycontainers
import time
import random
random.seed(0)  # same random values each run
mg.config.type_labels = False
del mg.config.type_to_color[list]

N = 10
mylist, myset = mycontainers.create_containers(N)

mg.render(mylist, "search_list.png")
