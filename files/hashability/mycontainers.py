import string
import random

def random_str(k=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(k))

def create_containers(N):
    mylist = [random_str() for _ in range(N)] 
    myset  = set(mylist)
    return mylist, myset
