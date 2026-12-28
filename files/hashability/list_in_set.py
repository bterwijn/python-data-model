
myset = set()  # empty set
lst = [1, 2, 3]

try:
    myset.add(lst)  # add a list to a set?
except TypeError as e:
    print(f'Error: {e}')  # Error: unhashable type: 'list'
