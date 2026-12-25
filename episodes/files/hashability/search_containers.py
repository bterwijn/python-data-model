import mycontainers
import time

N = 100000
mylist, myset = mycontainers.create_containers(N)

count = 0
start = time.time()
for i in mylist:
    if i in mylist:  # search in list is O(n)
        count += 1
print(f"search list, count: {count} time: {time.time() - start}")

count = 0
start = time.time()
for i in myset:
    if i in myset:  # search in set is O(1)
        count += 1
print(f"search set,  count: {count} time: {time.time() - start}")
