# Output of this program?
import copy

def custom_copy(x):
    y = x.copy()
    y[0] = x[0].copy()
    y[1] = x[1].copy()
    return y

a = [[0], [0], [0]]
c = custom_copy(a)
c[0] += [1]
c[1] += [2]
c[2] += [3]

print(a)
# --- possible answers ---
# A) [[0], [0], [0]]
# B) [[0, 1], [0], [0]]
# C) [[0], [0, 2], [0]]
# D) [[0], [0], [0, 3]]
