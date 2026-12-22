import memory_graph as mg

def add_value(lst, tpl, value):
    mg.render(mg.stack(), "add_value1.png")
    lst += [value]
    tpl += (value,)
    mg.render(mg.stack(), "add_value2.png")

lst = [1, 2, 3]
tpl = (1, 2, 3)

add_value(lst, tpl, 4)
print(f'{lst=}')
print(f'{tpl=}')
