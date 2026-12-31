
def sum_list(lst, start_index=0):
    if start_index == len(lst):  # stop condition
        return 0
    return lst[start_index] + sum_list(lst, start_index+1)

print( sum_list([1, 2, 3, 4]) )  # 10
