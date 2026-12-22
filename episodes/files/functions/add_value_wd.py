
def add_value(lst, tpl, value):
    lst += [value]
    tpl += (value,)

lst = [1, 2, 3]
tpl = (1, 2, 3)

add_value(lst, tpl, 4)
print(f'{lst=}')
print(f'{tpl=}')
