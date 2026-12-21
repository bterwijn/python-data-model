print(id(a))  # 139331986756160  different number each run
print(id(b))  # 139331986754368
print(id(c))  # 139331986756160  same as id(a)

print(a is c)  # True   reference same values
print(a == c)  # True   values are equal

print(a is b)  # False  don't reference same values
print(a == b)  # True   values are equal
