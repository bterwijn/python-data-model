
a = {1: 'a' , 2: 'b' , 3: 'c' }
b = {2: 'bb', 3: 'cc', 4: 'dd'}

print( a | b )  # union: {1: 'a', 2: 'bb', 3: 'cc', 4: 'dd'}
print( b | a )  # union: {2: 'b', 3: 'c' , 4: 'dd', 1: 'a' }
