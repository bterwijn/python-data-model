# Output of this program?
import copy

a = (0, )
b = [a]
c1 = b
c2 = b.copy()
c3 = copy.deepcopy(b)

c1[0] += (1, )
c2[0] += (2, )
c3[0] += (3, )

print(b)
# --- possible answers ---
# A) [(0, )]
# B) [(0, 1)]
# C) [(0, 1, 2)]
# D) [(0, 1, 2, 3)]
