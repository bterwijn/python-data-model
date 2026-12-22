
def funcB(a, b):
    a.add(3)
    b.append(3)

def funcA(a, b):
    a |= {2}
    b += [2]
    funcB(a ,b)
    a |= {4}
    b += [4]

a = {1}
b = [1]
funcA(a, b)

print(a, b)
# --- possible answers ---
# A) {1} [1]
# B) {1} [1, 2, 4]
# C) {1, 2, 4} [1, 2, 4]
# D) {1, 2, 3, 4} [1, 2, 3, 4] 
