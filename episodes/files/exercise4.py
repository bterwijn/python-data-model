
# Output of this program?
mylist1  = [10, 20]
mytuple1 = (10, 20)

mylist2  = mylist1
mytuple2 = mytuple1

mylist2  += [30]
mytuple2 += (30,)

print(mylist2, mytuple2)
# --- possible answers ---
# A) [10, 20] (10, 20)
# B) [10, 20, 30] (10, 20)
# C) [10, 20] (10, 20, 30)
# D) [10, 20, 30] (10, 20, 30)
