# Output of this program?
import copy

a = [ [0] ]
c1 = a
c2 = a.copy()
c3 = copy.deepcopy(a)

c1[0] += [1]
c2[0] += [2]
c3[0] += [3]

print(a)
# --- possible answers ---
# A) [[0]]
# B) [[0, 1]]
# C) [[0, 1, 2]]
# D) [[0, 1, 2, 3]]
