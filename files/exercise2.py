# Output of this program?
float1 = 10
set1   = {10}
str1   = "10"
dict1  = {10: "10"}

float2 = float1
set2   = set1
str2   = str1
dict2  = dict1

float1 += 20         # adds:  20
set1   |= {20}       # adds:  20
str1   += "20"       # adds:  "20"
dict1  |= {20: "20"} # adds:  20: "20"

print(float2, set2, str2, dict2)
# --- possible answers ---
# A) 30 {10} 10 {10: '10', 20: '20'}
# B) 10 {10, 20} 1020 {10: '10'}
# C) 10 {10, 20} 10 {10: '10', 20: '20'}
# D) 30 {10} 1020 {10: '10'}
