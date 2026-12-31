import memory_graph as mg

def factorial(n):
    if n==0:  # stop condition
        mg.render(mg.stack(), "factorial.png")
        return 1
    result = n * factorial(n-1)
    return result

print(factorial(4))  # 24