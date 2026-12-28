import string
import random
random.seed(0)  # same random values each run

def random_str(k=5):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(k))

def create_containers(N):
    mylist = [random_str() for _ in range(N)] 
    myset  = set(mylist)
    return mylist, myset
