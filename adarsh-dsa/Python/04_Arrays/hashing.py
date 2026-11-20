# character hashing

# problem
# find count of letters of q in s

s="azzyssbddsjgghghhdkl"
q=["a","b","e","j","d"]

hash_list= [0]*27 #creates a list containing 0 till 26 since alphabets are 26

# ordinal - 97 
# because a = 97 and doing so will fall it back to 0th index
# no longer to create a bigger hash_list

for ch in s:
    ascii_val=ord(ch)
    index=ascii_val - 97
    hash_list[index]+=1

# this above will increase the count of the null number in the hash_list while
# looping across the s array

for ch in q:
    ascii_vall=ord(ch)
    indexx=ascii_vall - 97
    print(hash_list[indexx])


# output
# 1
# 1
# 0
# 1
# 3