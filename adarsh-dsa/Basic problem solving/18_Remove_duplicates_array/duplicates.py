nums = [1,1,1,2,2,2,3,4,5,5,5,6,7,9]

# approach 1 sort , compare and append

num1 = sorted(nums)
num3 = []
n = len(num1)
for i in range(0,n-1):
    if num1[i] != num1[i+1]:
        num3.append(num1[i])
print(num3)

# approach 2 convert it to a unique ds