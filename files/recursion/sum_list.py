import memory_graph as mg

def sum_list(lst):
    if len(lst) == 0:  # stop condition
        mg.render(mg.stack(), "sum_list.png")
        return 0
    return lst[0] + sum_list(lst[1:])

print( sum_list([1, 2, 3, 4]) )  # 10
