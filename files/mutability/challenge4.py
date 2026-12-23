
# Output of this program?
a = [0]
b = a
b += [1]
b.append(2)
b = b + [3]
b.extend([4])

print(a)
# --- possible answers ---
# A) [0]
# B) [0, 1]
# C) [0, 1, 2]
# D) [0, 1, 2, 3]
# E) [0, 1, 2, 3, 4]