
def func(a):
    a[1] = 'ONE'
    a[2] = 'TWO'
    a[3] = 'THREE'
    return a

a = {1: 'one', 2: 'two'}
b = func(a)

print(a[1], b[3])
# --- possible answers ---
# A) one two
# B) one THREE
# C) ONE TWO
# D) ONE THREE
