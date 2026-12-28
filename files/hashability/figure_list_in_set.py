import memory_graph as mg
import mycontainers
import time
import random
random.seed(0)  # same random values each run
mg.dark_mode(True)
mg.transparent_background(True)
mg.config.type_labels = False
del mg.config.type_to_color[list]
del mg.config.type_to_color[dict]
del mg.config.type_to_color[mg.Node_Key_Value]
#mg.mg.splines('line')


N = 10
lst = [1, 2, 3]

fakeset = [None] * 10
h = 5
if fakeset[h] is None:
    fakeset[h] = []
fakeset[h].append(lst)

mg.render({'lst':lst, 'myset': fakeset}, "figure_list_in_set.png")
