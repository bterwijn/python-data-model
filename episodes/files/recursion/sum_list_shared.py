import memory_graph as mg

def sum_list(lst, i=0):
    if i == len(lst):
        mg.render(mg.stack(), "sum_list_shared.png")
        return 0
    return lst[i] + sum_list(lst, i+1)

print( sum_list([1, 2, 3, 4]) )  # 10
