
def sum_list(lst):
    if len(lst) == 0:  # stop condition
        return 0
    return lst[0] + sum_list(lst[1:])

print( sum_list([1, 2, 3, 4]) )  # 10
