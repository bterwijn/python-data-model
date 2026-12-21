print(id(a))  # 139331986756160  different each run
print(id(b))  # 139331986754368
print(id(c))  # 139331986756160  same as id(a)

print(a == b)  # True
print(a is b)  # False

print(a == c)  # True
print(a is c)  # True
