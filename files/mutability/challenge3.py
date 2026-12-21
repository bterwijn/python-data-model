# Output of this program?
a1 = [10]
a2 = a1
b1 = (10,)
b2 = b1
c1 = {10}
c2 = c1
d1 = frozenset({10})
d2 = d1

a2 += [20]   # adds:  20
b2 += (20,)  # adds:  20
c2 |= {20}   # adds:  20
d2 |= {20}   # adds:  20

print(a1, b1, c1, d1)
# --- possible answers ---
# A) [10, 20] (10,) {10, 20} frozenset({10})
# B) [10] (10, 20) {10, 20} frozenset({10})
# C) [10, 20] (10,) {10} frozenset({10, 20})
# D) [10] (10, 20) {10} frozenset({10, 20})
