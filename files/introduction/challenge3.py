# Output of this program?
a = [10, 20]
b = [10, 20]
c = b
d = a

c.append(30)
d.extend([40, 50])
b += [40, 50]

print(a, b)
# --- possible answers ---
# A) [10, 20] [10, 20]
# B) [10, 20] [10, 20, 40, 50]
# C) [10, 20] [10, 20, 30, 40, 50]
# D) [10, 20, 40, 50] [10, 20, 30, 40, 50]
