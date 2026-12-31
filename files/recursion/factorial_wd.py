
def factorial(n):
    if n==0:  # stop condition
        return 1
    result = n * factorial(n-1)
    return result

print(factorial(4))  # 24
