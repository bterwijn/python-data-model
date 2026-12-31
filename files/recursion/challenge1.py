import time
import random
random.seed(0)  # same random values each run

def binary_search_slow(lst, target):
    if len(lst) == 0:
        return False
    mid_index = len(lst) // 2
    mid_value = lst[mid_index]
    if mid_value == target:
        return True
    elif target < mid_value:
        return binary_search_slow(lst[:mid_index], target)
    else:
        return binary_search_slow(lst[mid_index+1:], target)

def binary_search_fast(lst, target, begin_index=0, end_index=None):
    if end_index is None:
        end_index = len(lst)
    return None

N = 10
lst = [random.randrange(N) for _ in range(N)]
lst.sort()  # binary search requires a sorted list
print(f'{lst=}')

print('=== binary_search_slow')
begin_time = time.time()
for i in range(N):
    found = binary_search_slow(lst, i)
    print(f"Search {i}", found)
print('time taken:', time.time() - begin_time, 'secs')

print('=== binary_search_fast')
begin_time = time.time()
for i in range(N):
    found = binary_search_fast(lst, i)
    print(f"Search {i}", found)
print('time taken:', time.time() - begin_time, 'secs')