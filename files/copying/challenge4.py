# Output of this program?
import copy

def func(c1, c2, c3):
    c1.append(1)
    c2.append(2)
    c3.append(3)

a = [[0]]
c1 = a
c2 = copy.copy(a)
c3 = copy.deepcopy(a)

func(c1   , c2   , c3   )
func(c1[0], c2[0], c3[0])

print(a)
# --- possible answers ---
# A) [[0]]
# B) [[0, 1], 1, 2]
# C) [[0, 1, 2], 1]
# D) [[0, 1, 2, 3], 1, 2]
# E) [[0, 1, 2, 3], 1, 2, 3]
