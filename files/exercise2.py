# Output of this program?
myfloat1 = 10
myset1   = {10}
mystr1   = "10"
mydict1  = {10: "10"}

myfloat2 = myfloat1
myset2   = myset1
mystr2   = mystr1
mydict2  = mydict1

myfloat1 += 20         # adds:  20
myset1   |= {20}       # adds:  20
mystr1   += "20"       # adds:  "20"
mydict1  |= {20: "20"} # adds:  20: "20"

print(myfloat2, myset2, mystr2, mydict2)
# --- possible answers ---
# A) 30 {10} 10 {10: '10', 20: '20'}
# B) 10 {10, 20} 1020 {10: '10'}
# C) 10 {10, 20} 10 {10: '10', 20: '20'}
# D) 30 {10} 1020 {10: '10'}
