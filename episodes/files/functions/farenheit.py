import memory_graph as mg

def c_to_f(celsius: float) -> float:
    """ Convert Celsius to Farenheit """
    return (celsius * 9 / 5) + 32

def to_farenheit(temperatures: list[float]) -> list[float]:
    farenheit = [c_to_f(c) for c in temperatures]
    mg.render(mg.stack(), "to_farenheit.png")
    return farenheit

def to_farenheit_in_place(temperatures: list[float]) -> None:
    for index, value in enumerate(temperatures):
        temperatures[index] = c_to_f(value)
    mg.render(mg.stack(), "to_farenheit_in_place.png")

temperatures = [8.0, 14.0, 23.5]  # in celsius
print(f'{temperatures=}')

temperatures_f1 = to_farenheit(temperatures)  # returns a new list
print(f'{temperatures_f1=}')

temperatures_f2 = temperatures.copy()   # copies to preserve the original
to_farenheit_in_place(temperatures_f2)  # modifies the existing list
print(f'{temperatures_f2=}')
