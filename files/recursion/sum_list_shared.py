import memory_graph as mg

def sum_list(lst, start_index=0):
    if start_index == len(lst):  # stop condition
        mg.render(mg.stack(), "sum_list_shared.png")
        return 0
    return lst[start_index] + sum_list(lst, start_index+1)

print( sum_list([1, 2, 3, 4]) )  # 10
