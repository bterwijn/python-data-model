
# Output of this program?
list1  = [10, 20]
tuple1 = (10, 20)

list2  = list1
tuple2 = tuple1

list2  += [30]
tuple2 += (30,)

print(list2, tuple2)
# --- possible answers ---
# A) [10, 20] (10, 20)
# B) [10, 20, 30] (10, 20)
# C) [10, 20] (10, 20, 30)
# D) [10, 20, 30] (10, 20, 30)
