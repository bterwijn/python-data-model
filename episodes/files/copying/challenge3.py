# Output of this program?
import copy

a = { 1: [], 2: [], 3: [] }
c1 = a
c2 = a.copy()
c3 = copy.deepcopy(a)

c1[1] += [10]
c2[2] += [20]
c3[3] += [30]

print(a)
# --- possible answers ---
# A) {1: [], 2: [], 3: []}
# B) {1: [10], 2: [], 3: []}
# C) {1: [10], 2: [20], 3: []}
# D) {1: [10], 2: [20], 3: [30]}
